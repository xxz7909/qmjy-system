import requests
import json

# 测试新的 campus-teacher-summary-from-plan API
url = "http://localhost:8000/api/v1/teaching-quality/campus-teacher-summary-from-plan"

print(f"测试 URL: {url}")
print("=" * 70)
print("从校区升学计划汇总表中提取班主任数据")
print("=" * 70)

try:
    response = requests.get(url, timeout=5)
    print(f"状态码: {response.status_code}")
    data = response.json()
    print(f"响应: {json.dumps(data, ensure_ascii=False, indent=2)}")
    
    teachers = data.get('行列表', [])
    print(f"\n找到 {len(teachers)} 位班主任")
    for t in teachers:
        print(f"  - {t.get('teacherName')}: 带班{t.get('classCount')}个, 在档{t.get('fileCount')}人")
        
except Exception as e:
    print(f"错误: {e}")
    if hasattr(e, 'response') and e.response:
        print(f"响应文本: {e.response.text}")

print("\n" + "=" * 70)
print("测试完成")
print("=" * 70)
