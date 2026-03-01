"""测试清美教育各校区升学计划汇总表的保存和读取功能"""
import requests
import json

BASE_URL = "http://localhost:8000/api/v1/teaching-quality"

# 测试数据
test_data = {
    "班级ID": "Y22411",
    "升学月份": "2025年01月",
    "数据": {
        "serialNumber": 1,
        "promotionMonth": "2025年01月",
        "classId": "Y22411",
        "studentsOnFile": {
            "total": 30,
            "朝阳校区": 15,
            "海淀校区": 15
        },
        "targetStudents": {
            "total": 25,
            "朝阳校区": 12,
            "海淀校区": 13
        },
        "projectedPromotionRateByCount": 83.33,
        "unitPrice": 3000,
        "receivable": {
            "total": 90000,
            "朝阳校区": 45000,
            "海淀校区": 45000
        },
        "projectedPromotionAmount": {
            "total": 75000,
            "朝阳校区": 36000,
            "海淀校区": 39000
        },
        "projectedPromotionRateByAmount": 83.33,
        "actualPromotionCount": 20,
        "actualPromotionAmount": 60000,
        "actualPromotionRateByAmount": 66.67,
        "headTeacher": "张老师",
        "instructor": ""
    }
}

print("=" * 60)
print("测试保存汇总数据")
print("=" * 60)
print(f"POST {BASE_URL}/campus-promotion-plan-summary")
print(f"Body: {json.dumps(test_data, ensure_ascii=False, indent=2)}")

try:
    response = requests.post(
        f"{BASE_URL}/campus-promotion-plan-summary",
        json=test_data,
        timeout=10
    )
    response.raise_for_status()
    print(f"\n✓ 保存成功!")
    print(f"Status: {response.status_code}")
    print(f"Response: {response.json()}")
except Exception as e:
    print(f"\n✗ 保存失败!")
    print(f"Error: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Response: {e.response.text}")

print("\n" + "=" * 60)
print("测试读取汇总数据")
print("=" * 60)
print(f"GET {BASE_URL}/campus-promotion-plan-summary?classId=Y22411&promotionMonth=2025年01月")

try:
    response = requests.get(
        f"{BASE_URL}/campus-promotion-plan-summary",
        params={"classId": "Y22411", "promotionMonth": "2025年01月"},
        timeout=10
    )
    response.raise_for_status()
    print(f"\n✓ 读取成功!")
    print(f"Status: {response.status_code}")
    print(f"Response: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
except Exception as e:
    print(f"\n✗ 读取失败!")
    print(f"Error: {e}")
    if hasattr(e, 'response') and e.response is not None:
        print(f"Response: {e.response.text}")

print("\n" + "=" * 60)
print("测试完成")
print("=" * 60)
