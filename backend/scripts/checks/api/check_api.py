# 用途: 检查前端接口连通性与响应。
import requests
import json

resp = requests.get("http://localhost:5173/api/v1/consult/consultation/records?page=1&page_size=20")
data = resp.json()

print("API返回的数据列表中的第一条记录的所有字段:")
if data.get('数据列表'):
    first = data['数据列表'][0]
    print(json.dumps(first, ensure_ascii=False, indent=2))
    
    print("\n\n检查报名相关字段:")
    for item in data['数据列表']:
        name = item.get('咨询者姓名')
        is_signup = item.get('是否报名')
        is_reserve = item.get('是否订座')
        is_handed = item.get('是否已交接')
        print(f"姓名: {name}, 是否报名: {is_signup}, 是否订座: {is_reserve}, 是否已交接: {is_handed}")
else:
    print("没有数据")
    print(data)
