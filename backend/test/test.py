"""
清美教育管理系统 - 多进程生产环境启动脚本
用于 Windows Server 2019 部署

使用方式:
  python test.py                    # 单进程，默认端口 8000
  python test.py --workers 4        # 4个工作进程
  python test.py --port 8000        # 指定端口
  python test.py --host 0.0.0.0     # 指定监听地址
  python test.py --workers 4 --port 8000 --host 0.0.0.0  # 组合参数

生产环境推荐:
  python test.py --workers 4 --host 0.0.0.0 --port 8000
"""

import os
import sys
import argparse
import multiprocessing
from pathlib import Path

# 统一使用 UTF-8 编码
os.environ['PYTHONIOENCODING'] = 'utf-8'
os.environ['PYTHONUTF8'] = '1'
os.environ['APP_ENV'] = 'test'  # 设置为测试服务器模式

# 重新配置标准输出流为 UTF-8
import io
try:
    if hasattr(sys.stdout, 'buffer'):
        sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
        sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8', errors='replace')
except Exception:
    pass


def parse_args():
    """解析命令行参数"""
    parser = argparse.ArgumentParser(
        description='清美教育管理系统 - 生产环境启动脚本',
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
示例:
  python test.py --workers 4 --host 0.0.0.0 --port 8000
  python test.py --workers 2
  python test.py --port 8080
        """
    )
    
    parser.add_argument(
        '--host',
        type=str,
        default='0.0.0.0',
        help='监听地址 (默认: 0.0.0.0)'
    )
    
    parser.add_argument(
        '--port',
        type=int,
        default=8000,
        help='监听端口 (默认: 8000)'
    )
    
    parser.add_argument(
        '--workers',
        type=int,
        default=None,
        help='工作进程数 (默认: CPU核心数)'
    )
    
    parser.add_argument(
        '--reload',
        action='store_true',
        help='启用热重载 (开发模式，不建议生产环境使用)'
    )
    
    parser.add_argument(
        '--log-level',
        type=str,
        default='info',
        choices=['critical', 'error', 'warning', 'info', 'debug', 'trace'],
        help='日志级别 (默认: info)'
    )
    
    return parser.parse_args()


def main():
    """主函数"""
    args = parse_args()
    
    # 如果未指定 workers，默认使用 CPU 核心数
    if args.workers is None:
        args.workers = 1  # Windows 默认单进程，避免多进程问题
    
    print("=" * 60)
    print("清美教育管理系统 - Backend 启动")
    print("=" * 60)
    print(f"监听地址: {args.host}:{args.port}")
    print(f"工作进程: {args.workers}")
    print(f"日志级别: {args.log_level}")
    print(f"热重载: {'启用' if args.reload else '禁用'}")
    print(f"部署地址: http://your-server-ip:{args.port}/")
    print("=" * 60)
    print()
    
    # 导入 uvicorn
    try:
        import uvicorn
    except ImportError:
        print("错误: 未安装 uvicorn")
        print("请运行: pip install uvicorn[standard]")
        sys.exit(1)
    
    # 导入应用
    try:
        from main import app
    except ImportError as e:
        print(f"错误: 无法导入应用 - {e}")
        sys.exit(1)
    
    # uvicorn 配置
    config = {
        "app": app,
        "host": args.host,
        "port": args.port,
        "log_level": args.log_level,
        "access_log": True,
        "use_colors": True,
    }
    
    # Windows 下多进程支持
    if args.workers > 1:
        # Windows 需要特殊处理
        if sys.platform == 'win32':
            print(f"警告: Windows 平台多进程支持有限")
            print(f"建议使用反向代理(如 Nginx)进行负载均衡")
            print()
            
            # 方式1: 使用 gunicorn (需要安装且在 Windows 上不可用)
            # 方式2: 手动启动多个单进程实例
            # 方式3: 使用 uvicorn 的 workers (可能不稳定)
            
            try:
                config["workers"] = args.workers
                uvicorn.run(**config)
            except Exception as e:
                print(f"多进程启动失败: {e}")
                print("回退到单进程模式...")
                config.pop("workers", None)
                uvicorn.run(**config)
        else:
            # Linux/Unix 平台
            config["workers"] = args.workers
            uvicorn.run(**config)
    else:
        # 单进程模式
        if args.reload:
            config["reload"] = True
            config["reload_dirs"] = [str(Path(__file__).parent)]
        
        uvicorn.run(**config)


if __name__ == "__main__":
    # Windows 多进程需要 freeze_support
    if sys.platform == 'win32':
        multiprocessing.freeze_support()
    
    main()
