import argparse
import os
import sys
from datetime import datetime

import psycopg


REQUIRED_TABLES = [
    ("consult", "咨询量明细表_v2"),
    ("public", "users"),
    ("public", "logs"),
    ("public", "log_resources"),
]

DEFAULT_RECORD_IDS = [
    4042, 4043, 4044, 4045, 4046, 4047, 4048, 4049, 4050, 4051,
    4052, 4053, 4054, 4055, 4056, 4057, 4058, 4059, 4060, 4061,
    4062, 4063,
]

DEFAULT_START = "2026-02-11 17:20:00"
DEFAULT_END = "2026-02-11 17:30:00"


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Trace consult import ownership by record IDs.")
    parser.add_argument(
        "--env",
        default=os.path.join(os.path.dirname(__file__), "..", ".env.production"),
        help="Path to .env.production",
    )
    parser.add_argument(
        "--output",
        default="result.txt",
        help="Output file path",
    )
    parser.add_argument(
        "--record-ids",
        default=",".join(str(i) for i in DEFAULT_RECORD_IDS),
        help="Comma-separated record IDs",
    )
    parser.add_argument("--start", default=DEFAULT_START, help="Start timestamp")
    parser.add_argument("--end", default=DEFAULT_END, help="End timestamp")
    return parser.parse_args()


def load_env(env_path: str) -> None:
    if not os.path.exists(env_path):
        raise FileNotFoundError(f"Env file not found: {env_path}")
    try:
        from dotenv import load_dotenv
    except ModuleNotFoundError:
        load_dotenv = None

    if load_dotenv:
        load_dotenv(env_path, override=True)
        return

    with open(env_path, "r", encoding="utf-8") as handle:
        for raw_line in handle:
            line = raw_line.strip()
            if not line or line.startswith("#") or "=" not in line:
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip().strip('"').strip("'")


def get_db_config() -> dict:
    required = ["DB_HOST", "DB_PORT", "DB_USER", "DB_PASSWORD", "DB_NAME"]
    missing = [key for key in required if not os.getenv(key)]
    if missing:
        raise RuntimeError(f"Missing DB settings in env: {', '.join(missing)}")
    return {
        "host": os.getenv("DB_HOST"),
        "port": int(os.getenv("DB_PORT", "5432")),
        "user": os.getenv("DB_USER"),
        "password": os.getenv("DB_PASSWORD"),
        "dbname": os.getenv("DB_NAME"),
    }


def table_exists(conn: psycopg.Connection, schema: str, table: str) -> bool:
    sql = """
        SELECT 1
        FROM information_schema.tables
        WHERE table_schema = %s AND table_name = %s
        LIMIT 1
    """
    with conn.cursor() as cur:
        cur.execute(sql, (schema, table))
        return cur.fetchone() is not None


def write_section(output, title: str, columns, rows) -> None:
    output.write(f"\n== {title} ==\n")
    if not rows:
        output.write("(no rows)\n")
        return
    output.write("\t".join(columns) + "\n")
    for row in rows:
        output.write("\t".join("" if v is None else str(v) for v in row) + "\n")


def main() -> int:
    args = parse_args()
    load_env(args.env)
    db_config = get_db_config()

    record_ids = [int(x) for x in args.record_ids.split(",") if x.strip()]
    record_ids_str = [str(i) for i in record_ids]

    with psycopg.connect(**db_config) as conn:
        missing_tables = [
            f"{schema}.{table}"
            for schema, table in REQUIRED_TABLES
            if not table_exists(conn, schema, table)
        ]

        with open(args.output, "w", encoding="utf-8") as output:
            output.write(f"Env: {args.env}\n")
            output.write(f"Database: {db_config['dbname']}@{db_config['host']}:{db_config['port']}\n")
            output.write(f"Generated: {datetime.now().isoformat()}\n")

            if missing_tables:
                output.write("\nMissing required tables:\n")
                for name in missing_tables:
                    output.write(f"- {name}\n")
                return 1

            query_1 = """
                SELECT
                    "记录ID",
                    "登记日期",
                    "登记时间",
                    "录量人",
                    "创建人ID",
                    "创建人姓名",
                    "分量人",
                    "咨询师",
                    "校区",
                    "电话"
                FROM consult."咨询量明细表_v2"
                WHERE "记录ID" = ANY(%s)
                ORDER BY "记录ID"
            """

            query_2 = """
                SELECT
                  id, ts, user_id, username, real_name,
                  endpoint, method, status_code, ip, user_agent, request_id
                FROM public.logs
                WHERE endpoint LIKE '%%/consult/consultation/import%%'
                  AND ts BETWEEN %s AND %s
                ORDER BY ts DESC
            """

            query_3 = """
                SELECT
                  lr.record_id,
                  l.ts,
                  l.user_id,
                  l.username,
                  l.real_name,
                  l.endpoint,
                  l.ip,
                  l.user_agent,
                  l.request_id
                FROM public.log_resources lr
                JOIN public.logs l ON l.id = lr.log_id
                WHERE lr.schema_name = 'consult'
                  AND lr.table_name = '咨询量明细表_v2'
                  AND lr.record_id = ANY(%s)
                ORDER BY l.ts DESC
            """

            query_4 = """
                SELECT user_id, username, real_name, department, position, campus, status
                FROM public.users
                WHERE user_id = ANY(
                    SELECT DISTINCT "创建人ID"
                    FROM consult."咨询量明细表_v2"
                    WHERE "记录ID" = ANY(%s)
                )
            """

            with conn.cursor() as cur:
                cur.execute(query_1, (record_ids,))
                rows = cur.fetchall()
                columns = [col.name for col in cur.description]
                write_section(output, "Consultation Records", columns, rows)

                cur.execute(query_2, (args.start, args.end))
                rows = cur.fetchall()
                columns = [col.name for col in cur.description]
                write_section(output, "Import Logs", columns, rows)

                cur.execute(query_3, (record_ids_str,))
                rows = cur.fetchall()
                columns = [col.name for col in cur.description]
                write_section(output, "Log Resources", columns, rows)

                cur.execute(query_4, (record_ids,))
                rows = cur.fetchall()
                columns = [col.name for col in cur.description]
                write_section(output, "Creator Users", columns, rows)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
