import sys
sys.path.insert(0, 'backend')
from sqlalchemy import create_engine, text

engine = create_engine('os.getenv('DATABASE_URL', 'postgresql+psycopg://postgres:change-me@localhost:5432/qmjy')')

# 检查表是否存在
with engine.begin() as conn:
    result = conn.execute(text("""
        SELECT schemaname, tablename 
        FROM pg_tables 
        WHERE tablename = '渠道代理数据'
    """))
    rows = result.fetchall()
    print('=' * 50)
    print('渠道代理数据表位置:')
    for r in rows:
        print(f'  ✓ Schema: {r[0]}, Table: {r[1]}')
    print('=' * 50)
    
# 测试校区名称提取
import base64
from urllib.parse import quote

test_campuses = [
    "河北盛邦校区",
    "盛邦校区",
    "盛邦",
    "清美教育河北盛邦校区"
]

print('\n校区名称提取测试:')
print('=' * 50)

valid_campuses = ["盛邦", "冀美", "石美", "晋美", "原美", "太美", "桂美", "黔美"]

for campus in test_campuses:
    # 模拟前端编码
    encoded = base64.b64encode(quote(campus).encode()).decode()
    
    # 模拟后端解码
    from urllib.parse import unquote
    decoded = base64.b64decode(encoded).decode("utf-8")
    decoded_campus = unquote(decoded)
    
    # 提取校区名
    campus_name = decoded_campus.replace("河北", "").replace("清美教育", "").replace("校区", "").strip()
    
    # 匹配
    matched = None
    for valid_campus in valid_campuses:
        if valid_campus in campus_name:
            matched = valid_campus
            break
    
    print(f'输入: {campus:20s} -> 提取: {matched or "未匹配"} {"✓" if matched else "✗"}')

print('=' * 50)
