"""
清美教育管理系统 - 调试模式启动器
用于通过 uvicorn 命令行工具启动，支持真正的调试功能

启动方式:
  # 开发模式（单进程，可调试）
  # uvicorn debug:app --reload --log-level debug
  
  # 或者指定端口
  uvicorn debug:app --reload --log-level debug --port 8000
  
  # 生产模式（多进程）
  uvicorn debug:app --host 0.0.0.0 --port 8000

特点:
  - ✅ 不劫持 uvicorn 的 CLI 参数
  - ✅ 单进程模式（dev 时），可 print、可 pdb、可断点
  - ✅ 日志配置简单清晰
  - ✅ 不重定向 stdout/stderr
  - ✅ 让 uvicorn 直接管理日志
"""

import os
import sys
from pathlib import Path
import io

# ============================================================
# 环境变量设置（通过环境变量而不是命令行参数）
# ============================================================
# 设置运行模式（默认 dev）
_mode = os.environ.get("APP_MODE", "dev")
if _mode:
    os.environ["APP_ENV"] = _mode

# 统一使用 UTF-8 编码（所有平台）
os.environ["PYTHONIOENCODING"] = "utf-8"
os.environ["PYTHONUTF8"] = "1"

# 修复 Windows 控制台编码问题（处理 emoji 和中文）
# 注意：不要在模块导入时重定向 stdout/stderr，这会导致 uvicorn 启动时出现问题
# 只在确实需要时才设置控制台代码页
try:
    if sys.platform == "win32":
        # 设置控制台代码页为 UTF-8（Windows）
        try:
            import ctypes
            kernel32 = ctypes.windll.kernel32
            kernel32.SetConsoleOutputCP(65001)  # UTF-8
            kernel32.SetConsoleCP(65001)  # UTF-8
        except Exception:
            pass
except Exception:
    pass

# 安全打印函数（避免编码错误）- 必须在所有 print 之前定义
def safe_print(*args, **kwargs):
    """安全打印，避免编码错误（移除 emoji，使用纯文本标记）"""
    # 确保 flush=True
    kwargs.setdefault('flush', True)
    
    # 移除所有 emoji 字符，替换为纯文本标记
    def remove_emoji(text):
        """移除 emoji 字符"""
        if not isinstance(text, str):
            return str(text)
        # 替换常见 emoji 为文本标记
        replacements = {
            '✅': '[OK]',
            '⚠️': '[WARN]',
            '❌': '[ERROR]',
            '🔄': '[DB]',
            '🚀': '[START]',
            '📌': '[INFO]',
            '🛑': '[STOP]',
            '🔥': '[DEBUG]',
            '📥': '[REQUEST]',
            '📤': '[RESPONSE]',
            '📋': '[LIST]',
            '📊': '[STAT]',
        }
        for emoji, replacement in replacements.items():
            text = text.replace(emoji, replacement)
        return text
    
    # 始终先移除 emoji，避免任何编码问题
    safe_args = []
    for arg in args:
        if isinstance(arg, str):
            # 先移除 emoji
            text = remove_emoji(arg)
            safe_args.append(text)
        else:
            safe_args.append(str(arg))
    
    # 尝试打印（已经移除了 emoji，应该不会再有编码问题）
    try:
        print(*safe_args, **kwargs)
    except (UnicodeEncodeError, UnicodeDecodeError) as e:
        # 如果还是失败（可能是中文或其他 Unicode 字符），使用最安全的方式
        try:
            # 转换为纯 ASCII
            ascii_args = []
            for arg in safe_args:
                if isinstance(arg, str):
                    ascii_arg = arg.encode('ascii', errors='replace').decode('ascii')
                    ascii_args.append(ascii_arg if ascii_arg else repr(arg))
                else:
                    ascii_args.append(repr(arg))
            print(*ascii_args, **kwargs)
        except Exception:
            # 最后的手段：直接写入 stderr 的 buffer（使用 UTF-8）
            try:
                msg = ' '.join(str(a) for a in safe_args) + '\n'
                sys.stderr.buffer.write(msg.encode('utf-8', errors='replace'))
                sys.stderr.buffer.flush()
            except Exception:
                pass

# 不再在这里重定向 stdout/stderr，避免与 uvicorn 冲突
# uvicorn 会自己管理这些流，我们只需要使用 safe_print 函数处理编码问题即可

# ============================================================
# 根据模式加载对应的 .env 文件
# ============================================================
def setup_environment(mode: str = None):
    """根据运行模式设置环境变量"""
    if not mode:
        mode = os.environ.get("APP_MODE", "dev")
    
    project_root = Path(__file__).resolve().parent.parent  # qm-system/
    
    env_file_map = {
        "dev": ".env.development",
        "development": ".env.development",
        "test": ".env.test",
        "prod": ".env.production",
        "production": ".env.production",
    }
    
    env_file_name = env_file_map.get(mode, ".env")
    env_file_path = project_root / env_file_name
    
    if env_file_path.exists():
        from dotenv import load_dotenv
        load_dotenv(env_file_path, override=True)
        safe_print(f"[OK] 已加载环境配置文件: {env_file_name}")
    else:
        # 如果指定的 .env 文件不存在，尝试加载默认的 .env
        default_env = project_root / ".env"
        if default_env.exists():
            from dotenv import load_dotenv
            load_dotenv(default_env, override=False)
            safe_print(f"[WARN] {env_file_name} 不存在，使用默认 .env")
        else:
            safe_print(f"[WARN] 未找到环境配置文件: {env_file_name} 或 .env")
    
    return mode

# 设置环境（此时 safe_print 已定义，可以安全使用）
current_mode = setup_environment(_mode)

# ============================================================
# 导入配置和应用
# ============================================================
from app.core.config import settings
from app.core.database import init_db

# ============================================================
# 数据库初始化（在导入路由之前）
# ============================================================
safe_print("[DB] 预初始化数据库...")
try:
    init_db()
    safe_print("[DB] 数据库预初始化完成")
except Exception as e:
    safe_print(f"[DB] 数据库预初始化警告: {e}")

safe_print("[DB] 跳过数据库迁移（已停用 Alembic）")

# ============================================================
# 导入 FastAPI 应用实例
# ============================================================
# 注意：这里直接导入 main.py 中的 app 实例
# 但需要确保 main.py 不会在模块级别执行 argparse
# 所以我们先导入必要的模块，然后导入 app

# 动态加载 teaching-quality 路由（从 main.py 复制逻辑）
import importlib.util
from pathlib import Path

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

def load_teaching_quality_routers(app):
    """动态加载 teaching-quality 下的所有 *_api.py 路由（与 main.py 保持一致）"""
    success_count = 0
    fail_count = 0
    failed_files = []
    
    try:
        root_dir = Path(__file__).resolve().parent  # backend/
        tq_dir = root_dir / "app" / "teaching-quality"
        if not tq_dir.exists():
            safe_print(f"[debug] [ERROR] teaching-quality 目录不存在: {tq_dir}")
            return

        def _load_router(py_file: Path, module_name: str):
            nonlocal success_count, fail_count, failed_files
            try:
                spec = importlib.util.spec_from_file_location(module_name, str(py_file))
                if spec is None or spec.loader is None:
                    error_msg = f"无法创建模块规范: {py_file}"
                    safe_print(f"[debug] [WARN] {error_msg}")
                    failed_files.append((py_file.name, error_msg))
                    fail_count += 1
                    return None
                    
                module = importlib.util.module_from_spec(spec)  # type: ignore
                spec.loader.exec_module(module)  # type: ignore[attr-defined]
                
                if hasattr(module, "router"):
                    router = getattr(module, "router")
                    # 统一前缀：/api/v1/teaching-quality
                    app.include_router(router, prefix="/api/v1/teaching-quality", tags=[py.stem])
                    safe_print(f"[debug] [OK] [{success_count + 1}] 已加载并注册: {py_file.name}")
                    success_count += 1
                    return router
                else:
                    error_msg = f"文件无 router 变量"
                    safe_print(f"[debug] [WARN] [{fail_count + 1}] {py_file.name}: {error_msg}")
                    failed_files.append((py_file.name, error_msg))
                    fail_count += 1
                    return None
            except Exception as e:
                error_msg = safe_error_str(e)
                safe_print(f"[debug] [WARN] [{fail_count + 1}] 路由加载失败: {py_file.name}")
                safe_print(f"       错误: {error_msg}")
                failed_files.append((py_file.name, error_msg))
                fail_count += 1
                # 只在调试模式下打印完整堆栈
                if os.environ.get("DEBUG_ROUTER_LOADING") == "1":
                    import traceback
                    traceback.print_exc()
                return None

        api_files = sorted(tq_dir.glob("*_api.py"))
        total_files = len(api_files)
        safe_print(f"[debug] [LIST] 找到 {total_files} 个 *_api.py 文件，开始加载...\n")
        
        for py in api_files:
            _load_router(py, f"app.teaching_quality.{py.stem}_dynamic_debug")
        
        # 输出统计信息
        safe_print(f"\n[debug] {'='*60}")
        safe_print(f"[debug] [STAT] 路由加载统计:")
        safe_print(f"[debug]   总计: {total_files} 个文件")
        safe_print(f"[debug]   [OK] 成功: {success_count} 个")
        safe_print(f"[debug]   [ERROR] 失败: {fail_count} 个")
        
        if failed_files:
            safe_print(f"[debug]   失败的文件列表:")
            for filename, error in failed_files:
                safe_print(f"[debug]     - {filename}: {error}")
        safe_print(f"[debug] {'='*60}\n")
        
    except Exception as e:
        safe_print(f"[debug] [ERROR] teaching-quality 总加载异常: {safe_error_str(e)}")
        import traceback
        traceback.print_exc()

# 导入 main 模块（但不执行 if __name__ == "__main__" 部分）
# 我们需要手动构建 app，因为 main.py 在模块级别执行了 argparse

# ============================================================
# 手动构建 FastAPI 应用（复制 main.py 的逻辑，但不执行 argparse）
# ============================================================
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from contextlib import asynccontextmanager
from collections import defaultdict
import time as time_module

# 导入 API 路由
from app.api.v1 import api_router

# 判断是否禁用 API 文档
_current_env = os.environ.get("APP_ENV", "").lower()
_disable_api_docs = (
    os.environ.get("DISABLE_API_DOCS") == "1"
    or _current_env in {"prod", "production"}
    or str(current_mode).lower() in {"prod", "production"}
)

@asynccontextmanager
async def lifespan(app: FastAPI):
    """应用生命周期管理"""
    safe_print("[START] 启动清美教育管理系统（调试模式）...")
    safe_print(f"系统运行在 http://{settings.HOST}:{settings.PORT}/")
    safe_print(f"[INFO] 数据库: {settings.DB_NAME}")
    if not _disable_api_docs:
        safe_print(f"[INFO] API 文档: http://{settings.HOST}:{settings.PORT}/docs")
    else:
        safe_print("[INFO] API 文档已禁用（生产环境）")
    safe_print("[OK] 数据库已就绪")
    safe_print("[DEBUG] 调试模式：单进程，支持 print、pdb、断点调试")

    yield

    safe_print("[STOP] 关闭清美教育管理系统...")

# 创建 FastAPI 应用
docs_url = None if _disable_api_docs else "/docs"
redoc_url = None if _disable_api_docs else "/redoc"
openapi_url = None if _disable_api_docs else "/openapi.json"

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
    description="清美教育管理系统 - 后端 API（调试模式）",
    docs_url=docs_url,
    redoc_url=redoc_url,
    openapi_url=openapi_url,
    lifespan=lifespan
)

# CORS 配置
_cors_allow_all = os.environ.get("CORS_ALLOW_ALL", "0") == "1"

if _cors_allow_all:
    _cors_origins = ["*"]
    _cors_origin_regex = None
    _cors_allow_credentials = False
    print("🌐 开启宽松 CORS（显式）：允许所有来源，不携带 cookie")
else:
    _cors_origins = settings.ALLOWED_ORIGINS
    _cors_origin_regex = settings.ALLOW_ORIGIN_REGEX
    _cors_allow_credentials = True
    print("🌐 使用 settings 中的 CORS 配置（允许凭证）")

print("   ALLOWED_ORIGINS:", _cors_origins)
print("   ALLOW_ORIGIN_REGEX:", _cors_origin_regex)

# Rate Limiting 中间件
class RateLimitMiddleware(BaseHTTPMiddleware):
    def __init__(self, app, calls: int = 100, period: int = 60):
        super().__init__(app)
        self.calls = calls
        self.period = period
        self.clients = defaultdict(list)

    async def dispatch(self, request: Request, call_next):
        # 检查是否禁用限流
        if not getattr(settings, 'RATE_LIMIT_ENABLED', True):
            return await call_next(request)

        client_ip = request.client.host if request.client else "unknown"
        now = time_module.time()

        # 清理过期记录
        self.clients[client_ip] = [
            timestamp for timestamp in self.clients[client_ip]
            if now - timestamp < self.period
        ]

        # 检查是否超过限制
        if len(self.clients[client_ip]) >= self.calls:
            return JSONResponse(
                status_code=429,
                content={"detail": "请求过于频繁，请稍后再试"}
            )

        # 记录本次请求
        self.clients[client_ip].append(now)

        response = await call_next(request)
        return response

# 添加请求日志中间件（在所有中间件之前，确保能看到所有请求）
class RequestLoggingMiddleware(BaseHTTPMiddleware):
    async def dispatch(self, request: Request, call_next):
        import time
        start_time = time.time()
        
        # 记录请求
        safe_print(f"\n{'='*60}")
        safe_print(f"[REQUEST] {request.method} {request.url}")
        safe_print(f"   客户端: {request.client.host if request.client else 'unknown'}")
        safe_print(f"   路径: {request.url.path}")
        safe_print(f"   查询参数: {dict(request.query_params)}")
        safe_print(f"{'='*60}\n")
        
        try:
            response = await call_next(request)
            process_time = time.time() - start_time
            
            # 记录响应
            safe_print(f"\n{'='*60}")
            safe_print(f"[RESPONSE] {request.method} {request.url.path}")
            safe_print(f"   状态码: {response.status_code}")
            safe_print(f"   处理时间: {process_time:.3f}s")
            safe_print(f"{'='*60}\n")
            
            return response
        except Exception as e:
            process_time = time.time() - start_time
            safe_print(f"\n{'='*60}")
            safe_print(f"[ERROR] {request.method} {request.url.path}")
            safe_print(f"   错误: {type(e).__name__}: {str(e)}")
            safe_print(f"   处理时间: {process_time:.3f}s")
            safe_print(f"{'='*60}\n")
            raise

# 添加中间件（顺序很重要：RequestLoggingMiddleware 在最前面）
app.add_middleware(RequestLoggingMiddleware)
app.add_middleware(RateLimitMiddleware, calls=100, period=60)

# 注册 API 路由
app.include_router(api_router, prefix="/api/v1")

# 加载 teaching-quality 路由
safe_print("\n" + "="*60)
safe_print("开始加载 teaching-quality 路由...")
safe_print("="*60 + "\n")
load_teaching_quality_routers(app)

# 验证路由是否加载成功
safe_print("\n" + "="*60)
safe_print("验证已加载的路由...")
safe_print("="*60)
route_count = 0
for route in app.routes:
    if hasattr(route, 'path') and hasattr(route, 'methods'):
        methods = ', '.join(route.methods) if route.methods else 'N/A'
        safe_print(f"  {methods:15} {route.path}")
        route_count += 1
    elif hasattr(route, 'path'):
        safe_print(f"  {'N/A':15} {route.path}")
        route_count += 1
safe_print(f"总计: {route_count} 个路由")
safe_print("="*60 + "\n")

# 全局异常处理
@app.exception_handler(Exception)
async def global_exception_handler(request, exc):
    import traceback
    error_detail = str(exc) if settings.DEBUG else "Internal Server Error"
    traceback_str = traceback.format_exc() if settings.DEBUG else None
    
    # 打印错误到控制台（用于调试）
    safe_print(f"\n{'='*60}")
    safe_print(f"[ERROR] 未捕获的异常: {type(exc).__name__}")
    safe_print(f"   路径: {request.method} {request.url}")
    safe_print(f"   错误: {error_detail}")
    if traceback_str:
        safe_print(f"   堆栈跟踪:\n{traceback_str}")
    safe_print(f"{'='*60}\n")
    
    return JSONResponse(
        status_code=500,
        content={
            "success": False,
            "message": "服务器内部错误",
            "error": error_detail,
            "traceback": traceback_str if settings.DEBUG else None,
        },
    )

# 添加 CORS 中间件（最后添加，确保最先执行）
app.add_middleware(
    CORSMiddleware,
    allow_origins=_cors_origins,
    allow_origin_regex=_cors_origin_regex,
    allow_credentials=_cors_allow_credentials,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============================================================
# 日志配置（确保所有日志都能显示）
# ============================================================
import logging

# 配置根 logger
logging.basicConfig(
    level=logging.DEBUG,  # 设置为 DEBUG 级别，确保所有日志都能显示
    format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
    force=True,
    handlers=[
        logging.StreamHandler(sys.stdout),  # 输出到 stdout
        logging.StreamHandler(sys.stderr),  # 也输出到 stderr
    ],
)

# 设置各个 logger 的级别
logging.getLogger("uvicorn").setLevel(logging.INFO)
logging.getLogger("uvicorn.error").setLevel(logging.DEBUG)  # 确保 error logger 显示所有级别
logging.getLogger("uvicorn.access").setLevel(logging.INFO)
logging.getLogger("app").setLevel(logging.DEBUG)
logging.getLogger("app.teaching_quality").setLevel(logging.DEBUG)
logging.getLogger("sqlalchemy.engine").setLevel(logging.INFO)  # SQLAlchemy 日志保持 INFO

# 确保 uvicorn.error logger 有正确的 handler
uvicorn_error_logger = logging.getLogger("uvicorn.error")
if not uvicorn_error_logger.handlers:
    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(logging.Formatter("%(asctime)s - %(name)s - %(levelname)s - %(message)s"))
    uvicorn_error_logger.addHandler(handler)
uvicorn_error_logger.setLevel(logging.DEBUG)
uvicorn_error_logger.propagate = False  # 防止重复输出

# 添加一个测试端点，验证日志是否工作
@app.get("/debug/test-log")
def test_log():
    """测试日志输出"""
    import os
    import datetime
    pid = os.getpid()
    timestamp = datetime.datetime.now().strftime("%H:%M:%S.%f")[:-3]
    
    # 测试 print
    safe_print(f"[DEBUG] [PRINT] 测试 print 输出 - PID={pid}, 时间={timestamp}")
    
    # 测试 logging
    log = logging.getLogger("uvicorn.error")
    log.debug(f"[DEBUG] 测试 debug 日志 - PID={pid}")
    log.info(f"[INFO] 测试 info 日志 - PID={pid}")
    log.warning(f"[WARNING] 测试 warning 日志 - PID={pid}")
    log.error(f"[ERROR] 测试 error 日志 - PID={pid}")
    
    return {
        "status": "ok",
        "pid": pid,
        "timestamp": timestamp,
        "message": "请查看终端日志，应该能看到 [DEBUG] 标记的日志"
    }

safe_print("=" * 60)
safe_print("[OK] 调试模式启动器已就绪")
safe_print("=" * 60)
safe_print("启动命令:")
safe_print("  uvicorn debug:app --reload --log-level debug")
safe_print("=" * 60)
safe_print("测试日志端点:")
safe_print("  http://localhost:8000/debug/test-log")
safe_print("=" * 60)
