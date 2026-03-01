"""API 冒烟测试脚本（开发免登录环境用）

用法：
    python scripts/smoke_test_api.py --base-url http://127.0.0.1:8000

说明：
- 自动拉取 /openapi.json
- 只测试 GET 且不包含路径参数（不含 "{") 的接口
- 自动为必填 query 参数填充一个“合理的默认值”（减少 422 噪音）
- 输出 FAIL(5xx/异常) 与 WARN(4xx) 列表，便于聚焦真正的接口问题
"""

from __future__ import annotations

import argparse
import asyncio
import json
import sys
from urllib.parse import urljoin

import httpx


def iter_simple_get_paths(openapi: dict) -> list[str]:
    paths = openapi.get("paths") or {}
    results: list[str] = []
    for path, methods in paths.items():
        if "{" in path:
            continue
        if not isinstance(methods, dict):
            continue
        if "get" in methods:
            results.append(path)
    return sorted(set(results))


def _json_pointer_get(doc: dict, pointer: str):
    # pointer example: "#/components/schemas/Foo"
    if not pointer.startswith("#/"):
        raise KeyError(pointer)
    parts = pointer[2:].split("/")
    cur = doc
    for part in parts:
        part = part.replace("~1", "/").replace("~0", "~")
        cur = cur[part]
    return cur


def _resolve_ref(doc: dict, obj: dict) -> dict:
    if not isinstance(obj, dict):
        return obj
    ref = obj.get("$ref")
    if not ref:
        return obj
    resolved = _json_pointer_get(doc, ref)
    if isinstance(resolved, dict) and any(k != "$ref" for k in obj.keys()):
        merged = dict(resolved)
        for k, v in obj.items():
            if k != "$ref":
                merged[k] = v
        return merged
    return resolved


def _pick_default_for_schema(param_name: str, schema: dict) -> object:
    schema = schema or {}

    # OpenAPI often uses anyOf/oneOf to allow nulls.
    for key in ("anyOf", "oneOf"):
        variants = schema.get(key)
        if isinstance(variants, list) and variants:
            non_null = None
            for v in variants:
                if isinstance(v, dict) and v.get("type") == "null":
                    continue
                non_null = v
                break
            if isinstance(non_null, dict):
                return _pick_default_for_schema(param_name, non_null)

    if "default" in schema:
        return schema["default"]

    enum = schema.get("enum")
    if isinstance(enum, list) and enum:
        return enum[0]

    schema_type = schema.get("type")
    schema_format = schema.get("format")

    raw_name = (param_name or "")
    name = raw_name.lower()
    if name in {"year"}:
        return 2024
    if name in {"month"}:
        return 1
    if name in {"day"}:
        return 1
    if "date" in name or raw_name in {"日期"}:
        return "2024-01-01"
    if name in {"campus", "campus_id"}:
        return 1
    if raw_name in {"校区"}:
        return "1"
    if name in {"class", "class_id", "clazz"}:
        return 1
    if name in {"region", "major", "course", "teacher", "homeroom_teacher", "status"}:
        # 很多接口用字符串枚举/编码，也有用 int id
        if schema_type in {"integer", "number"}:
            return 1
        return "1"

    if schema_format == "uuid":
        return "00000000-0000-0000-0000-000000000000"
    if schema_format == "date":
        return "2024-01-01"
    if schema_format == "date-time":
        return "2024-01-01T00:00:00Z"

    if schema_type == "boolean":
        return True
    if schema_type == "integer":
        return 1
    if schema_type == "number":
        return 1
    if schema_type == "string":
        return "test"
    if schema_type == "array":
        items = schema.get("items") or {}
        return [_pick_default_for_schema(param_name, items)]

    return "test"


def _build_query_params(openapi: dict, path: str) -> dict[str, object]:
    path_item = openapi.get("paths", {}).get(path, {}) or {}
    op = (path_item.get("get") or {})

    raw_params = []
    raw_params.extend(path_item.get("parameters") or [])
    raw_params.extend(op.get("parameters") or [])

    def should_force_fill(name: str) -> bool:
        # 一些接口 OpenAPI 标成 optional，但后端实际会要求；冒烟测试里优先“能跑通”
        lower = (name or "").lower()
        if name in {"校区", "日期"}:
            return True
        if lower in {"campus", "year", "month", "date", "start_date", "end_date"}:
            return True
        if any(k in lower for k in ("date", "time")):
            return True
        if lower in {"class", "clazz", "teacher", "homeroom_teacher", "region", "major", "course", "status"}:
            return True
        return False

    params: dict[str, object] = {}
    for p in raw_params:
        p = _resolve_ref(openapi, p)
        if not isinstance(p, dict):
            continue
        if p.get("in") != "query":
            continue

        name = p.get("name")
        if not name or not isinstance(name, str):
            continue

        schema = p.get("schema") or {}
        if isinstance(schema, dict) and "$ref" in schema:
            schema = _resolve_ref(openapi, schema)

        required = bool(p.get("required"))
        if not (required or "default" in (schema or {}) or should_force_fill(name)):
            continue

        params[name] = _pick_default_for_schema(name, schema if isinstance(schema, dict) else {})

    return params


async def _run(base_url: str, timeout: float, campus_header: str, concurrency: int) -> tuple[int, int]:
    openapi_url = urljoin(base_url, "openapi.json")

    default_headers = {
        "Accept": "application/json",
        "X-Campus": str(campus_header),
    }

    async with httpx.AsyncClient(
        timeout=timeout,
        follow_redirects=True,
        headers=default_headers,
    ) as client:
        r = await client.get(openapi_url)
        r.raise_for_status()
        openapi = r.json()

        paths = iter_simple_get_paths(openapi)
        if not paths:
            print("No GET endpoints found")
            return (0, 0)

        sem = asyncio.Semaphore(concurrency)

        fails: list[dict] = []
        warns: list[dict] = []

        async def fetch_one(path: str):
            url = urljoin(base_url, path.lstrip("/"))
            params = _build_query_params(openapi, path)
            try:
                async with sem:
                    resp = await client.get(url, params=params)
                if resp.status_code >= 500:
                    fails.append({"path": path, "status": resp.status_code, "body": resp.text[:500]})
                elif resp.status_code >= 400:
                    warns.append({"path": path, "status": resp.status_code, "body": resp.text[:500]})
            except Exception as e:
                fails.append({"path": path, "status": "EXCEPTION", "body": f"{type(e).__name__}: {e!r}"})

        tasks = [asyncio.create_task(fetch_one(p)) for p in paths]
        try:
            # Consume tasks with periodic progress prints
            total = len(tasks)
            done = 0
            for t in asyncio.as_completed(tasks):
                await t
                done += 1
                if done % 50 == 0 or done == total:
                    print(f"Progress: {done}/{total}")
        except KeyboardInterrupt:
            for t in tasks:
                t.cancel()
            print("Interrupted; printing partial results...")

        print(f"Checked {len(paths)} endpoints")
        if fails:
            print(f"FAIL: {len(fails)} endpoints")
            print(json.dumps(fails, ensure_ascii=False, indent=2))
            if warns:
                print(f"WARN: {len(warns)} endpoints")
                print(json.dumps(warns, ensure_ascii=False, indent=2))
            return (len(fails), len(warns))

        if warns:
            print(f"WARN: {len(warns)} endpoints")
            print(json.dumps(warns, ensure_ascii=False, indent=2))
            return (0, len(warns))

        print("OK: all endpoints returned <400")
        return (0, 0)


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--base-url", default="http://127.0.0.1:8000", help="后端 base url")
    ap.add_argument("--timeout", type=float, default=10.0)
    ap.add_argument("--campus-header", default="1", help="默认请求头 X-Campus 值（用于需要校区上下文的接口）")
    ap.add_argument("--concurrency", type=int, default=20, help="并发请求数（提高整体速度）")
    ap.add_argument("--fail-on-warn", action="store_true", help="将 4xx WARN 视为失败（返回非 0）")
    args = ap.parse_args()

    base_url: str = args.base_url.rstrip("/") + "/"
    fail_count, warn_count = asyncio.run(
        _run(
            base_url=base_url,
            timeout=args.timeout,
            campus_header=str(args.campus_header),
            concurrency=args.concurrency,
        )
    )

    if fail_count > 0:
        return 2
    if args.fail_on_warn and warn_count > 0:
        return 2
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
