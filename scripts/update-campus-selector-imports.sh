#!/bin/bash
#
# 批量更新 CampusSelector 导入路径
# 将本地导入改为统一组件导入
#

echo "========================================"
echo "批量更新 CampusSelector 导入路径"
echo "========================================"
echo ""

PROJECT_ROOT="/home/xzw65/Project/qm-system"
FRONTEND_DIR="$PROJECT_ROOT/frontend"

# 备份标记
TIMESTAMP=$(date +%Y%m%d_%H%M%S)
BACKUP_DIR="$PROJECT_ROOT/backups/campus-selector-$TIMESTAMP"

echo "🔍 查找需要更新的文件..."
echo ""

# 查找所有可能的导入模式
FILES=$(find "$FRONTEND_DIR" \( -name "*.tsx" -o -name "*.ts" \) \
  ! -path "*/node_modules/*" \
  ! -path "*/dist/*" \
  ! -path "*/common/CampusSelector.tsx" \
  -exec grep -l "from.*['\"].*CampusSelector['\"]" {} \; 2>/dev/null)

if [ -z "$FILES" ]; then
  echo "✅ 未找到需要更新的文件"
  exit 0
fi

COUNT=$(echo "$FILES" | wc -l)
echo "📝 找到 $COUNT 个文件需要检查"
echo ""

# 显示前10个文件
echo "示例文件："
echo "$FILES" | head -10 | nl
echo ""

read -p "是否继续查看详细信息？(y/n): " choice
if [ "$choice" != "y" ]; then
  echo "已取消"
  exit 0
fi

echo ""
echo "========================================"
echo "需要替换的导入模式："
echo "========================================"

# 查找各种导入模式
echo ""
echo "1️⃣  相对路径导入（需要替换）："
grep -n "from ['\"]\..*CampusSelector['\"]" $FILES 2>/dev/null | head -20

echo ""
echo "2️⃣  已经是统一导入（无需修改）："
grep -n "from ['\"]@/components/common/CampusSelector['\"]" $FILES 2>/dev/null | head -5

echo ""
echo "========================================"
echo ""

read -p "是否执行批量替换？(yes/no): " confirm
if [ "$confirm" != "yes" ]; then
  echo "已取消"
  exit 0
fi

# 创建备份
echo ""
echo "📦 创建备份到: $BACKUP_DIR"
mkdir -p "$BACKUP_DIR"

# 执行替换
echo ""
echo "🔄 开始批量替换..."
echo ""

UPDATED_COUNT=0

for file in $FILES; do
  # 检查文件是否包含需要替换的模式
  if grep -q "from ['\"]\..*CampusSelector['\"]" "$file" 2>/dev/null; then
    # 备份原文件
    RELATIVE_PATH="${file#$FRONTEND_DIR/}"
    BACKUP_FILE="$BACKUP_DIR/$RELATIVE_PATH"
    mkdir -p "$(dirname "$BACKUP_FILE")"
    cp "$file" "$BACKUP_FILE"
    
    # 执行替换
    # 替换 from './xxx/CampusSelector'
    # 替换 from '../xxx/CampusSelector'
    # 替换 from './components/CampusSelector'
    sed -i "s|from ['\"]\.\.*/.*CampusSelector['\"]|from '@/components/common/CampusSelector'|g" "$file"
    sed -i "s|from ['\"]\.\/components\/CampusSelector['\"]|from '@/components/common/CampusSelector'|g" "$file"
    
    echo "✓ 已更新: $RELATIVE_PATH"
    ((UPDATED_COUNT++))
  fi
done

echo ""
echo "========================================"
echo "✅ 完成！"
echo "========================================"
echo "更新文件数: $UPDATED_COUNT"
echo "备份位置: $BACKUP_DIR"
echo ""
echo "📝 下一步："
echo "1. 运行 'npm run build' 检查是否有错误"
echo "2. 测试相关页面功能"
echo "3. 如有问题，可从备份恢复"
echo ""
echo "恢复命令（如需要）："
echo "  cp -r $BACKUP_DIR/* $FRONTEND_DIR/"
echo "========================================"

