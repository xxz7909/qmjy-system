const fs = require('fs');
const path = require('path');

const filePath = path.join(__dirname, 'frontend/pages/teaching-quality/campus/6-management-data/24-employee-kpi-plan/index.tsx');

let content = fs.readFileSync(filePath, 'utf-8');
const lines = content.split('\n');

// 要删除的行范围（索引从0开始）: 649-655 行（对应显示的 650-656 行）
// 根据输出，需要删除第 650-655 行（索引 649-654）
const linesToRemove = [649, 650, 651, 652, 653, 654];

const newLines = lines.filter((line, index) => !linesToRemove.includes(index));

const newContent = newLines.join('\n');

if (newContent !== content) {
    fs.writeFileSync(filePath, newContent, 'utf-8');
    console.log('File modified successfully! Removed lines 650-655.');
} else {
    console.log('No changes made.');
}
