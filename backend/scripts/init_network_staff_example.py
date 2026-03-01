"""
初始化网络专员示例数据
用于演示如何在配置中心添加网络客服和客服主管
"""
import sys
sys.path.insert(0, '.')

from sqlalchemy import text
from app.core.database import engine

def init_network_staff_example():
    """初始化网络专员示例数据"""
    
    # 示例数据：各校区的网络客服和客服主管
    network_staff_data = [
        # 盛邦校区
        {'name': '傅改', 'department': '市场部', 'position': '网络客服', 'contact': '无', 'campus_name': '管理中心'},
        {'name': '梁玉超', 'department': '市场部', 'position': '网络客服', 'contact': '无', 'campus_name': '管理中心'},
        {'name': '吕玉策', 'department': '市场部', 'position': '客服主管', 'contact': '无', 'campus_name': '管理中心'},
        {'name': '商冰雨', 'department': '市场部', 'position': '网络客服', 'contact': '无', 'campus_name': '管理中心'},
        {'name': '李文丽', 'department': '市场部', 'position': '网络客服', 'contact': '无', 'campus_name': '管理中心'},
        {'name': '张肖肖', 'department': '市场部', 'position': '网络客服', 'contact': '无', 'campus_name': '管理中心'},
        
        # 其他校区可以根据实际情况添加
        # {'name': '网络客服A', 'department': '市场部', 'position': '网络客服', 'contact': '13800138001', 'campus_name': '龙城校区'},
        # {'name': '网络客服B', 'department': '市场部', 'position': '网络客服', 'contact': '13800138002', 'campus_name': '北美校区'},
    ]
    
    with engine.connect() as conn:
        print("="*70)
        print("🚀 开始初始化网络专员示例数据")
        print("="*70)
        print()
        
        # 1. 检查表是否存在
        result = conn.execute(text("""
            SELECT EXISTS (
                SELECT FROM information_schema.tables 
                WHERE table_schema = 'config' 
                AND table_name = 'employees'
            )
        """))
        table_exists = result.scalar()
        
        if not table_exists:
            print("❌ 错误：config.employees 表不存在")
            print("请先运行创建表的脚本：backend/scripts/create_employee_config_table.py")
            return
        
        print("✅ config.employees 表已存在")
        print()
        
        # 2. 检查是否已有数据
        result = conn.execute(text("""
            SELECT COUNT(*) 
            FROM config.employees 
            WHERE position IN ('网络客服', '客服主管')
        """))
        existing_count = result.scalar()
        
        if existing_count > 0:
            print(f"⚠️  警告：已存在 {existing_count} 条网络客服/客服主管数据")
            print("是否继续添加示例数据？(y/n): ", end='')
            choice = input().strip().lower()
            if choice != 'y':
                print("❌ 操作已取消")
                return
            print()
        
        # 3. 插入示例数据
        success_count = 0
        skip_count = 0
        
        for staff in network_staff_data:
            try:
                # 检查是否已存在
                result = conn.execute(text("""
                    SELECT COUNT(*) 
                    FROM config.employees 
                    WHERE name = :name AND campus_name = :campus_name
                """), {
                    'name': staff['name'],
                    'campus_name': staff['campus_name']
                })
                
                if result.scalar() > 0:
                    print(f"⏭️  跳过：{staff['name']} ({staff['campus_name']}) - 已存在")
                    skip_count += 1
                    continue
                
                # 插入数据
                conn.execute(text("""
                    INSERT INTO config.employees 
                    (name, department, position, contact, campus_name, is_active)
                    VALUES 
                    (:name, :department, :position, :contact, :campus_name, true)
                """), staff)
                
                print(f"✅ 添加：{staff['name']} - {staff['position']} ({staff['campus_name']})")
                success_count += 1
                
            except Exception as e:
                print(f"❌ 失败：{staff['name']} - {str(e)}")
        
        conn.commit()
        
        # 4. 验证结果
        print()
        print("="*70)
        print("📊 初始化完成统计")
        print("="*70)
        print(f"✅ 成功添加：{success_count} 条")
        print(f"⏭️  跳过重复：{skip_count} 条")
        print()
        
        # 5. 显示当前所有网络专员
        result = conn.execute(text("""
            SELECT campus_name, position, name, contact
            FROM config.employees 
            WHERE position IN ('网络客服', '客服主管')
            AND is_active = true
            ORDER BY campus_name, position, name
        """))
        
        print("📋 当前所有网络专员列表：")
        print("-"*70)
        
        current_campus = None
        for row in result:
            campus, position, name, contact = row
            if campus != current_campus:
                if current_campus is not None:
                    print()
                print(f"🏫 {campus}:")
                current_campus = campus
            print(f"   • {name} - {position} ({contact})")
        
        print()
        print("="*70)
        print("💡 提示")
        print("="*70)
        print("1. 数据已添加到 config.employees 表")
        print("2. 咨询量生成器会自动从该表读取网络客服和客服主管")
        print("3. 可以在前端「配置中心 → 员工管理」中查看和管理")
        print("4. 生成咨询量数据时，会自动分配对应校区的网络专员")
        print("="*70)
        print()

if __name__ == '__main__':
    init_network_staff_example()
    print("✅ 初始化完成！")

