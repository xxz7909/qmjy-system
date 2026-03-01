#!/bin/bash
# 
# CampusSelector 组件迁移脚本
# 用途：批量查找和列出需要迁移的 CampusSelector 组件
#
# 使用方法：
#   bash scripts/migrate-campus-selector.sh
#

echo "========================================="
echo "CampusSelector 组件迁移工具"
echo "========================================="
echo ""

PROJECT_ROOT="/home/xzw65/Project/qm-system"
FRONTEND_DIR="$PROJECT_ROOT/frontend"

# 颜色定义
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# 查找所有本地的 CampusSelector 组件（排除 common 目录）
echo -e "${BLUE}正在查找本地 CampusSelector 组件...${NC}"
echo ""

SELECTOR_FILES=$(find "$FRONTEND_DIR" -name "CampusSelector.tsx" ! -path "*/common/*" 2>/dev/null)
COUNT=$(echo "$SELECTOR_FILES" | grep -c '^' 2>/dev/null || echo 0)

if [ "$COUNT" -eq 0 ]; then
    echo -e "${GREEN}✅ 未找到需要迁移的本地 CampusSelector 组件${NC}"
    echo ""
    exit 0
fi

echo -e "${YELLOW}找到 $COUNT 个本地 CampusSelector 组件：${NC}"
echo ""
echo "$SELECTOR_FILES" | nl
echo ""

# 提供选项
echo "========================================="
echo "请选择操作："
echo "1) 列出使用这些组件的文件"
echo "2) 生成迁移命令（查看）"
echo "3) 执行迁移（删除本地组件）"
echo "4) 退出"
echo "========================================="
read -p "请输入选项 (1-4): " choice

case $choice in
  1)
    echo ""
    echo -e "${BLUE}查找引用这些组件的文件...${NC}"
    echo ""
    for file in $SELECTOR_FILES; do
      dir=$(dirname "$file")
      echo -e "${YELLOW}组件位置: $file${NC}"
      echo -e "${GREEN}被以下文件引用:${NC}"
      grep -r "from ['\"].*CampusSelector['\"]" "$dir/.." --include="*.tsx" --include="*.ts" | head -10
      echo ""
    done
    ;;
    
  2)
    echo ""
    echo -e "${BLUE}生成迁移命令（仅查看，不执行）：${NC}"
    echo ""
    echo "# ===== 删除本地 CampusSelector 组件 ====="
    for file in $SELECTOR_FILES; do
      echo "rm \"$file\""
    done
    echo ""
    echo "# ===== 然后在使用处修改导入路径 ====="
    echo "# 从："
    echo "#   import CampusSelector from './components/CampusSelector';"
    echo "# 改为："
    echo "#   import CampusSelector from '@/components/common/CampusSelector';"
    echo ""
    ;;
    
  3)
    echo ""
    read -p "⚠️  确定要删除这些本地组件吗？(yes/no): " confirm
    if [ "$confirm" = "yes" ]; then
      echo ""
      echo -e "${YELLOW}开始删除本地 CampusSelector 组件...${NC}"
      for file in $SELECTOR_FILES; do
        if [ -f "$file" ]; then
          rm "$file"
          echo -e "${GREEN}✓${NC} 已删除: $file"
        fi
      done
      echo ""
      echo -e "${GREEN}✅ 删除完成！${NC}"
      echo ""
      echo -e "${YELLOW}⚠️  注意事项：${NC}"
      echo "1. 请将所有导入路径改为: @/components/common/CampusSelector"
      echo "2. 运行 'npm run build' 检查是否有错误"
      echo "3. 测试相关页面功能是否正常"
      echo ""
    else
      echo -e "${BLUE}已取消操作${NC}"
    fi
    ;;
    
  4)
    echo -e "${BLUE}退出${NC}"
    exit 0
    ;;
    
  *)
    echo -e "${RED}无效选项${NC}"
    exit 1
    ;;
esac

echo ""
echo "========================================="
echo "迁移指南："
echo "========================================="
echo "1. 查看文档: frontend/components/common/README_CampusSelector.md"
echo "2. 查看示例: frontend/pages/test/CampusSelectorDemo.tsx"
echo "3. 更新导入: import CampusSelector from '@/components/common/CampusSelector'"
echo ""
echo "常用配置："
echo "  <CampusSelector useGlobalState />                    # 基础使用"
echo "  <CampusSelector useGlobalState showAddButton />      # 带添加功能"
echo "  <CampusSelector value={v} onChange={set} campuses={} /> # 受控组件"
echo "========================================="

