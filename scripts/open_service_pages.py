#!/usr/bin/env python3
"""
批量打开 QM 系统服务模块页面
"""

import webbrowser
import time
from typing import List

# 基础 URL（根据需要修改）
BASE_URL = "http://192.168.0.107:5173"

# 所有服务页面路由
SERVICE_ROUTES = [
    "service/enrollment",
    "service/profile",
    "service/profile-input",
    "service/employee-interview",
    "service/new-student",
    "service/stress-interview",
    "service/salary-estimation",
    "service/daily-work",
    "service/standardization-check",
    "service/meeting-record",
    "service/student-status",
    "service/employment-info",
    "service/employment-stats",
    "service/employment-summary",
    "service/employment-summary-table",
    "service/employment-star",
    "service/teacher-employment",
    "service/dormitory-management",
]


def open_urls(urls: List[str], delay: float = 1.0) -> None:
    """
    批量打开 URLs
    
    Args:
        urls: URL 列表
        delay: 每个 URL 之间的延迟时间（秒）
    """
    print(f"准备打开 {len(urls)} 个服务页面...")
    print(f"基础 URL: {BASE_URL}\n")
    
    for i, route in enumerate(urls, 1):
        full_url = f"{BASE_URL}/{route}"
        print(f"[{i}/{len(urls)}] 打开: {full_url}")
        webbrowser.open(full_url)
        
        if i < len(urls):
            time.sleep(delay)
    
    print(f"\n完成！已打开 {len(urls)} 个页面")


def open_urls_with_custom_base(base_url: str, routes: List[str] = None, delay: float = 1.0) -> None:
    """
    使用自定义基础 URL 批量打开页面
    
    Args:
        base_url: 基础 URL（如 http://localhost:5173）
        routes: 路由列表，默认使用全局 SERVICE_ROUTES
        delay: 每个 URL 之间的延迟时间（秒）
    """
    if routes is None:
        routes = SERVICE_ROUTES
    
    urls = [f"{base_url}/{route}" for route in routes]
    print(f"准备打开 {len(urls)} 个服务页面...")
    print(f"基础 URL: {base_url}\n")
    
    for i, url in enumerate(urls, 1):
        print(f"[{i}/{len(urls)}] 打开: {url}")
        webbrowser.open(url)
        
        if i < len(urls):
            time.sleep(delay)
    
    print(f"\n完成！已打开 {len(urls)} 个页面")


def open_specific_pages(page_names: List[str], base_url: str = BASE_URL, delay: float = 1.0) -> None:
    """
    打开指定的服务页面
    
    Args:
        page_names: 页面名称列表（如 ['profile', 'employee-interview']）
        base_url: 基础 URL
        delay: 延迟时间（秒）
    """
    routes = [f"service/{name}" for name in page_names]
    open_urls_with_custom_base(base_url, routes, delay)


if __name__ == "__main__":
    import sys
    
    # 默认行为：打开所有服务页面
    if len(sys.argv) == 1:
        open_urls(SERVICE_ROUTES, delay=0.5)
    
    # 支持命令行参数
    elif len(sys.argv) == 2:
        # 如果提供了基础 URL
        if sys.argv[1].startswith("http"):
            open_urls_with_custom_base(sys.argv[1], delay=0.5)
        else:
            print(f"用法: python open_service_pages.py [base_url]")
            print(f"例如: python open_service_pages.py http://localhost:5173")
            print(f"或: python open_service_pages.py  # 使用默认 URL ({BASE_URL})")
    
    else:
        print("参数过多")
