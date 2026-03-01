import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), 'backend'))

print("=== 测试导入market路由 ===")
try:
    from app.api.v1.endpoints import market
    print(f"Market router: {market.router}")
    print(f"Market router routes: {len(market.router.routes)}")
    
    for route in market.router.routes:
        print(f"  - {route.path} [{','.join(route.methods)}]")
except Exception as e:
    print(f"导入错误: {e}")
    import traceback
    traceback.print_exc()


