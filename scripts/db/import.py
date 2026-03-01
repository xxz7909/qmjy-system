"""
数据库导入脚本
从JSON文件导入数据到数据库
"""

import sys
import os
import json
from pathlib import Path
from typing import Any, Dict, List, Optional
from datetime import datetime, date
from decimal import Decimal

# 添加backend目录到路径
backend_dir = Path(__file__).resolve().parents[2] / "backend"
sys.path.insert(0, str(backend_dir))

from sqlalchemy import create_engine, text, inspect, Table, MetaData
from sqlalchemy.engine import make_url
from sqlalchemy.orm import sessionmaker, Session
from sqlalchemy.exc import IntegrityError

from app.core.config import settings
from app.core.database import init_db


def parse_datetime(value: Any) -> Any:
    """解析日期时间字符串"""
    if value is None:
        return None
    
    if isinstance(value, str):
        try:
            # 尝试解析ISO格式的日期时间
            if 'T' in value:
                return datetime.fromisoformat(value.replace('Z', '+00:00'))
            else:
                return datetime.fromisoformat(value)
        except (ValueError, AttributeError):
            pass
    
    return value


def infer_column_type(value: Any) -> str:
    """根据值推断PostgreSQL列类型"""
    if value is None:
        return "TEXT"
    if isinstance(value, bool):
        return "BOOLEAN"
    if isinstance(value, int):
        return "BIGINT"
    if isinstance(value, float):
        return "DOUBLE PRECISION"
    if isinstance(value, Decimal):
        return "DOUBLE PRECISION"
    if isinstance(value, (dict, list)):
        return "JSONB"
    if isinstance(value, (datetime, date)):
        return "TIMESTAMPTZ"
    if isinstance(value, bytes):
        return "BYTEA"
    if isinstance(value, str):
        parsed = parse_datetime(value)
        if isinstance(parsed, datetime):
            return "TIMESTAMPTZ"
        return "TEXT"
    return "TEXT"


def infer_table_columns(data: List[Dict]) -> Dict[str, str]:
    """从数据中推断列名和类型"""
    column_types: Dict[str, str] = {}
    for row in data:
        for key, value in row.items():
            if key not in column_types:
                column_types[key] = infer_column_type(value)
            else:
                if column_types[key] == "TEXT" and value is not None:
                    column_types[key] = infer_column_type(value)
    return column_types


def ensure_schema_and_table(engine, schema: str, table: str, data: List[Dict]) -> bool:
    """确保schema存在并校验table已由主干逻辑创建（不再推断建表）"""
    try:
        with engine.begin() as conn:
            conn.execute(text(f'CREATE SCHEMA IF NOT EXISTS "{schema}"'))

        inspector = inspect(engine)
        if inspector.has_table(table, schema=schema):
            return True
        print(f"  ✗ 表 {schema}.{table} 不存在（请先执行 init_db 创建表结构）")
        return False
    except Exception as e:
        print(f"  ✗ 创建表失败 {schema}.{table}: {str(e)}")
        return False


def ensure_database_exists() -> bool:
    """确保目标数据库存在，不存在则创建"""
    try:
        url = make_url(settings.DATABASE_URL)
        target_db = url.database
        if not target_db:
            print("❌ 数据库名未配置，无法创建数据库")
            return False

        admin_url = url.set(database="postgres")
        admin_engine = create_engine(
            admin_url,
            pool_pre_ping=True,
            echo=False,
            isolation_level="AUTOCOMMIT"
        )

        with admin_engine.connect() as conn:
            result = conn.execute(
                text("SELECT 1 FROM pg_database WHERE datname = :dbname"),
                {"dbname": target_db}
            ).scalar()

            if result:
                return True

            conn.execute(text(f'CREATE DATABASE "{target_db}"'))
            print(f"✅ 已创建数据库: {target_db}")
            return True
    except Exception as e:
        print(f"❌ 创建数据库失败: {str(e)}")
        return False


def load_json_data(json_file: Path) -> List[Dict]:
    """加载JSON文件数据"""
    try:
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        if not isinstance(data, list):
            data = [data]
        return data
    except Exception as e:
        print(f"  ✗ 加载JSON文件失败: {str(e)}")
        return []


def get_table_columns(engine, schema: str, table: str) -> List[str]:
    """获取表的列名列表"""
    inspector = inspect(engine)
    columns = inspector.get_columns(table, schema=schema)
    return [col['name'] for col in columns]


def get_table_column_type_map(engine, schema: str, table: str) -> Dict[str, str]:
    """获取表的列类型映射（小写字符串）"""
    inspector = inspect(engine)
    columns = inspector.get_columns(table, schema=schema)
    type_map: Dict[str, str] = {}
    for col in columns:
        col_type = col.get("type")
        type_map[col["name"]] = str(col_type).lower() if col_type is not None else ""
    return type_map


def get_table_primary_keys(engine, schema: str, table: str) -> List[str]:
    """获取表的主键列名列表"""
    inspector = inspect(engine)
    pk_constraint = inspector.get_pk_constraint(table, schema=schema)
    return pk_constraint.get('constrained_columns', []) if pk_constraint else []


def get_table_foreign_keys(engine, schema: str, table: str) -> List[Dict]:
    """获取表的外键信息"""
    inspector = inspect(engine)
    try:
        fks = inspector.get_foreign_keys(table, schema=schema)
        return fks
    except Exception:
        return []


def sort_tables_by_dependency(engine, schema: str, table_files: List[Path]) -> List[Path]:
    """
    按照外键依赖关系排序表文件
    父表优先，子表靠后
    """
    inspector = inspect(engine)
    
    # 获取所有表名到文件的映射
    table_to_file = {f.stem: f for f in table_files}
    tables = list(table_to_file.keys())
    
    # 构建依赖图 (table -> [依赖的表])
    dependencies = {t: set() for t in tables}
    
    for table in tables:
        if not inspector.has_table(table, schema=schema):
            continue
        try:
            fks = inspector.get_foreign_keys(table, schema=schema)
            for fk in fks:
                ref_table = fk.get('referred_table')
                ref_schema = fk.get('referred_schema') or schema
                # 只处理同schema的依赖
                if ref_schema == schema and ref_table in tables:
                    dependencies[table].add(ref_table)
        except Exception:
            pass
    
    # 拓扑排序 (Kahn算法)
    # 计算入度
    in_degree = {t: 0 for t in tables}
    for t, deps in dependencies.items():
        for dep in deps:
            if dep in in_degree:
                in_degree[t] += 1
    
    # 入度为0的节点队列
    queue = [t for t in tables if in_degree[t] == 0]
    sorted_tables = []
    
    while queue:
        # 按字母顺序选择，保持稳定性
        queue.sort()
        table = queue.pop(0)
        sorted_tables.append(table)
        
        # 更新依赖此表的表的入度
        for t, deps in dependencies.items():
            if table in deps:
                in_degree[t] -= 1
                if in_degree[t] == 0 and t not in sorted_tables and t not in queue:
                    queue.append(t)
    
    # 处理循环依赖（剩余的表按字母顺序添加）
    remaining = [t for t in tables if t not in sorted_tables]
    if remaining:
        remaining.sort()
        sorted_tables.extend(remaining)
    
    return [table_to_file[t] for t in sorted_tables]


def sort_schemas_by_dependency(engine, schema_dirs: List[Path]) -> List[Path]:
    """
    按照跨 schema 外键依赖关系排序 schema 目录
    被依赖的 schema 优先导入
    """
    inspector = inspect(engine)
    schema_names = [d.name for d in schema_dirs]
    schema_to_dir = {d.name: d for d in schema_dirs}

    # 构建依赖图 (schema -> [依赖的 schema])
    dependencies = {s: set() for s in schema_names}

    for schema in schema_names:
        try:
            tables = inspector.get_table_names(schema=schema)
        except Exception:
            tables = []
        for table in tables:
            try:
                fks = inspector.get_foreign_keys(table, schema=schema)
            except Exception:
                fks = []
            for fk in fks:
                ref_schema = fk.get("referred_schema")
                if ref_schema and ref_schema in schema_names and ref_schema != schema:
                    dependencies[schema].add(ref_schema)

    # 拓扑排序 (Kahn算法)
    in_degree = {s: 0 for s in schema_names}
    for s, deps in dependencies.items():
        for dep in deps:
            if dep in in_degree:
                in_degree[s] += 1

    queue = [s for s in schema_names if in_degree[s] == 0]
    sorted_schemas = []

    while queue:
        queue.sort()
        schema = queue.pop(0)
        sorted_schemas.append(schema)
        for s, deps in dependencies.items():
            if schema in deps:
                in_degree[s] -= 1
                if in_degree[s] == 0 and s not in sorted_schemas and s not in queue:
                    queue.append(s)

    remaining = [s for s in schema_names if s not in sorted_schemas]
    if remaining:
        remaining.sort()
        sorted_schemas.extend(remaining)

    return [schema_to_dir[s] for s in sorted_schemas]


def reset_all_sequences(engine) -> int:
    """
    重置所有表的自增序列值为当前最大ID+1
    这是数据迁移后必须执行的步骤，否则插入新数据时会出现主键冲突
    
    Returns:
        重置的序列数量
    """
    reset_sql = """
    DO $$
    DECLARE
        r RECORD;
        max_id BIGINT;
    BEGIN
        FOR r IN (
            SELECT 
                n.nspname AS schema_name,
                t.relname AS table_name,
                a.attname AS column_name,
                pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname) AS sequence_name
            FROM pg_class t
            JOIN pg_namespace n ON n.oid = t.relnamespace
            JOIN pg_attribute a ON a.attrelid = t.oid
            WHERE t.relkind = 'r'
              AND a.attnum > 0
              AND NOT a.attisdropped
              AND pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname) IS NOT NULL
              AND n.nspname NOT IN ('pg_catalog', 'information_schema')
        )
        LOOP
            EXECUTE format('SELECT COALESCE(MAX(%I), 0) FROM %I.%I', r.column_name, r.schema_name, r.table_name) INTO max_id;
            EXECUTE format('SELECT setval(%L, %s + 1, false)', r.sequence_name, max_id);
            RAISE NOTICE 'Reset sequence % to %', r.sequence_name, max_id + 1;
        END LOOP;
    END $$;
    """
    
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    count = 0
    
    try:
        # 先获取序列数量
        count_sql = """
        SELECT COUNT(*) FROM (
            SELECT pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname)
            FROM pg_class t
            JOIN pg_namespace n ON n.oid = t.relnamespace
            JOIN pg_attribute a ON a.attrelid = t.oid
            WHERE t.relkind = 'r'
              AND a.attnum > 0
              AND NOT a.attisdropped
              AND pg_get_serial_sequence(n.nspname || '."' || t.relname || '"', a.attname) IS NOT NULL
              AND n.nspname NOT IN ('pg_catalog', 'information_schema')
        ) sub
        """
        result = session.execute(text(count_sql))
        count = result.scalar() or 0
        
        # 执行重置
        session.execute(text(reset_sql))
        session.commit()
        print(f"  ✓ 已重置 {count} 个自增序列")
    except Exception as e:
        print(f"  ✗ 重置序列失败: {str(e)}")
        session.rollback()
    finally:
        session.close()
    
    return count


def import_table_data(
    engine,
    schema: str,
    table: str,
    data: List[Dict],
    clear_existing: bool = False,
    conflict_mode: str = "upsert"
) -> tuple[int, int, int]:
    """
    导入数据到指定表
    
    Args:
        engine: 数据库引擎
        schema: schema名称
        table: 表名
        data: 要导入的数据列表
        clear_existing: 是否清空现有数据
    
    Returns:
        (成功数, 失败数)
    """
    if not data:
        return 0, 0, 0
    
    SessionLocal = sessionmaker(bind=engine)
    session = SessionLocal()
    
    success_count = 0
    fail_count = 0
    skipped_count = 0
    
    try:
        # 如果需要清空现有数据
        if clear_existing:
            try:
                session.execute(text(f'TRUNCATE TABLE "{schema}"."{table}" CASCADE'))
                session.commit()
                print(f"  ✓ 已清空表 {schema}.{table}")
            except Exception as e:
                print(f"  ⚠ 清空表失败（可能表不存在或有关联）: {str(e)}")
                session.rollback()
        
        # 获取表的列信息和主键（若不存在则创建）
        try:
            if not ensure_schema_and_table(engine, schema, table, data):
                session.close()
                return 0, len(data), 0
            columns = get_table_columns(engine, schema, table)
            column_type_map = get_table_column_type_map(engine, schema, table)
            primary_keys = get_table_primary_keys(engine, schema, table)
        except Exception as e:
            print(f"  ✗ 获取表结构失败: {str(e)}")
            session.close()
            return 0, len(data), 0
        
        # 批量插入数据
        for idx, row in enumerate(data):
            try:
                # 过滤掉表中不存在的列
                filtered_row = {k: v for k, v in row.items() if k in columns}
                
                # 处理日期时间字段（列类型为 date/timestamp 的，无法解析则置空）
                for key, value in filtered_row.items():
                    if value is None or not isinstance(value, str):
                        continue
                    col_type = column_type_map.get(key, "")
                    if "timestamp" in col_type or col_type == "date" or col_type.endswith(" date"):
                        parsed = parse_datetime(value)
                        if isinstance(parsed, (datetime, date)):
                            filtered_row[key] = parsed
                        else:
                            filtered_row[key] = None

                # JSON/复杂结构统一转为JSON字符串，避免 psycopg 无法适配 dict/list
                for key, value in filtered_row.items():
                    if isinstance(value, (dict, list)):
                        filtered_row[key] = json.dumps(value, ensure_ascii=False)
                
                # 构建INSERT语句
                columns_str = ', '.join([f'"{col}"' for col in filtered_row.keys()])
                values_str = ', '.join([f':{col}' for col in filtered_row.keys()])
                
                # 如果有主键，使用ON CONFLICT处理冲突
                if primary_keys and all(pk in filtered_row for pk in primary_keys):
                    pk_str = ', '.join([f'"{pk}"' for pk in primary_keys])
                    if conflict_mode == "skip":
                        insert_sql = text(f'''
                            INSERT INTO "{schema}"."{table}" ({columns_str})
                            VALUES ({values_str})
                            ON CONFLICT ({pk_str}) DO NOTHING
                        ''')
                    else:
                        update_columns = [col for col in filtered_row.keys() if col not in primary_keys]
                        if update_columns:
                            update_str = ', '.join([f'"{col}" = EXCLUDED."{col}"' for col in update_columns])
                            insert_sql = text(f'''
                                INSERT INTO "{schema}"."{table}" ({columns_str})
                                VALUES ({values_str})
                                ON CONFLICT ({pk_str}) DO UPDATE SET {update_str}
                            ''')
                        else:
                            insert_sql = text(f'''
                                INSERT INTO "{schema}"."{table}" ({columns_str})
                                VALUES ({values_str})
                                ON CONFLICT ({pk_str}) DO NOTHING
                            ''')
                else:
                    insert_sql = text(f'''
                        INSERT INTO "{schema}"."{table}" ({columns_str})
                        VALUES ({values_str})
                    ''')
                
                session.execute(insert_sql, filtered_row)
                success_count += 1
                
            except IntegrityError as e:
                # 主键冲突或其他完整性错误，跳过这条记录
                print(f"  ⚠ 第 {idx + 1} 条记录导入失败（可能已存在或违反约束）: {str(e)[:100]}")
                skipped_count += 1
                session.rollback()
                    
            except Exception as e:
                print(f"  ✗ 第 {idx + 1} 条记录导入失败: {str(e)[:100]}")
                fail_count += 1
                session.rollback()
        
        # 提交所有更改
        session.commit()
        
    except Exception as e:
        print(f"  ✗ 导入过程出错: {str(e)}")
        session.rollback()
        fail_count += len(data) - success_count
    finally:
        session.close()
    
    return success_count, fail_count, skipped_count


def import_database(
    import_dir: Path,
    clear_existing: bool = False,
    schema_filter: Optional[List[str]] = None,
    conflict_mode: str = "upsert"
) -> bool:
    """
    从目录导入数据库数据
    
    Args:
        import_dir: 导入数据目录（应包含schema子目录）
        clear_existing: 是否清空现有数据
        schema_filter: 只导入指定的schema列表（None表示导入所有）
    
    Returns:
        是否成功
    """
    if not import_dir.exists():
        print(f"❌ 导入目录不存在: {import_dir}")
        return False
    
    print("=" * 60)
    print("开始导入数据库数据")
    print("=" * 60)
    print(f"数据库: {settings.DB_NAME}")
    print(f"主机: {settings.DB_HOST}:{settings.DB_PORT}")
    print(f"导入目录: {import_dir}")
    print(f"清空现有数据: {clear_existing}")
    print(f"冲突处理: {'更新(Upsert)' if conflict_mode == 'upsert' else '跳过(Skip)'}")
    print("=" * 60)
    
    # 创建数据库引擎
    try:
        if not ensure_database_exists():
            return False
        # 使用主干 init_db 创建完整表结构与字段类型
        if not init_db():
            print("❌ init_db 执行失败，停止导入")
            return False
        engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=False
        )
    except Exception as e:
        print(f"❌ 连接数据库失败: {str(e)}")
        return False
    
    # 检查是否有元数据文件
    metadata_file = import_dir / "_metadata.json"
    if metadata_file.exists():
        with open(metadata_file, 'r', encoding='utf-8') as f:
            metadata = json.load(f)
        print(f"\n导入元数据:")
        print(f"  导出时间: {metadata.get('export_time', '未知')}")
        print(f"  源数据库: {metadata.get('database', '未知')}")
        print(f"  总表数: {metadata.get('total_tables', 0)}")
        print(f"  总记录数: {metadata.get('total_records', 0)}")
    
    # 获取所有schema目录
    schema_dirs = [d for d in import_dir.iterdir() if d.is_dir() and not d.name.startswith('_')]
    
    if schema_filter:
        schema_dirs = [d for d in schema_dirs if d.name in schema_filter]
    
    if not schema_dirs:
        print("❌ 未找到任何schema目录")
        return False

    # 按跨 schema 依赖关系排序（如 academic 依赖 config）
    try:
        schema_dirs = sort_schemas_by_dependency(engine, schema_dirs)
        print("\n已按跨 schema 依赖关系排序导入顺序")
    except Exception as e:
        print(f"\n⚠ 跨 schema 依赖排序失败，使用默认顺序: {str(e)[:50]}")
    
    print(f"\n发现 {len(schema_dirs)} 个schema目录")
    
    # 统计信息
    total_tables = 0
    total_success = 0
    total_fail = 0
    total_skipped = 0
    failed_tables = []
    
    # 遍历每个schema目录
    for schema_dir in schema_dirs:
        schema = schema_dir.name
        print(f"\n📁 Schema: {schema}")
        
        # 获取该schema下的所有JSON文件
        json_files = list(schema_dir.glob("*.json"))
        print(f"  发现 {len(json_files)} 个表文件")
        
        # 按外键依赖排序表文件（父表优先）
        try:
            json_files = sort_tables_by_dependency(engine, schema, json_files)
            print(f"  已按依赖关系排序表导入顺序")
        except Exception as e:
            print(f"  ⚠ 依赖排序失败，使用默认顺序: {str(e)[:50]}")
        
        # 导入每个表的数据
        for json_file in json_files:
            table = json_file.stem  # 文件名（不含扩展名）作为表名
            print(f"  📄 {schema}.{table}...")
            
            # 加载数据
            data = load_json_data(json_file)
            if not data:
                print(f"    ⚠ 文件为空或加载失败，跳过")
                continue
            
            # 导入数据
            try:
                success, fail, skipped = import_table_data(
                    engine, schema, table, data, clear_existing, conflict_mode
                )
                total_tables += 1
                total_success += success
                total_fail += fail
                total_skipped += skipped
                
                if fail > 0:
                    failed_tables.append(f"{schema}.{table}")
                
                print(f"    ✓ 成功: {success}, 失败: {fail}, 跳过: {skipped}")
            except Exception as e:
                print(f"    ✗ 导入失败: {str(e)}")
                failed_tables.append(f"{schema}.{table}")
                total_fail += len(data)
    
    # 重置所有自增序列（数据迁移后必须执行）
    print(f"\n🔄 重置自增序列...")
    reset_all_sequences(engine)
    
    # 打印总结
    print("\n" + "=" * 60)
    print("导入完成")
    print("=" * 60)
    print(f"总表数: {total_tables}")
    print(f"成功记录数: {total_success}")
    print(f"失败记录数: {total_fail}")
    print(f"跳过记录数: {total_skipped}")
    if failed_tables:
        print(f"失败表数: {len(failed_tables)}")
        print(f"失败表列表: {', '.join(failed_tables)}")
    print("=" * 60)
    
    return len(failed_tables) == 0 and total_fail == 0


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="从JSON文件导入数据库数据")
    parser.add_argument(
        "import_dir",
        type=str,
        help="导入数据目录路径（应包含schema子目录）"
    )
    parser.add_argument(
        "--clear",
        action="store_true",
        help="导入前清空现有数据（危险操作）"
    )
    parser.add_argument(
        "--schema",
        type=str,
        nargs="+",
        help="只导入指定的schema（可指定多个）"
    )
    parser.add_argument(
        "--conflict",
        choices=["upsert", "skip"],
        default="upsert",
        help="主键冲突时的处理方式：upsert=更新现有记录，skip=跳过（默认: upsert）"
    )
    
    args = parser.parse_args()
    
    import_dir = Path(args.import_dir)
    schema_filter = args.schema if args.schema else None
    
    success = import_database(import_dir, args.clear, schema_filter, args.conflict)
    sys.exit(0 if success else 1)

