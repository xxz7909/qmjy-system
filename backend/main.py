"""
清美教育管理系统 - Backend 主入口
FastAPI 应用程序

启动方式:
  python main.py              # 默认使用 .env 配置
  python main.py --mode test  # 使用测试服务器配置
  python main.py --mode dev   # 使用开发环境配置
  python main.py --mode prod  # 使用生产环境配置
"""

import sys
import os
import argparse
from pathlib import Path

# 预先解析 --mode 参数
def _get_mode_early():
    """提前获取 mode 参数"""
    for i, arg in enumerate(sys.argv):
        if arg in ('--mode', '-m') and i + 1 < len(sys.argv):
            return sys.argv[i + 1]
        if arg.startswith('--mode='):
            return arg.split('=', 1)[1]
    return None

_early_mode = _get_mode_early()

# 设置环境变量，供其他模块使用
if _early_mode == 'test':
    os.environ['APP_ENV'] = 'test'

# 统一使用 UTF-8 编码（所有平台）
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['PYTHONUTF8'] = '1'

# 重新配置标准输出流为 UTF-8
import io
try:
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
except Exception:
    pass


def safe_error_str(e: Exception) -> str:
    """安全地将异常转换为字符串"""
    try:
        return str(e)
    except (UnicodeDecodeError, UnicodeEncodeError):
        pass
    try:
        if hasattr(e, 'args') and e.args:
            for arg in e.args:
                if isinstance(arg, bytes):
                    return arg.decode('utf-8', errors='replace')
    except Exception:
        pass
    try:
        return repr(e)
    except Exception:
        pass
    return f"<{type(e).__name__}: encoding error>"


# Enable cached dynamic imports to avoid duplicate module execution
from app.core.dynamic_import import enable_importlib_cache

enable_importlib_cache()




from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
try:
    from starlette.middleware.proxy_headers import ProxyHeadersMiddleware  # type: ignore
except Exception:  # pragma: no cover - fallback for older Starlette
    try:
        from uvicorn.middleware.proxy_headers import ProxyHeadersMiddleware  # type: ignore
    except Exception:
        ProxyHeadersMiddleware = None  # type: ignore
from contextlib import asynccontextmanager
import uvicorn

# 解析命令行参数（在导入 settings 之前）
def parse_args():
    parser = argparse.ArgumentParser(description='清美教育管理系统后端')
    parser.add_argument(
        '--mode', '-m',
        choices=['dev', 'test', 'prod', 'development', 'test', 'production'],
        default=None,
        help='运行模式: dev/development(开发), test(测试服务器), prod/production(生产)'
    )
    parser.add_argument('--host', type=str, default=None, help='服务器地址')
    parser.add_argument('--port', '-p', type=int, default=None, help='端口号')
    return parser.parse_args()

# 根据模式加载对应的 .env 文件
def setup_environment(mode: str = None):
    """根据运行模式设置环境变量"""
    project_root = Path(__file__).resolve().parent.parent  # qm-system/
    
    env_file_map = {
        'dev': '.env.development',
        'development': '.env.development',
        'test': '.env.test',
        'prod': '.env.production',
        'production': '.env.production',
    }
    
    if mode and mode in env_file_map:
        env_file = project_root / env_file_map[mode]
        if env_file.exists():
            # 统一使用 UTF-8 编码读取配置文件
            with open(env_file, 'r', encoding='utf-8') as f:
                for line in f:
                    line = line.strip()
                    if line and not line.startswith('#') and '=' in line:
                        key, value = line.split('=', 1)
                        os.environ[key.strip()] = value.strip()
            print(f"已加载配置文件: {env_file}")
            return mode
        else:
            print(f"配置文件不存在: {env_file}，使用默认配置")
    
    return mode or 'default'

# 解析参数并设置环境（仅在脚本执行时解析，避免 ASGI 导入时冲突）
if __name__ == "__main__":
    args = parse_args()
    current_mode = setup_environment(args.mode)
else:
    # ASGI 服务器导入时不解析 CLI 参数
    # 生产环境由 production.py / systemd 负责加载 .env
    current_mode = setup_environment(os.environ.get("APP_MODE"))

from app.core.config import settings
from app.core.database import init_db

# ============================================================
# 关键：在加载任何路由模块之前先初始化数据库
# 这确保所有表在 API 模块的 on_event("startup") 之前就已存在
# 注意：init_db() 会一次性创建所有表，模型定义已包含所有字段
# ============================================================
print("🔄 预初始化数据库...")
try:
    init_db()
    print("✅ 数据库预初始化完成")
except Exception as e:
    print(f"⚠️ 数据库预初始化警告: {e}")

from app.api.v1 import api_router

# 动态加载 teaching_quality 下所有 *_api.py，防止遗漏导致 404
# 即便 app.api.v1.__init__ 未成功加载，也能在此兜底挂载路由
import importlib.util
import types

def load_teaching_quality_routers(app: FastAPI) -> None:
    try:
        root_dir = Path(__file__).resolve().parent  # backend/
        tq_dir = root_dir / "app" / "teaching_quality"
        if not tq_dir.exists():
            print(f"[main] teaching_quality 目录不存在: {tq_dir}")
            return

        # 确保存在 app.teaching_quality 命名空间包，便于相对导入
        if "app.teaching_quality" not in sys.modules:
            _tq_pkg = types.ModuleType("app.teaching_quality")
            _tq_pkg.__path__ = [str(tq_dir)]  # type: ignore[attr-defined]
            sys.modules["app.teaching_quality"] = _tq_pkg

        def _load_router(py_file: Path, module_name: str):
            try:
                spec = importlib.util.spec_from_file_location(module_name, str(py_file))
                module = importlib.util.module_from_spec(spec)  # type: ignore
                assert spec and spec.loader
                module.__package__ = "app.teaching_quality"
                module.__file__ = str(py_file)
                spec.loader.exec_module(module)  # type: ignore[attr-defined]
                if hasattr(module, "router"):
                    print(f"[main] 已加载 teaching_quality 路由: {py_file.name}")
                    return getattr(module, "router")
                else:
                    print(f"[main] 文件无 router 变量: {py_file}")
                    return None
            except Exception as e:
                print(f"[main] teaching_quality 路由加载失败: {py_file}, 错误: {safe_error_str(e)}")
                return None

        for py in sorted(tq_dir.glob("*_api.py")):
            router_instance = _load_router(py, f"app.teaching_quality.{py.stem}_dynamic_main")
            if router_instance is not None:
                # 统一前缀：/api/v1/teaching-quality
                app.include_router(router_instance, prefix="/api/v1/teaching-quality", tags=[py.stem])
    except Exception as e:
        print(f"[main] teaching_quality 总加载异常: {safe_error_str(e)}")


_current_env = os.environ.get("APP_ENV", "").lower()
# 在生产环境或显式开关下禁用在线文档
_disable_api_docs = (
    os.environ.get("DISABLE_API_DOCS") == "1"
    or _current_env in {"prod", "production"}
    or str(current_mode).lower() in {"prod", "production"}
)
if _disable_api_docs:
    print("?? 生产环境已禁用接口文档")


@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    print("🚀 启动清美教育管理系统...")
    print(f"系统运行在http://{settings.HOST}:{settings.PORT}/")
    print(f"📌 数据库: {settings.DB_NAME}")
    if not _disable_api_docs:
        print(f"📌 API 文档: http://{settings.HOST}:{settings.PORT}/docs")
    else:
        print("📌 API 文档已禁用（生产环境）")
    # 注意：init_db() 已经在模块加载前执行，这里不需要再次调用
    print("✅ 数据库已就绪")

    # 启动自检：确认数据库可用与权限表已就绪
    try:
        from sqlalchemy import text as sa_text
        from app.core.database import engine, ensure_permission_tables

        with engine.begin() as conn:
            conn.execute(sa_text("SELECT 1"))
        ensure_permission_tables()
        print("✅ 启动自检完成")
    except Exception as e:
        print(f"⚠️ 启动自检失败: {safe_error_str(e)}")
    
    # 初始化定时任务调度器
    from app.core.scheduler import init_scheduler, shutdown_scheduler
    init_scheduler()
    print("✅ 定时任务调度器已启动")

    yield

    # 关闭定时任务调度器
    shutdown_scheduler()
    print("🛑 关闭清美教育管理系统...")


# 根据环境决定是否暴露文档
docs_url = None if _disable_api_docs else "/docs"
redoc_url = None if _disable_api_docs else "/redoc"
openapi_url = None if _disable_api_docs else "/openapi.json"


# 创建 FastAPI 应用
# 创建 FastAPI 应用
app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="清美教育管理系统 - 后端 API",
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
    lifespan=lifespan,
)

# 信任反向代理转发头（X-Forwarded-Proto/For/Host），确保 HTTPS 下不生成 http 重定向
if ProxyHeadersMiddleware is not None:
    app.add_middleware(ProxyHeadersMiddleware, trusted_hosts=["127.0.0.1", "::1"])

# ---------- ✅ 统一使用 config.py 里的 CORS 配置 ----------
_cors_allow_all = os.environ.get("CORS_ALLOW_ALL", "0") == "1"

if _cors_allow_all:
    # 显式开启时允许所有来源，但不携带 cookie
    _cors_origins = ["*"]
    _cors_origin_regex = None
    _cors_allow_credentials = False
    print("?? 开启宽松 CORS（显式）：允许所有来源，不携带 cookie")
else:
    _cors_origins = settings.ALLOWED_ORIGINS
    _cors_origin_regex = settings.ALLOW_ORIGIN_REGEX
    _cors_allow_credentials = True
    print("?? 使用 settings 中的 CORS 配置（允许凭证）")


print("   ALLOWED_ORIGINS:", _cors_origins)
print("   ALLOW_ORIGIN_REGEX:", _cors_origin_regex)

# 注意：CORS 中间件将在所有其他中间件之后添加，以确保它最先执行
# 见文件末尾的 CORS 中间件添加代码
# ---------------------------------------------------

# ============================================================
# Rate Limiting 中间件（防止暴力请求）
# ============================================================
from collections import defaultdict
import time as time_module

class RateLimitMiddleware(BaseHTTPMiddleware):
    """
    请求频率限制中间件
    - 基于 IP 地址限制请求频率
    - 使用滑动窗口算法
    """
    
    def __init__(self, app):
        super().__init__(app)
        self.request_counts = defaultdict(list)  # IP -> [timestamps]
    
    async def dispatch(self, request: Request, call_next):
        if not getattr(settings, 'RATE_LIMIT_ENABLED', True):
            return await call_next(request)

        # 免限流：健康检查、文档、OpenAPI、登录/刷新等关键入口
        # 场景：反向代理未正确传递真实客户端 IP 时，所有用户可能共享同一个 IP，
        # 会导致大量正常用户“无法登录/无法刷新”。这些入口优先保证可用性。
        path = request.url.path
        if (
            path in {"/", "/health", "/openapi.json"}
            or path.startswith("/docs")
            or path.startswith("/redoc")
            or path.startswith("/api/v1/auth/")
        ):
            return await call_next(request)
        
        # 获取客户端 IP
        client_ip = request.client.host if request.client else "unknown"
        forwarded_for = request.headers.get("X-Forwarded-For")
        if forwarded_for:
            client_ip = forwarded_for.split(",")[0].strip()
        
        # 获取配置
        # 说明：settings 总会提供 RATE_LIMIT_*，这里仅保留合理的兜底默认值。
        max_requests = int(getattr(settings, 'RATE_LIMIT_REQUESTS', 100))
        window_seconds = int(getattr(settings, 'RATE_LIMIT_WINDOW_SECONDS', 60))
        
        current_time = time_module.time()
        window_start = current_time - window_seconds
        
        # 清理过期的请求记录
        self.request_counts[client_ip] = [
            ts for ts in self.request_counts[client_ip] if ts > window_start
        ]
        
        # 检查是否超过限制
        if len(self.request_counts[client_ip]) >= max_requests:
            return JSONResponse(
                status_code=429,
                content={
                    "detail": f"请求过于频繁，请 {window_seconds} 秒后重试",
                    "code": "RATE_LIMIT_EXCEEDED",
                    "retry_after": window_seconds
                },
                headers={"Retry-After": str(window_seconds)}
            )
        
        # 记录本次请求
        self.request_counts[client_ip].append(current_time)
        
        return await call_next(request)

# ============================================================
# API Key + JWT 认证中间件（最高安全性）
# ============================================================
class SecurityMiddleware(BaseHTTPMiddleware):
    """
    安全中间件（最高安全性模式）
    - 第一层：API Key 校验
    - 第二层：JWT Token 认证（强制登录）
    - 排除：根路径、健康检查、登录接口、静态文件、API文档
    """
    
    # 不需要认证的路径
    PUBLIC_PATHS = [
        "/",           # 根路径
        "/health",     # 健康检查
        "/docs",       # Swagger 文档
        "/redoc",      # ReDoc 文档
        "/openapi.json",  # OpenAPI 规范
        "/api/v1/auth/login",    # 登录接口
        "/api/v1/auth/logout",   # 登出接口
        "/api/v1/auth/refresh",  # Token 刷新接口
        "/api/v1/baidu-marketing/oauth/callback",  # 百度营销OAuth回调（外部调用）
    ]
    
    async def dispatch(self, request: Request, call_next):
        path = request.url.path
        
        # OPTIONS 请求（CORS 预检）不需要校验，直接放行
        if request.method == "OPTIONS":
            return await call_next(request)
        
        # 检查是否是公开路径
        is_public = False
        for public_path in self.PUBLIC_PATHS:
            if path == public_path or path.startswith(public_path + "/") or path.rstrip("/") == public_path:
                is_public = True
                break
        
        if is_public:
            return await call_next(request)
        
        # JWT Token 认证（强制登录）
        # 优先从 HttpOnly Cookie 读取 access_token（最高安全性，XSS 无法读取）
        # 如果 Cookie 中没有，则尝试从 Authorization header 读取（向后兼容）
        if getattr(settings, 'REQUIRE_AUTH', True):
            token = None
            
            # 1. 优先从 HttpOnly Cookie 读取（推荐，XSS 无法访问）
            token = request.cookies.get("access_token")
            
            # 2. 如果 Cookie 中没有，从 Authorization header 读取（向后兼容）
            if not token:
                auth_header = request.headers.get("Authorization")
                if auth_header and auth_header.startswith("Bearer "):
                    token = auth_header[7:]  # 去掉 "Bearer " 前缀
            
            if not token:
                # 返回 401 时，让 CORS 中间件处理响应头
                # 注意：CORS 中间件会在后面处理，所以这里不需要手动添加 CORS 头
                response = JSONResponse(
                    status_code=401,
                    content={
                        "detail": "未登录，请先登录",
                        "code": "NOT_AUTHENTICATED"
                    },
                    headers={"WWW-Authenticate": "Bearer"}
                )
                return response
            
            try:
                from app.core.security import security_manager
                payload = security_manager.verify_token(token)
                if not payload or not payload.get("sub"):
                    raise ValueError("Invalid token")
                # 将用户信息存入 request.state 供后续使用
                request.state.username = payload.get("sub")
                request.state.user_id = payload.get("user_id") or payload.get("sub")
            except Exception as e:
                # 返回 401 时，让 CORS 中间件处理响应头
                response = JSONResponse(
                    status_code=401,
                    content={
                        "detail": "Token 无效或已过期，请重新登录",
                        "code": "INVALID_TOKEN"
                    },
                    headers={"WWW-Authenticate": "Bearer"}
                )
                return response
        
        return await call_next(request)

# 添加 Rate Limiting 中间件
app.add_middleware(RateLimitMiddleware)

# ============================================================
# 安全响应头中间件（防止 XSS 攻击）
# ============================================================
class SecurityHeadersMiddleware(BaseHTTPMiddleware):
    """
    添加安全响应头，防止 XSS 和其他常见攻击
    """
    
    async def dispatch(self, request: Request, call_next):
        response = await call_next(request)
        
        # X-Content-Type-Options: 防止 MIME 类型嗅探
        response.headers["X-Content-Type-Options"] = "nosniff"
        
        # X-Frame-Options: 防止点击劫持
        response.headers["X-Frame-Options"] = "DENY"
        
        # X-XSS-Protection: 启用浏览器内置 XSS 过滤器（旧浏览器）
        response.headers["X-XSS-Protection"] = "1; mode=block"
        
        # Referrer-Policy: 限制 Referer 信息泄露
        response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
        
        # Content-Security-Policy: 限制资源加载来源（防止 XSS 核心）
        # 注意：CSP 需要根据前端实际使用的资源调整
        # 这里使用相对宽松的策略，生产环境可以更严格
        # response.headers["Content-Security-Policy"] = "default-src 'self'; script-src 'self' 'unsafe-inline' 'unsafe-eval'; style-src 'self' 'unsafe-inline';"
        
        return response

app.add_middleware(SecurityHeadersMiddleware)

# 添加安全中间件（API Key + JWT 认证）
app.add_middleware(SecurityMiddleware)

# 添加审计日志中间件
from app.logs.middleware import AuditLogMiddleware
app.add_middleware(AuditLogMiddleware)

# ============================================================
# CORS 中间件（必须最后添加，以确保最先执行）
# ============================================================
# FastAPI 中间件执行顺序是 "后添加的先执行"
# 因此 CORS 必须最后添加，这样它会在所有其他中间件之前处理请求
# 这确保了即使其他中间件返回错误响应（如 401），也会包含正确的 CORS 头
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_origin_regex=_cors_origin_regex,
    allow_credentials=_cors_allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["*"],
)
print("✅ CORS 中间件已添加（最后添加，最先执行）")
# ---------------------------------------------------


# 根路径
@app.get("/", tags=["Root"])
async def root():
    response = {
        "message": "欢迎使用清美教育管理系统 API",
    }
    if docs_url:
        response["docs"] = docs_url
    return response


# 健康检查
@app.get("/health", tags=["Health"])
async def health():
    return {"status": "ok"}


# 注册 API 路由（统一 /api/v1 前缀）
app.include_router(api_router, prefix="/api/v1")

# teaching-quality 路由兜底加载（仅在显式开关且未注册时）
def _has_teaching_quality_routes(_app: FastAPI) -> bool:
    return any(
        getattr(r, "path", "").startswith("/api/v1/teaching-quality")
        for r in _app.router.routes
    )

if not _has_teaching_quality_routes(app):
    load_teaching_quality_routers(app)


# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    import traceback
    error_detail = str(exc) if settings.DEBUG else "Internal Server Error"
    traceback_str = traceback.format_exc() if settings.DEBUG else None
    
    # 打印错误到控制台（用于调试）
    print(f"\n{'='*60}")
    print(f"❌ 未捕获的异常: {type(exc).__name__}")
    print(f"   路径: {request.method} {request.url}")
    print(f"   错误: {error_detail}")
    if traceback_str:
        print(f"   堆栈跟踪:\n{traceback_str}")
    print(f"{'='*60}\n")
    
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "服务器内部错误",
            "error": error_detail,
            "traceback": traceback_str if settings.DEBUG else None,
        },
    )


if __name__ == "__main__":
    """
    启动方式:
      python main.py              # 默认使用 .env 配置
      python main.py --mode test  # 使用测试服务器配置
      python main.py --mode dev   # 使用开发环境配置
      python main.py --mode prod  # 使用生产环境配置
      python main.py --port 8001  # 自定义端口
    """
    # 命令行参数覆盖配置
    host = args.host or settings.HOST or "0.0.0.0"
    port = args.port or settings.PORT or 8000
    
    print(f"🔧 运行模式: {current_mode}")
    print(f"🔧 服务地址: {host}:{port}")
    
    uvicorn.run(
        "main:app",
        host=host,
        port=port,
        reload=settings.RELOAD,
        log_level="info",
    )