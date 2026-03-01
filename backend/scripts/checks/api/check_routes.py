# 用途: 检查后端路由是否可访问。
import requests
import json

r = requests.get('http://127.0.0.1:8000/openapi.json')
if r.status_code == 200:
    spec = r.json()
    paths = spec.get('paths', {})
    
    # 查找所有delete相关的路径
    print("=== 所有DELETE路由 ===")
    for path, methods in paths.items():
        if 'delete' in methods:
            print(f"\nPath: {path}")
            delete_spec = methods['delete']
            print(f"  Summary: {delete_spec.get('summary', 'N/A')}")
            print(f"  Parameters:")
            for param in delete_spec.get('parameters', []):
                print(f"    - {param.get('name')} ({param.get('in')}): {param.get('schema', {})}")


