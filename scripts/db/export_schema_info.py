"""
数据库Schema信息导出脚本
导出所有schema的表结构、字段信息、约束、索引等元数据
便于AI编写数据库同步脚本

使用方法:
    python scripts/db/export_schema_info.py [--format json|markdown|ddl|all] [--output 输出目录]
    
    # 或者指定数据库连接
    python scripts/db/export_schema_info.py --host localhost --port 5432 --db qmjy --user postgres --password xxx

输出文件:
    - schema_info.json: JSON格式的完整schema信息
    - schema_info.md: Markdown格式的可读文档
    - schema_ddl_summary.sql: 简化的DDL摘要
# 从backend目录运行（自动读取.env配置）
cd backend
python ../scripts/db/export_schema_info.py

# 或者手动指定数据库连接
python scripts/db/export_schema_info.py --host localhost --port 5432 --db qmjy --user postgres --password xxx

# 只导出特定格式
python scripts/db/export_schema_info.py --format json
python scripts/db/export_schema_info.py --format markdown

# 指定输出目录
python scripts/db/export_schema_info.py --output /home/user/Workspace/qm-system/scripts/db/output/dev
"""

import sys
import os
import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import Any, Dict, List, Optional

from sqlalchemy import create_engine, text


def get_database_url_from_env() -> str:
    """从环境变量或.env文件获取数据库连接URL"""
    # 尝试从环境变量获取
    db_host = os.environ.get("DB_HOST", "localhost")
    db_port = os.environ.get("DB_PORT", "5432")
    db_user = os.environ.get("DB_USER", "postgres")
    db_password = os.environ.get("DB_PASSWORD", "")
    db_name = os.environ.get("DB_NAME", "qmjy")
    
    # 尝试从.env文件读取
    env_files = [
        Path(__file__).resolve().parents[2] / "backend" / ".env",
        Path(__file__).resolve().parents[2] / "backend" / ".env.development",
        Path(__file__).resolve().parents[2] / ".env",
    ]
    
    for env_file in env_files:
        if env_file.exists():
            with open(env_file, "r", encoding="utf-8") as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith("#") and "=" in line:
                        key, value = line.split("=", 1)
                        key = key.strip()
                        value = value.strip().strip('"').strip("'")
                        if key == "DB_HOST":
                            db_host = value
                        elif key == "DB_PORT":
                            db_port = value
                        elif key == "DB_USER":
                            db_user = value
                        elif key == "DB_PASSWORD":
                            db_password = value
                        elif key == "DB_NAME":
                            db_name = value
            break
    
    return f"postgresql+psycopg://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}"


def get_database_info(engine) -> Dict[str, Any]:
    """获取数据库基本信息"""
    with engine.connect() as conn:
        # 数据库版本
        result = conn.execute(text("SELECT version()"))
        version = result.scalar()
        
        # 数据库名
        result = conn.execute(text("SELECT current_database()"))
        db_name = result.scalar()
        
        # 数据库编码
        result = conn.execute(text("SHOW server_encoding"))
        encoding = result.scalar()
        
        return {
            "database_name": db_name,
            "version": version,
            "encoding": encoding,
            "export_time": datetime.now().isoformat()
        }


def get_all_schemas(engine) -> List[str]:
    """获取数据库中所有用户schema"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT schema_name 
            FROM information_schema.schemata 
            WHERE schema_name NOT IN (
                'pg_catalog', 'pg_toast', 'information_schema', 
                'pg_toast_temp_1', 'pg_temp_1'
            )
            ORDER BY 
                CASE schema_name 
                    WHEN 'public' THEN 1 
                    WHEN 'academic' THEN 2 
                    WHEN 'teaching_quality' THEN 3 
                    ELSE 4 
                END
        """))
        return [row[0] for row in result]


def get_tables_in_schema(engine, schema: str) -> List[Dict[str, Any]]:
    """获取指定schema下的所有表及其注释"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                t.table_name,
                pg_catalog.obj_description(
                    (quote_ident(t.table_schema) || '.' || quote_ident(t.table_name))::regclass, 
                    'pg_class'
                ) as table_comment,
                (SELECT COUNT(*) FROM information_schema.columns c 
                 WHERE c.table_schema = t.table_schema AND c.table_name = t.table_name) as column_count
            FROM information_schema.tables t
            WHERE t.table_schema = :schema
            AND t.table_type = 'BASE TABLE'
            ORDER BY t.table_name
        """), {"schema": schema})
        
        return [
            {
                "table_name": row[0],
                "table_comment": row[1],
                "column_count": row[2]
            }
            for row in result
        ]


def get_table_columns(engine, schema: str, table: str) -> List[Dict[str, Any]]:
    """获取表的所有字段信息，包括注释"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                c.column_name,
                c.data_type,
                c.udt_name,
                c.character_maximum_length,
                c.numeric_precision,
                c.numeric_scale,
                c.is_nullable,
                c.column_default,
                c.ordinal_position,
                pg_catalog.col_description(
                    (quote_ident(c.table_schema) || '.' || quote_ident(c.table_name))::regclass,
                    c.ordinal_position
                ) as column_comment
            FROM information_schema.columns c
            WHERE c.table_schema = :schema
            AND c.table_name = :table
            ORDER BY c.ordinal_position
        """), {"schema": schema, "table": table})
        
        columns = []
        for row in result:
            col_info = {
                "name": row[0],
                "data_type": row[1],
                "udt_name": row[2],
                "max_length": row[3],
                "numeric_precision": row[4],
                "numeric_scale": row[5],
                "is_nullable": row[6] == "YES",
                "default": row[7],
                "position": row[8],
                "comment": row[9]
            }
            
            # 构建完整的类型描述
            type_desc = row[2] if row[2] else row[1]
            if row[3]:  # character_maximum_length
                type_desc = f"{type_desc}({row[3]})"
            elif row[4] and row[5] is not None:  # numeric precision and scale
                type_desc = f"{type_desc}({row[4]},{row[5]})"
            elif row[4]:  # only precision
                type_desc = f"{type_desc}({row[4]})"
            
            col_info["type_display"] = type_desc
            columns.append(col_info)
        
        return columns


def get_table_constraints(engine, schema: str, table: str) -> Dict[str, List[Dict[str, Any]]]:
    """获取表的约束信息（主键、外键、唯一约束等）"""
    constraints = {
        "primary_key": [],
        "foreign_keys": [],
        "unique": [],
        "check": []
    }
    
    with engine.connect() as conn:
        # 主键约束
        result = conn.execute(text("""
            SELECT 
                kcu.column_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu 
                ON tc.constraint_name = kcu.constraint_name
                AND tc.table_schema = kcu.table_schema
            WHERE tc.table_schema = :schema
            AND tc.table_name = :table
            AND tc.constraint_type = 'PRIMARY KEY'
            ORDER BY kcu.ordinal_position
        """), {"schema": schema, "table": table})
        constraints["primary_key"] = [row[0] for row in result]
        
        # 外键约束
        result = conn.execute(text("""
            SELECT 
                kcu.column_name,
                ccu.table_schema as ref_schema,
                ccu.table_name as ref_table,
                ccu.column_name as ref_column,
                tc.constraint_name
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu 
                ON tc.constraint_name = kcu.constraint_name
                AND tc.table_schema = kcu.table_schema
            JOIN information_schema.constraint_column_usage ccu 
                ON tc.constraint_name = ccu.constraint_name
                AND tc.table_schema = ccu.table_schema
            WHERE tc.table_schema = :schema
            AND tc.table_name = :table
            AND tc.constraint_type = 'FOREIGN KEY'
        """), {"schema": schema, "table": table})
        constraints["foreign_keys"] = [
            {
                "column": row[0],
                "ref_schema": row[1],
                "ref_table": row[2],
                "ref_column": row[3],
                "constraint_name": row[4]
            }
            for row in result
        ]
        
        # 唯一约束
        result = conn.execute(text("""
            SELECT 
                tc.constraint_name,
                array_agg(kcu.column_name ORDER BY kcu.ordinal_position) as columns
            FROM information_schema.table_constraints tc
            JOIN information_schema.key_column_usage kcu 
                ON tc.constraint_name = kcu.constraint_name
                AND tc.table_schema = kcu.table_schema
            WHERE tc.table_schema = :schema
            AND tc.table_name = :table
            AND tc.constraint_type = 'UNIQUE'
            GROUP BY tc.constraint_name
        """), {"schema": schema, "table": table})
        constraints["unique"] = [
            {"constraint_name": row[0], "columns": row[1]}
            for row in result
        ]
        
        # Check约束
        result = conn.execute(text("""
            SELECT 
                tc.constraint_name,
                cc.check_clause
            FROM information_schema.table_constraints tc
            JOIN information_schema.check_constraints cc 
                ON tc.constraint_name = cc.constraint_name
                AND tc.constraint_schema = cc.constraint_schema
            WHERE tc.table_schema = :schema
            AND tc.table_name = :table
            AND tc.constraint_type = 'CHECK'
            AND tc.constraint_name NOT LIKE '%_not_null'
        """), {"schema": schema, "table": table})
        constraints["check"] = [
            {"constraint_name": row[0], "check_clause": row[1]}
            for row in result
        ]
    
    return constraints


def get_table_indexes(engine, schema: str, table: str) -> List[Dict[str, Any]]:
    """获取表的索引信息"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                i.relname as index_name,
                array_agg(a.attname ORDER BY array_position(ix.indkey, a.attnum)) as columns,
                ix.indisunique as is_unique,
                ix.indisprimary as is_primary,
                am.amname as index_type,
                pg_get_indexdef(ix.indexrelid) as index_definition
            FROM pg_index ix
            JOIN pg_class t ON t.oid = ix.indrelid
            JOIN pg_class i ON i.oid = ix.indexrelid
            JOIN pg_namespace n ON n.oid = t.relnamespace
            JOIN pg_am am ON am.oid = i.relam
            JOIN pg_attribute a ON a.attrelid = t.oid AND a.attnum = ANY(ix.indkey)
            WHERE n.nspname = :schema
            AND t.relname = :table
            GROUP BY i.relname, ix.indisunique, ix.indisprimary, am.amname, ix.indexrelid
            ORDER BY i.relname
        """), {"schema": schema, "table": table})
        
        return [
            {
                "index_name": row[0],
                "columns": row[1],
                "is_unique": row[2],
                "is_primary": row[3],
                "index_type": row[4],
                "definition": row[5]
            }
            for row in result
        ]


def get_table_row_count(engine, schema: str, table: str) -> int:
    """获取表的大致行数（从统计信息获取，避免全表扫描）"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT reltuples::bigint as row_count
            FROM pg_class c
            JOIN pg_namespace n ON n.oid = c.relnamespace
            WHERE n.nspname = :schema
            AND c.relname = :table
        """), {"schema": schema, "table": table})
        row = result.fetchone()
        return int(row[0]) if row and row[0] >= 0 else 0


def get_sequences(engine, schema: str) -> List[Dict[str, Any]]:
    """获取schema下的序列信息"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                sequence_name,
                data_type,
                start_value,
                minimum_value,
                maximum_value,
                increment
            FROM information_schema.sequences
            WHERE sequence_schema = :schema
            ORDER BY sequence_name
        """), {"schema": schema})
        
        return [
            {
                "sequence_name": row[0],
                "data_type": row[1],
                "start_value": row[2],
                "min_value": row[3],
                "max_value": row[4],
                "increment": row[5]
            }
            for row in result
        ]


def get_enums(engine, schema: str) -> List[Dict[str, Any]]:
    """获取schema下的枚举类型"""
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT 
                t.typname as enum_name,
                array_agg(e.enumlabel ORDER BY e.enumsortorder) as values
            FROM pg_type t
            JOIN pg_enum e ON t.oid = e.enumtypid
            JOIN pg_namespace n ON n.oid = t.typnamespace
            WHERE n.nspname = :schema
            GROUP BY t.typname
            ORDER BY t.typname
        """), {"schema": schema})
        
        return [
            {"enum_name": row[0], "values": row[1]}
            for row in result
        ]


def export_full_schema_info(engine) -> Dict[str, Any]:
    """导出完整的schema信息"""
    print("正在收集数据库信息...")
    
    # 数据库基本信息
    db_info = get_database_info(engine)
    print(f"  数据库: {db_info['database_name']}")
    
    # 获取所有schema
    schemas = get_all_schemas(engine)
    print(f"  发现 {len(schemas)} 个schema: {', '.join(schemas)}")
    
    result = {
        "database": db_info,
        "schemas": {}
    }
    
    for schema in schemas:
        print(f"\n处理 schema: {schema}")
        
        schema_info = {
            "tables": {},
            "sequences": [],
            "enums": []
        }
        
        # 获取表列表
        tables = get_tables_in_schema(engine, schema)
        print(f"  发现 {len(tables)} 个表")
        
        for table_info in tables:
            table_name = table_info["table_name"]
            print(f"    处理表: {table_name}")
            
            # 获取列信息
            columns = get_table_columns(engine, schema, table_name)
            
            # 获取约束
            constraints = get_table_constraints(engine, schema, table_name)
            
            # 获取索引
            indexes = get_table_indexes(engine, schema, table_name)
            
            # 获取行数估计
            row_count = get_table_row_count(engine, schema, table_name)
            
            schema_info["tables"][table_name] = {
                "comment": table_info["table_comment"],
                "column_count": len(columns),
                "row_count_estimate": row_count,
                "columns": columns,
                "constraints": constraints,
                "indexes": indexes
            }
        
        # 获取序列
        schema_info["sequences"] = get_sequences(engine, schema)
        if schema_info["sequences"]:
            print(f"  发现 {len(schema_info['sequences'])} 个序列")
        
        # 获取枚举
        schema_info["enums"] = get_enums(engine, schema)
        if schema_info["enums"]:
            print(f"  发现 {len(schema_info['enums'])} 个枚举类型")
        
        result["schemas"][schema] = schema_info
    
    return result


def generate_markdown(schema_info: Dict[str, Any]) -> str:
    """生成Markdown格式的文档"""
    lines = []
    
    # 标题
    lines.append("# 数据库Schema信息文档\n")
    lines.append(f"**数据库**: {schema_info['database']['database_name']}\n")
    lines.append(f"**导出时间**: {schema_info['database']['export_time']}\n")
    lines.append(f"**数据库版本**: {schema_info['database']['version']}\n")
    lines.append(f"**编码**: {schema_info['database']['encoding']}\n")
    
    # 目录
    lines.append("\n## 目录\n")
    for schema_name in schema_info["schemas"]:
        lines.append(f"- [{schema_name}](#{schema_name})")
        for table_name in schema_info["schemas"][schema_name]["tables"]:
            lines.append(f"  - [{table_name}](#{schema_name}-{table_name})")
    
    # 每个schema的详细信息
    for schema_name, schema_data in schema_info["schemas"].items():
        lines.append(f"\n---\n\n## {schema_name}\n")
        
        table_count = len(schema_data["tables"])
        lines.append(f"**表数量**: {table_count}\n")
        
        # 枚举类型
        if schema_data["enums"]:
            lines.append("\n### 枚举类型\n")
            for enum in schema_data["enums"]:
                lines.append(f"- **{enum['enum_name']}**: {', '.join(enum['values'])}")
        
        # 每个表的详细信息
        for table_name, table_data in schema_data["tables"].items():
            lines.append(f"\n### {table_name} {{#{schema_name}-{table_name}}}\n")
            
            if table_data["comment"]:
                lines.append(f"**说明**: {table_data['comment']}\n")
            
            lines.append(f"**字段数**: {table_data['column_count']} | **估计行数**: {table_data['row_count_estimate']:,}\n")
            
            # 主键
            if table_data["constraints"]["primary_key"]:
                pk = ", ".join(table_data["constraints"]["primary_key"])
                lines.append(f"**主键**: {pk}\n")
            
            # 字段表格
            lines.append("\n#### 字段列表\n")
            lines.append("| 序号 | 字段名 | 类型 | 可空 | 默认值 | 说明 |")
            lines.append("|------|--------|------|------|--------|------|")
            
            for col in table_data["columns"]:
                nullable = "✓" if col["is_nullable"] else "✗"
                default = col["default"] if col["default"] else "-"
                # 截断过长的默认值
                if len(str(default)) > 30:
                    default = str(default)[:27] + "..."
                comment = col["comment"] if col["comment"] else "-"
                lines.append(f"| {col['position']} | {col['name']} | {col['type_display']} | {nullable} | {default} | {comment} |")
            
            # 外键
            if table_data["constraints"]["foreign_keys"]:
                lines.append("\n#### 外键关系\n")
                for fk in table_data["constraints"]["foreign_keys"]:
                    lines.append(f"- `{fk['column']}` → `{fk['ref_schema']}.{fk['ref_table']}.{fk['ref_column']}`")
            
            # 唯一约束
            if table_data["constraints"]["unique"]:
                lines.append("\n#### 唯一约束\n")
                for uc in table_data["constraints"]["unique"]:
                    cols = ", ".join(uc["columns"])
                    lines.append(f"- {uc['constraint_name']}: ({cols})")
            
            # 索引（排除主键索引）
            non_pk_indexes = [idx for idx in table_data["indexes"] if not idx["is_primary"]]
            if non_pk_indexes:
                lines.append("\n#### 索引\n")
                for idx in non_pk_indexes:
                    unique = "[唯一]" if idx["is_unique"] else ""
                    cols = ", ".join(idx["columns"])
                    lines.append(f"- {idx['index_name']} {unique}: ({cols}) [{idx['index_type']}]")
    
    return "\n".join(lines)


def generate_ddl_summary(schema_info: Dict[str, Any]) -> str:
    """生成简化的DDL摘要，便于AI理解"""
    lines = []
    
    lines.append("-- 数据库Schema DDL摘要")
    lines.append(f"-- 数据库: {schema_info['database']['database_name']}")
    lines.append(f"-- 导出时间: {schema_info['database']['export_time']}")
    lines.append("")
    
    for schema_name, schema_data in schema_info["schemas"].items():
        lines.append(f"-- ========== Schema: {schema_name} ==========")
        lines.append("")
        
        # 枚举类型
        for enum in schema_data["enums"]:
            values = ", ".join([f"'{v}'" for v in enum["values"]])
            lines.append(f"CREATE TYPE {schema_name}.{enum['enum_name']} AS ENUM ({values});")
        
        if schema_data["enums"]:
            lines.append("")
        
        # 表
        for table_name, table_data in schema_data["tables"].items():
            comment = f" -- {table_data['comment']}" if table_data["comment"] else ""
            lines.append(f"CREATE TABLE {schema_name}.\"{table_name}\" ({comment}")
            
            col_defs = []
            for col in table_data["columns"]:
                nullable = "" if col["is_nullable"] else " NOT NULL"
                default = f" DEFAULT {col['default']}" if col["default"] else ""
                col_comment = f"  -- {col['comment']}" if col["comment"] else ""
                col_defs.append(f"    \"{col['name']}\" {col['type_display']}{nullable}{default}{col_comment}")
            
            # 主键
            if table_data["constraints"]["primary_key"]:
                pk_cols = ", ".join([f'"{c}"' for c in table_data["constraints"]["primary_key"]])
                col_defs.append(f"    PRIMARY KEY ({pk_cols})")
            
            lines.append(",\n".join(col_defs))
            lines.append(");")
            lines.append("")
    
    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(description="导出数据库Schema信息")
    parser.add_argument(
        "--format", 
        choices=["json", "markdown", "ddl", "all"], 
        default="all",
        help="输出格式: json, markdown, ddl, 或 all (默认: all)"
    )
    parser.add_argument(
        "--output", 
        type=str, 
        default=None,
        help="输出目录 (默认: scripts/db/output)"
    )
    parser.add_argument("--host", type=str, default=None, help="数据库主机")
    parser.add_argument("--port", type=int, default=None, help="数据库端口")
    parser.add_argument("--db", type=str, default=None, help="数据库名")
    parser.add_argument("--user", type=str, default=None, help="数据库用户")
    parser.add_argument("--password", type=str, default=None, help="数据库密码")
    
    args = parser.parse_args()
    
    # 确定输出目录
    if args.output:
        output_dir = Path(args.output)
    else:
        output_dir = Path(__file__).parent / "output"
    
    output_dir.mkdir(parents=True, exist_ok=True)
    
    # 构建数据库连接URL
    if args.host and args.db and args.user:
        # 使用命令行参数
        host = args.host
        port = args.port or 5432
        db_name = args.db
        user = args.user
        password = args.password or ""
        database_url = f"postgresql+psycopg://{user}:{password}@{host}:{port}/{db_name}"
    else:
        # 从环境变量或.env文件获取
        database_url = get_database_url_from_env()
    
    # 解析连接信息用于显示
    import re
    match = re.search(r'@([^:]+):(\d+)/(.+)$', database_url)
    if match:
        display_host = match.group(1)
        display_port = match.group(2)
        display_db = match.group(3)
        print(f"连接数据库: {display_host}:{display_port}/{display_db}")
    
    # 创建数据库连接
    engine = create_engine(
        database_url,
        pool_pre_ping=True
    )
    
    try:
        # 导出schema信息
        schema_info = export_full_schema_info(engine)
        
        # 统计信息
        total_tables = sum(
            len(s["tables"]) 
            for s in schema_info["schemas"].values()
        )
        total_columns = sum(
            sum(t["column_count"] for t in s["tables"].values())
            for s in schema_info["schemas"].values()
        )
        
        print(f"\n统计: {len(schema_info['schemas'])} 个schema, {total_tables} 个表, {total_columns} 个字段")
        
        # 输出文件
        if args.format in ["json", "all"]:
            json_file = output_dir / "schema_info.json"
            with open(json_file, "w", encoding="utf-8") as f:
                json.dump(schema_info, f, ensure_ascii=False, indent=2)
            print(f"\n已导出JSON: {json_file}")
        
        if args.format in ["markdown", "all"]:
            md_file = output_dir / "schema_info.md"
            md_content = generate_markdown(schema_info)
            with open(md_file, "w", encoding="utf-8") as f:
                f.write(md_content)
            print(f"已导出Markdown: {md_file}")
        
        if args.format in ["ddl", "all"]:
            ddl_file = output_dir / "schema_ddl_summary.sql"
            ddl_content = generate_ddl_summary(schema_info)
            with open(ddl_file, "w", encoding="utf-8") as f:
                f.write(ddl_content)
            print(f"已导出DDL摘要: {ddl_file}")
        
        print("\n完成!")
        
    except Exception as e:
        print(f"错误: {e}")
        import traceback
        traceback.print_exc()
        sys.exit(1)
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
