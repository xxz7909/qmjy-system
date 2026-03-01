import requests
import json

# 测试 campus-teacher-detail-summary API
campus = "测试校区"
url = f"http://localhost:8000/api/v1/teaching-quality/campus-teacher-detail-summary?campus={campus}"

print(f"测试 URL: {url}")
print("=" * 70)

try:
    response = requests.get(url, timeout=5)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
except Exception as e:
    print(f"错误: {e}")
    if hasattr(e, 'response') and e.response:
        print(f"响应文本: {e.response.text}")
