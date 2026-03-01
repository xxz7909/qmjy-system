"""Diagnose common login failures when user volume grows.

Runs read-only checks against the users table:
- counts by status
- password_hash presence and bcrypt-like format
- duplicate username/email (should not happen if constraints exist)

Usage (PowerShell):
  python backend/scripts/diagnose_login_issues.py

It relies on the same settings/DB connection used by the backend.
"""

from __future__ import annotations

import re
import sys
import logging
from pathlib import Path

from sqlalchemy import text

# Allow running from repo root: `python backend/scripts/diagnose_login_issues.py`
_BACKEND_DIR = Path(__file__).resolve().parents[1]
if str(_BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(_BACKEND_DIR))

from app.core.config import settings
from app.core.database import SessionLocal


_BCRYPT_PREFIX_RE = re.compile(r"^\$2[aby]\$\d{2}\$")


def main() -> int:
    logging.getLogger("sqlalchemy.engine").setLevel(logging.WARNING)

    report_lines: list[str] = []
    report_lines.append(f"DB: {settings.DATABASE_URL}")

    with SessionLocal() as db:
        # Basic counts
        total = db.execute(text("SELECT COUNT(*) FROM users")).scalar_one()
        report_lines.append(f"users.total: {total}")

        # Status distribution (works even if enum stored as string)
        try:
            rows = db.execute(text("SELECT status, COUNT(*) AS c FROM users GROUP BY status ORDER BY c DESC"))
            status_counts = [(r[0], r[1]) for r in rows]
            report_lines.append("users.by_status:")
            for status, c in status_counts:
                report_lines.append(f"  {status}: {c}")
        except Exception as exc:
            report_lines.append(f"users.by_status: failed: {exc!r}")

        # password_hash checks
        rows = db.execute(text("SELECT user_id, username, email, password_hash FROM users"))
        missing_hash = 0
        bad_hash = 0
        for user_id, username, email, password_hash in rows:
            if password_hash is None or str(password_hash).strip() == "":
                missing_hash += 1
                continue
            if not _BCRYPT_PREFIX_RE.match(str(password_hash)):
                bad_hash += 1

        report_lines.append(f"users.password_hash.missing: {missing_hash}")
        report_lines.append(f"users.password_hash.bad_format: {bad_hash}")

        # Duplicate username/email checks (should be 0 if constraints are correct)
        dup_username = db.execute(
            text(
                """
                SELECT username, COUNT(*) AS c
                FROM users
                GROUP BY username
                HAVING COUNT(*) > 1
                ORDER BY c DESC
                """
            )
        ).fetchall()
        report_lines.append(f"users.duplicate_username: {len(dup_username)}")

        dup_email = db.execute(
            text(
                """
                SELECT email, COUNT(*) AS c
                FROM users
                WHERE email IS NOT NULL
                GROUP BY email
                HAVING COUNT(*) > 1
                ORDER BY c DESC
                """
            )
        ).fetchall()
        report_lines.append(f"users.duplicate_email: {len(dup_email)}")

    report_path = Path(__file__).with_suffix(".report.txt")
    report_text = "\n".join(report_lines) + "\n"
    report_path.write_text(report_text, encoding="utf-8")

    print(report_text, end="")
    print(f"report_path: {report_path}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
