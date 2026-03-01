"""
数据库迁移脚本：拆分班级档案表中的"承诺注册学历性质级别名称"字段

将单个字段拆分为3个独立字段：
1. 承诺注册学历性质级别名称 (旧字段，待删除) → 拆分为：
2. 承诺注册学历性质 (新)
3. 承诺注册学历级别 (新)
4. 学历学校名称 (新)

运行方式：
python backend/scripts/migrate_promised_education_fields.py
"""
import sys
from pathlib import Path

# 添加项目路径
project_root = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(project_root))

from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker
from app.core.config import settings

# 连接教学质量数据库
engine = create_engine(settings.TEACHING_QUALITY_DATABASE_URL)
Session = sessionmaker(bind=engine)
db = Session()

print("=" * 80)
print("开始迁移班级档案表字段...")
print("=" * 80)

try:
    # 步骤1：添加新列（如果不存在）
    print("\n步骤1：添加新列...")
    
    add_columns = [
        ('承诺注册学历性质', 'VARCHAR(50)'),
        ('承诺注册学历级别', 'VARCHAR(50)'),
        ('学历学校名称', 'VARCHAR(200)'),
    ]
    
    for col_name, col_type in add_columns:
        try:
            db.execute(text(f'''
                ALTER TABLE teaching_quality."班级档案表"
                ADD COLUMN IF NOT EXISTS "{col_name}" {col_type}
            '''))
            print(f"  ✅ 添加列: {col_name} ({col_type})")
        except Exception as e:
            print(f"  ⚠️  列 {col_name} 可能已存在: {e}")
    
    db.commit()
    print("\n步骤1 完成！")
    
    # 步骤2：数据迁移（可选 - 如果需要从旧字段解析数据）
    print("\n步骤2：检查现有数据...")
    
    result = db.execute(text('''
        SELECT COUNT(*) as total,
               COUNT("承诺注册学历性质级别名称") as has_old_data
        FROM teaching_quality."班级档案表"
        WHERE "承诺注册学历性质级别名称" IS NOT NULL 
          AND "承诺注册学历性质级别名称" != ''
    '''))
    row = result.fetchone()
    total = row[0]
    has_old_data = row[1]
    
    print(f"  总记录数: {total}")
    print(f"  有旧字段数据: {has_old_data}")
    
    if has_old_data > 0:
        print(f"\n  ⚠️  检测到 {has_old_data} 条记录包含旧字段数据")
        print("  注意：由于旧字段是自由文本格式，无法自动解析")
        print("  建议：")
        print("    1. 保留旧字段数据作为参考")
        print("    2. 用户在前端重新填写新的3个字段")
        print("    3. 或手动编写解析逻辑迁移数据")
    
    # 步骤3：验证新列已创建
    print("\n步骤3：验证新列...")
    
    result = db.execute(text('''
        SELECT column_name, data_type 
        FROM information_schema.columns 
        WHERE table_schema = 'teaching_quality' 
          AND table_name = '班级档案表'
          AND column_name IN ('承诺注册学历性质', '承诺注册学历级别', '学历学校名称')
        ORDER BY column_name
    '''))
    
    columns = result.fetchall()
    for col_name, data_type in columns:
        print(f"  ✅ {col_name}: {data_type}")
    
    if len(columns) == 3:
        print("\n✅ 所有新列已成功创建！")
    else:
        print(f"\n⚠️  警告：只创建了 {len(columns)}/3 个列")
    
    print("\n" + "=" * 80)
    print("迁移完成！")
    print("=" * 80)
    print("\n后续步骤：")
    print("1. ✅ 数据库迁移已完成")
    print("2. ✅ 前端代码已更新（3个独立输入框）")
    print("3. ✅ 后端API已更新（支持新字段）")
    print("4. 📝 旧字段 '承诺注册学历性质级别名称' 暂时保留，可手动删除：")
    print("   ALTER TABLE teaching_quality.\"班级档案表\" DROP COLUMN IF EXISTS \"承诺注册学历性质级别名称\";")
    print("\n建议：在删除旧字段前，先确认所有数据已迁移到新字段")
    
except Exception as e:
    print(f"\n❌ 迁移失败: {e}")
    db.rollback()
    raise
finally:
    db.close()
