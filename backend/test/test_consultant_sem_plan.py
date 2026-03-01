"""
测试咨询师月度SEM计划数据API

测试步骤：
1. 创建测试数据
2. 查询数据
3. 更新数据
4. 删除数据
"""

import requests
import json
from datetime import datetime

# API基础URL（根据实际环境修改）
BASE_URL = "http://localhost:8000/api/v1"
# BASE_URL = "http://localhost:8000/api/v1"

# 测试用token（需要先登录获取）
TOKEN = "your_token_here"

headers = {
    "Authorization": f"Bearer {TOKEN}",
    "Content-Type": "application/json",
    "X-Campus": "盛邦"  # base64编码的校区名
}

def test_get_data_types():
    """测试获取数据类型列表"""
    print("\n=== 测试1: 获取数据类型列表 ===")
    url = f"{BASE_URL}/consult/consultant-plan/data-types"
    response = requests.get(url, headers=headers)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code == 200

def test_create_plan():
    """测试创建计划数据"""
    print("\n=== 测试2: 创建单条计划数据 ===")
    url = f"{BASE_URL}/consult/consultant-plan"
    data = {
        "年份": 2026,
        "月份": 2,
        "校区": "盛邦",
        "咨询师": "测试咨询师1",
        "数据类型": "SEM",
        "计划收入": 100000,
        "计划招生": 10
    }
    response = requests.post(url, headers=headers, json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code in [200, 201]

def test_batch_create_plans():
    """测试批量创建计划数据"""
    print("\n=== 测试3: 批量创建计划数据 ===")
    url = f"{BASE_URL}/consult/consultant-plan/batch"
    
    # 模拟12个月，3个咨询师的数据
    plans = []
    consultants = ["张三", "李四", "王五"]
    
    for month in range(1, 13):
        for consultant in consultants:
            plans.append({
                "年份": 2026,
                "月份": month,
                "校区": "盛邦",
                "咨询师": consultant,
                "数据类型": "SEM",
                "计划收入": 50000 + month * 1000,
                "计划招生": 5 + month
            })
    
    data = {"数据列表": plans}
    response = requests.post(url, headers=headers, json=data)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code in [200, 201]

def test_get_plan_list():
    """测试查询计划数据列表"""
    print("\n=== 测试4: 查询计划数据列表 ===")
    url = f"{BASE_URL}/consult/consultant-plan/list"
    params = {
        "year": 2026,
        "campus": "盛邦",
        "data_type": "SEM"
    }
    response = requests.get(url, headers=headers, params=params)
    print(f"状态码: {response.status_code}")
    result = response.json()
    print(f"数据条数: {result.get('总数', 0)}")
    if result.get('数据列表'):
        print(f"第一条数据: {json.dumps(result['数据列表'][0], ensure_ascii=False, indent=2)}")
    return response.status_code == 200

def test_get_campus_summary():
    """测试获取校区汇总数据"""
    print("\n=== 测试5: 获取校区年度汇总 ===")
    url = f"{BASE_URL}/consult/consultant-plan/campus-summary"
    params = {
        "year": 2026,
        "campus": "盛邦",
        "data_type": "SEM"
    }
    response = requests.get(url, headers=headers, params=params)
    print(f"状态码: {response.status_code}")
    print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)}")
    return response.status_code == 200

def run_all_tests():
    """运行所有测试"""
    print("=" * 60)
    print("咨询师月度SEM计划数据API测试")
    print("=" * 60)
    
    tests = [
        ("获取数据类型", test_get_data_types),
        ("创建单条数据", test_create_plan),
        ("批量创建数据", test_batch_create_plans),
        ("查询数据列表", test_get_plan_list),
        ("获取校区汇总", test_get_campus_summary),
    ]
    
    results = []
    for name, test_func in tests:
        try:
            result = test_func()
            results.append((name, "✓" if result else "✗"))
        except Exception as e:
            print(f"错误: {str(e)}")
            results.append((name, "✗"))
    
    print("\n" + "=" * 60)
    print("测试结果汇总:")
    print("=" * 60)
    for name, status in results:
        print(f"{status} {name}")
    print("=" * 60)

if __name__ == "__main__":
    print("注意: 请先修改BASE_URL和TOKEN变量")
    print("TOKEN可以通过登录接口获取")
    print()
    
    # 取消下面的注释来运行测试
    # run_all_tests()
    
    print("使用说明:")
    print("1. 修改 BASE_URL 为实际的后端地址")
    print("2. 通过登录接口获取 TOKEN")
    print("3. 修改 headers 中的 X-Campus 为base64编码的校区名")
    print("4. 取消 run_all_tests() 的注释并运行")
