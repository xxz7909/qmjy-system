"""
Simple diff helper for audit logs.
"""

from typing import Any, Dict


def build_diff(before: Any, after: Any) -> Dict[str, Any]:
    if before == after:
        return {}
    if before is None or after is None:
        return {"$value": {"from": before, "to": after}}
    if isinstance(before, dict) and isinstance(after, dict):
        diff: Dict[str, Any] = {}
        keys = set(before.keys()) | set(after.keys())
        for key in keys:
            before_value = before.get(key)
            after_value = after.get(key)
            if before_value != after_value:
                diff[key] = {"from": before_value, "to": after_value}
        return diff
    return {"$value": {"from": before, "to": after}}
