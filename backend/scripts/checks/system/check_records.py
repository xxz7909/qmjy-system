# 用途: 串行运行所有 check 脚本。
import argparse
import os
import subprocess
import sys
from pathlib import Path
from typing import Iterable, List


def run_self_check() -> int:
    from sqlalchemy import text
    from app.core.database import engine

    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT "记录ID", "咨询者姓名", "是否报名", "是否订座" 
            FROM consult."咨询量明细表_v2" 
            WHERE "是否报名" = 1 OR "是否订座" = 1
        """))
        print("报名或订座的记录:")
        for r in result.fetchall():
            print(dict(r._mapping))
    return 0


def iter_check_scripts(checks_root: Path) -> Iterable[Path]:
    seen = set()
    for path in sorted(checks_root.rglob("*check*.py")):
        resolved = path.resolve()
        if resolved == Path(__file__).resolve():
            continue
        if resolved in seen:
            continue
        seen.add(resolved)
        yield resolved


def run_script(path: Path, cwd: Path, env: dict) -> int:
    print(f"\n=== RUN {path} ===")
    result = subprocess.run(
        [sys.executable, str(path)],
        cwd=str(cwd),
        env=env,
        text=True,
    )
    return result.returncode


def main() -> int:
    parser = argparse.ArgumentParser(description="Run all check scripts")
    parser.add_argument("--list", action="store_true", help="List scripts only")
    parser.add_argument("--stop-on-fail", action="store_true", help="Stop on first failure")
    parser.add_argument("--self-only", action="store_true", help="Only run this script's check")
    args = parser.parse_args()

    if args.self_only:
        return run_self_check()

    current = Path(__file__).resolve()
    checks_root = next(p for p in current.parents if p.name == "checks")
    backend_dir = checks_root.parents[1]

    scripts = list(iter_check_scripts(checks_root))
    if args.list:
        for path in scripts:
            print(path)
        return 0

    env = os.environ.copy()
    env["PYTHONPATH"] = str(backend_dir)

    failures: List[Path] = []
    for script in scripts:
        code = run_script(script, backend_dir, env)
        if code != 0:
            failures.append(script)
            if args.stop_on_fail:
                break

    if failures:
        print("\nFailed scripts:")
        for path in failures:
            print(f"  {path}")
        return 1

    print("\nAll check scripts completed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
