"""
数据库导出脚本
导出所有schema下的所有表数据为JSON文件
"""

import sys
import os
import json
from pathlib import Path
from datetime import datetime, date, time
from decimal import Decimal
from typing import Any, Dict, List, Optional

# 添加backend目录到路径
backend_dir = Path(__file__).resolve().parents[2] / "backend"
sys.path.insert(0, str(backend_dir))

from sqlalchemy import create_engine, text, inspect
from sqlalchemy.orm import sessionmaker, Session

from app.core.config import settings


class DateTimeEncoder(json.JSONEncoder):
    """自定义JSON编码器，处理日期时间等特殊类型"""
    
    def default(self, obj: Any) -> Any:
        if isinstance(obj, (datetime, date)):
            return obj.isoformat()
        if isinstance(obj, time):
            return obj.isoformat()
        if isinstance(obj, Decimal):
            return float(obj)
        if isinstance(obj, bytes):
            return obj.decode('utf-8', errors='replace')
        return super().default(obj)


def get_all_schemas(engine) -> List[str]:
    """获取数据库中所有schema列表"""
    schemas = []
    with engine.connect() as conn:
        # 查询所有非系统schema
        result = conn.execute(text("""
            SELECT schema_name 
            FROM information_schema.schemata 
            WHERE schema_name NOT IN ('pg_catalog', 'pg_toast', 'information_schema', 'pg_toast_temp_1')
            ORDER BY schema_name
        """))
        schemas = [row[0] for row in result]
    return schemas


def get_all_tables_in_schema(engine, schema: str) -> List[str]:
    """获取指定schema下的所有表名"""
    tables = []
    with engine.connect() as conn:
        result = conn.execute(text("""
            SELECT table_name 
            FROM information_schema.tables 
            WHERE table_schema = :schema
            AND table_type = 'BASE TABLE'
            ORDER BY table_name
        """), {"schema": schema})
        tables = [row[0] for row in result]
    return tables


def export_table_data(engine, schema: str, table: str, output_dir: Path) -> int:
    """
    导出指定表的数据到JSON文件
    
    Returns:
        导出的记录数
    """
    output_file = output_dir / f"{table}.json"
    
    try:
        with engine.connect() as conn:
            # 查询表数据
            query = text(f'SELECT * FROM "{schema}"."{table}"')
            result = conn.execute(query)
            
            # 获取列名
            columns = result.keys()
            
            # 转换为字典列表
            rows = []
            for row in result:
                row_dict = {}
                for col in columns:
                    value = getattr(row, col)
                    row_dict[col] = value
                rows.append(row_dict)
            
            # 保存为JSON文件
            with open(output_file, 'w', encoding='utf-8') as f:
                json.dump(rows, f, ensure_ascii=False, indent=2, cls=DateTimeEncoder)
            
            count = len(rows)
            print(f"  ✓ {schema}.{table}: {count} 条记录 -> {output_file.name}")
            return count
            
    except Exception as e:
        print(f"  ✗ {schema}.{table}: 导出失败 - {str(e)}")
        return 0


def export_database(output_base_dir: Path = None, schema_filter: Optional[List[str]] = None) -> bool:
    """
    导出整个数据库的所有数据
    
    Args:
        output_base_dir: 输出目录，默认为 scripts/db/export_data
        schema_filter: 仅导出指定的schema列表（可选）
    
    Returns:
        是否成功
    """
    if output_base_dir is None:
        output_base_dir = Path(__file__).parent / "export_data"
    
    # 创建输出目录
    output_base_dir.mkdir(parents=True, exist_ok=True)
    
    # 创建时间戳目录
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    export_dir = output_base_dir / timestamp
    export_dir.mkdir(parents=True, exist_ok=True)
    
    print("=" * 60)
    print("开始导出数据库数据")
    print("=" * 60)
    print(f"数据库: {settings.DB_NAME}")
    print(f"主机: {settings.DB_HOST}:{settings.DB_PORT}")
    print(f"输出目录: {export_dir}")
    print("=" * 60)
    
    # 创建数据库引擎
    try:
        engine = create_engine(
            settings.DATABASE_URL,
            pool_pre_ping=True,
            echo=False
        )
    except Exception as e:
        print(f"❌ 连接数据库失败: {str(e)}")
        return False
    
    # 获取所有schema
    try:
        schemas = get_all_schemas(engine)
        if schema_filter:
            requested = [s.strip() for s in schema_filter if s.strip()]
            schema_set = set(schemas)
            missing = [s for s in requested if s not in schema_set]
            schemas = [s for s in schemas if s in set(requested)]
            if missing:
                print(f"\n⚠️  以下schema不存在，已跳过: {', '.join(missing)}")
        if not schemas:
            print("❌ 未匹配到任何schema，导出终止")
            return False
        print(f"\n发现 {len(schemas)} 个schema: {', '.join(schemas)}")
    except Exception as e:
        print(f"❌ 获取schema列表失败: {str(e)}")
        return False
    
    # 统计信息
    total_tables = 0
    total_records = 0
    failed_tables = []
    
    # 遍历每个schema
    for schema in schemas:
        print(f"\n📁 Schema: {schema}")
        schema_dir = export_dir / schema
        schema_dir.mkdir(parents=True, exist_ok=True)
        
        # 获取该schema下的所有表
        try:
            tables = get_all_tables_in_schema(engine, schema)
            print(f"  发现 {len(tables)} 个表")
        except Exception as e:
            print(f"  ❌ 获取表列表失败: {str(e)}")
            continue
        
        # 导出每个表的数据
        for table in tables:
            try:
                count = export_table_data(engine, schema, table, schema_dir)
                total_tables += 1
                total_records += count
            except Exception as e:
                print(f"  ✗ {schema}.{table}: 导出失败 - {str(e)}")
                failed_tables.append(f"{schema}.{table}")
    
    # 保存导出元信息
    metadata = {
        "export_time": datetime.now().isoformat(),
        "database": settings.DB_NAME,
        "host": settings.DB_HOST,
        "port": settings.DB_PORT,
        "schemas": schemas,
        "total_tables": total_tables,
        "total_records": total_records,
        "failed_tables": failed_tables
    }
    
    metadata_file = export_dir / "_metadata.json"
    with open(metadata_file, 'w', encoding='utf-8') as f:
        json.dump(metadata, f, ensure_ascii=False, indent=2)
    
    # 打印总结
    print("\n" + "=" * 60)
    print("导出完成")
    print("=" * 60)
    print(f"总schema数: {len(schemas)}")
    print(f"总表数: {total_tables}")
    print(f"总记录数: {total_records}")
    if failed_tables:
        print(f"失败表数: {len(failed_tables)}")
        print(f"失败表列表: {', '.join(failed_tables)}")
    print(f"导出目录: {export_dir}")
    print("=" * 60)
    
    return len(failed_tables) == 0


if __name__ == "__main__":
    import argparse
    
    parser = argparse.ArgumentParser(description="导出数据库数据为JSON文件")
    parser.add_argument(
        "--output-dir",
        type=str,
        help="输出目录路径（默认: scripts/db/export_data）"
    )
    parser.add_argument(
        "--schema",
        type=str,
        nargs="+",
        help="只导出指定的schema（可指定多个）"
    )
    
    args = parser.parse_args()
    
    output_dir = None
    if args.output_dir:
        output_dir = Path(args.output_dir)
    
    success = export_database(output_dir, args.schema)
    sys.exit(0 if success else 1)

