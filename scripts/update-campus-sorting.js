/**
 * 批量更新校区排序的脚本
 * 
 * 这个脚本会自动查找并更新所有涉及多校区展示的页面
 */

import fs from 'fs'
import path from 'path'
import { fileURLToPath } from 'url'

const __filename = fileURLToPath(import.meta.url)
const __dirname = path.dirname(__filename)

// 需要更新的文件列表
const filesToUpdate = [
  'frontend/pages/market/1-market-yearly-summary/1-mgnt-center-data-summary/01-core-data-summary.tsx',
  'frontend/pages/market/1-market-yearly-summary/1-mgnt-center-data-summary/02-newmedia-data-summary.tsx',
  'frontend/pages/market/1-market-yearly-summary/1-mgnt-center-data-summary/03-sem-data-summary.tsx',
  'frontend/pages/market/1-market-yearly-summary/1-mgnt-center-data-summary/04-online-partner-data-summary.tsx',
  'frontend/pages/market/1-market-yearly-summary/1-mgnt-center-data-summary/05-market-reputation-data-summary.tsx',
  'frontend/pages/market/1-market-yearly-summary/2-campus/01-campuse-network-data-table.tsx',
  'frontend/pages/market/1-market-yearly-summary/2-campus/02-newmedia-data-table.tsx',
  'frontend/pages/market/1-market-yearly-summary/2-campus/03-sem-data-table.tsx',
  'frontend/pages/market/1-market-yearly-summary/2-campus/04-online-partner-data-table.tsx',
  'frontend/pages/market/1-market-yearly-summary/2-campus/05-market-reputation-data-table.tsx',
]

// 需要替换的模式
const replacements = [
  {
    pattern: /const campuses = \[.*?\]/s,
    replacement: 'const campuses = getAllCampuses()',
    import: "import { getAllCampuses } from '@/stores/campusStore'",
  },
  {
    pattern: /const campusOptions = useMemo\(\(\) => [\s\S]*?\}, \[\]\)/m,
    replacement: `const campusOptions = useMemo(() => {
    const options = getAllCampuses().map(c => ({ label: c.name, value: c.name }))
    return sortCampuses(options, 'label')
  }, [])`,
    import: "import { sortCampuses } from '@/utils/campusSort'",
  },
]

function updateFile(filePath) {
  console.log(`处理文件: ${filePath}`)

  const fullPath = path.join(__dirname, filePath)
  
  if (!fs.existsSync(fullPath)) {
    console.log(`  ⚠️  文件不存在，跳过`)
    return
  }

  let content = fs.readFileSync(fullPath, 'utf-8')
  let modified = false

  // 检查是否需要添加导入
  const needsImport = !content.includes("from '@/stores/campusStore'") ||
                       !content.includes("from '@/utils/campusSort'")

  // 执行替换
  for (const { pattern, replacement, import: importStatement } of replacements) {
    if (pattern.test(content)) {
      content = content.replace(pattern, replacement)
      modified = true

      // 添加导入语句（如果需要）
      if (importStatement && !content.includes(importStatement)) {
        const importIndex = content.indexOf('import React')
        if (importIndex !== -1) {
          const insertPosition = content.indexOf('\n', importIndex)
          content = content.slice(0, insertPosition + 1) +
                    importStatement + '\n' +
                    content.slice(insertPosition + 1)
        }
      }

      console.log(`  ✓ 已应用替换: ${pattern.toString().slice(0, 50)}...`)
    }
  }

  if (modified) {
    fs.writeFileSync(fullPath, content, 'utf-8')
    console.log(`  ✓ 文件已更新`)
  } else {
    console.log(`  ℹ️  无需更新`)
  }
}

// 主函数
function main() {
  console.log('开始批量更新校区排序功能...\n')

  filesToUpdate.forEach(updateFile)

  console.log('\n✅ 批量更新完成！')
  console.log('\n建议手动检查以下内容：')
  console.log('1. 确认所有校区列表都使用了排序功能')
  console.log('2. 测试各个页面的校区显示顺序是否正确')
  console.log('3. 确认没有硬编码的校区数组')
}

main()
