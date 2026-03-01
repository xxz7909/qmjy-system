// Excel处理服务
import * as XLSX from 'xlsx'

export class ExcelService {
  /**
   * 导入Excel文件
   */
  static async importExcel(file: File): Promise<any[]> {
    return new Promise((resolve, reject) => {
      const reader = new FileReader()

      reader.onload = (e) => {
        try {
          const data = new Uint8Array(e.target?.result as ArrayBuffer)
          const workbook = XLSX.read(data, { type: 'array' })

          // 获取第一个工作表
          const firstSheetName = workbook.SheetNames[0]
          const worksheet = workbook.Sheets[firstSheetName]

          // 转换为JSON
          const jsonData = XLSX.utils.sheet_to_json(worksheet, {
            header: 1,
            defval: '',
          })

          // 处理数据
          const processedData = this.processImportedData(jsonData)
          resolve(processedData)
        } catch (error) {
          reject(new Error(`Excel文件解析失败: ${error}`))
        }
      }

      reader.onerror = () => {
        reject(new Error('文件读取失败'))
      }

      reader.readAsArrayBuffer(file)
    })
  }

  /**
   * 导出Excel文件
   */
  static exportExcel(config: any): void {
    try {
      // 创建工作簿
      const workbook = XLSX.utils.book_new()

      // 创建工作表
      const worksheet = XLSX.utils.aoa_to_sheet([
        config.columns,
        ...config.data.map((row: any) => config.columns.map((col: string) => row[col] || '')),
      ])

      // 设置列宽
      const colWidths = config.columns.map(() => ({ wch: 15 }))
      worksheet['!cols'] = colWidths

      // 添加工作表到工作簿
      XLSX.utils.book_append_sheet(workbook, worksheet, config.sheetName)

      // 导出文件
      XLSX.writeFile(workbook, `${config.fileName}.xlsx`)
    } catch (error) {
      throw new Error(`Excel文件导出失败: ${error}`)
    }
  }

  /**
   * 处理导入的数据
   */
  private static processImportedData(data: any[][]): any[] {
    if (data.length < 2) {
      return []
    }

    const headers = data[0]
    const rows = data.slice(1)

    return rows.map((row, index) => {
      const item: any = { id: `imported_${Date.now()}_${index}` }

      headers.forEach((header, colIndex) => {
        if (header && row[colIndex] !== undefined) {
          const value = row[colIndex]
          // 处理数字类型
          if (typeof value === 'string' && /^\d+(\.\d+)?$/.test(value)) {
            item[header] = parseFloat(value)
          } else if (typeof value === 'string' && /^\d+$/.test(value)) {
            item[header] = parseInt(value, 10)
          } else {
            item[header] = value
          }
        }
      })

      return item
    })
  }
}
