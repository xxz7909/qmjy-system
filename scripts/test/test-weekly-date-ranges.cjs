// 测试周度日期范围计算（周一到周日）
const dayjs = require('dayjs')
const isoWeek = require('dayjs/plugin/isoWeek')

dayjs.extend(isoWeek)

// 获取某一天属于月份的第几周（按周一到周日划分）
const getWeekOfMonth = (year, month, day) => {
    const date = dayjs(`${year}-${month}-${String(day).padStart(2, '0')}`)
    // 使用isoWeekday获取该日期所在ISO周的周一（ISO周从周一开始）
    const monday = date.startOf('isoWeek')
    
    // 获取当月1号所在ISO周的周一
    const firstDayOfMonth = dayjs(`${year}-${month}-01`)
    const firstMonday = firstDayOfMonth.startOf('isoWeek')
    
    // 计算周数差异
    const weeksDiff = monday.diff(firstMonday, 'week')
    
    return weeksDiff + 1
}

// 生成每周的日期范围（按周一到周日划分）
const generateWeekRanges = (year, month) => {
    const daysInMonth = dayjs(`${year}-${month}`).daysInMonth()
    const weekMap = new Map()

    for (let day = 1; day <= daysInMonth; day++) {
        const date = dayjs(`${year}-${month}-${String(day).padStart(2, '0')}`)
        
        // 获取该日期所在ISO周的周一和周日
        const monday = date.startOf('isoWeek')
        const sunday = date.endOf('isoWeek')
        
        // 计算周数
        const weekNum = getWeekOfMonth(year, month, day)
        
        if (!weekMap.has(weekNum)) {
            // 计算该周在本月的起始和结束日期
            const currentMonthNum = parseInt(month)
            
            // 周一如果在本月，就用周一的日期；否则用1号
            const weekStart = (monday.year() === parseInt(year) && monday.month() + 1 === currentMonthNum) 
                ? monday.date() 
                : 1
            
            // 周日如果在本月，就用周日的日期；否则用本月最后一天
            const weekEnd = (sunday.year() === parseInt(year) && sunday.month() + 1 === currentMonthNum) 
                ? sunday.date() 
                : daysInMonth
            
            weekMap.set(weekNum, { 
                start: weekStart, 
                end: weekEnd, 
                dates: [day],
                monday: monday.format('YYYY-MM-DD (ddd)'),
                sunday: sunday.format('YYYY-MM-DD (ddd)')
            })
        } else {
            const week = weekMap.get(weekNum)
            week.dates.push(day)
        }
    }

    return weekMap
}

// 测试几个月份
const testMonths = [
    { year: '2026', month: '02' }, // 2026年2月（当前月）
    { year: '2026', month: '01' }, // 2026年1月
    { year: '2026', month: '03' }, // 2026年3月
]

console.log('=' .repeat(80))
console.log('周度日期范围测试（按周一到周日划分）')
console.log('=' .repeat(80))

testMonths.forEach(({ year, month }) => {
    console.log(`\n📅 ${year}年${month}月:`)
    console.log('-'.repeat(80))
    
    const weekRanges = generateWeekRanges(year, month)
    const weeks = Array.from(weekRanges.keys()).sort((a, b) => a - b)
    
    weeks.forEach(weekNum => {
        const range = weekRanges.get(weekNum)
        console.log(`第${weekNum}周: ${month}月${range.start}日-${month}月${range.end}日`)
        console.log(`  周一: ${range.monday}`)
        console.log(`  周日: ${range.sunday}`)
        console.log(`  日期: [${range.dates.join(', ')}]`)
        console.log(`  天数: ${range.dates.length}天`)
    })
})

console.log('\n' + '='.repeat(80))
console.log('测试完成！')
console.log('='.repeat(80))
