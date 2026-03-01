#!/bin/bash

# 颜色定义
GREEN='\033[0;32m'
BLUE='\033[0;34m'
RED='\033[0;31m'
NC='\033[0m' # No Color

# 获取脚本所在目录
SCRIPT_DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" &> /dev/null && pwd )"
PROJECT_ROOT="$(dirname "$(dirname "$SCRIPT_DIR")")"

# 检查并激活虚拟环境
activate_venv() {
    if [ -d "$PROJECT_ROOT/venv" ]; then
        echo -e "${BLUE}正在激活虚拟环境 (venv)...${NC}"
        source "$PROJECT_ROOT/venv/bin/activate"
    elif [ -d "$PROJECT_ROOT/backend/.venv" ]; then
        echo -e "${BLUE}正在激活虚拟环境 (backend/venv)...${NC}"
        source "$PROJECT_ROOT/backend/.venv/bin/activate"
    else
        echo -e "${RED}警告: 未找到虚拟环境，将使用系统 Python。${NC}"
        echo "建议创建虚拟环境: python3 -m venv venv"
    fi
}

# 打印菜单
show_menu() {
    echo -e "${GREEN}=========================================${NC}"
    echo -e "${GREEN}   清美教育管理系统 - 启动器   ${NC}"
    echo -e "${GREEN}=========================================${NC}"
    echo ""
    echo "请选择启动环境:"
    echo "1) 开发环境 (加载 .env) - 无需认证，Debug 开启"
    echo "2) 测试环境 (加载 .env.test) - 启用认证，测试数据库"
    echo "3) 生产环境 (加载 .env.production) - 强认证，性能优化"
    echo "4) 退出"
    echo ""
}

# 主逻辑
main() {
    activate_venv

    while true; do
        show_menu
        read -p "请输入选项 [1-4]: " choice

        case $choice in
            1)
                echo -e "${BLUE}正在启动开发环境...${NC}"
                # 默认加载 .env
                python "$PROJECT_ROOT/backend/main.py"
                break
                ;;
            2)
                echo -e "${BLUE}正在启动测试环境...${NC}"
                # 加载 .env.test
                python "$PROJECT_ROOT/backend/main.py" --mode test
                break
                ;;
            3)
                echo -e "${BLUE}正在启动生产环境...${NC}"
                # 加载 .env.production
                python "$PROJECT_ROOT/backend/main.py" --mode production
                break
                ;;
            4)
                echo "退出。"
                exit 0
                ;;
            *)
                echo -e "${RED}无效的选项，请重新输入。${NC}"
                sleep 1
                ;;
        esac
    done
}

# 执行主函数
main
