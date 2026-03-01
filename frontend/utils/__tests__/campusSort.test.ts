/**
 * 校区排序功能测试
 */

import { describe, it, expect } from 'vitest'
import {
  getCampusSortIndex,
  sortCampuses,
  getSortedCampusNames,
  getSortedCampusOptions,
  normalizeCampusName,
  isSameCampus,
} from '../campusSort'

describe('校区排序功能测试', () => {
  describe('getCampusSortIndex', () => {
    it('应该正确返回不带省份的校区索引', () => {
      expect(getCampusSortIndex('盛邦')).toBe(0)
      expect(getCampusSortIndex('冀美')).toBe(1)
      expect(getCampusSortIndex('石美')).toBe(2)
      expect(getCampusSortIndex('晋美')).toBe(3)
      expect(getCampusSortIndex('黔美')).toBe(8)
    })

    it('应该正确返回带省份的校区索引', () => {
      expect(getCampusSortIndex('河北盛邦')).toBe(0)
      expect(getCampusSortIndex('河北冀美')).toBe(1)
      expect(getCampusSortIndex('山西晋美')).toBe(3)
      expect(getCampusSortIndex('广西桂美')).toBe(6)
      expect(getCampusSortIndex('贵州黔美')).toBe(8)
    })

    it('应该正确返回带"校区"后缀的校区索引', () => {
      expect(getCampusSortIndex('盛邦校区')).toBe(0)
      expect(getCampusSortIndex('河北盛邦校区')).toBe(0)
      expect(getCampusSortIndex('冀美校区')).toBe(1)
      expect(getCampusSortIndex('河北冀美校区')).toBe(1)
    })

    it('对于未知校区应该返回最大值', () => {
      const maxIndex = Math.max(9, 9) // CAMPUS_SORT_ORDER.length
      expect(getCampusSortIndex('未知校区')).toBe(maxIndex)
      expect(getCampusSortIndex('新校区')).toBe(maxIndex)
    })
  })

  describe('sortCampuses - 字符串数组', () => {
    it('应该正确排序不带省份的校区名称', () => {
      const campuses = ['晋美', '盛邦', '冀美', '石美']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['盛邦', '冀美', '石美', '晋美'])
    })

    it('应该正确排序带省份的校区名称', () => {
      const campuses = ['山西晋美', '河北盛邦', '河北冀美', '广西桂美']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['河北盛邦', '河北冀美', '山西晋美', '广西桂美'])
    })

    it('应该正确排序带"校区"后缀的校区名称', () => {
      const campuses = ['晋美校区', '盛邦校区', '冀美校区']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['盛邦校区', '冀美校区', '晋美校区'])
    })

    it('应该正确排序混合格式的校区名称', () => {
      const campuses = ['河北冀美校区', '盛邦', '山西晋美校区', '冀美校区']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['盛邦', '河北冀美校区', '冀美校区', '山西晋美校区'])
    })

    it('未知校区应该排在最后并按字母顺序排列', () => {
      const campuses = ['未知B', '盛邦', '未知A', '冀美']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['盛邦', '冀美', '未知A', '未知B'])
    })
  })

  describe('sortCampuses - 对象数组', () => {
    it('应该正确排序对象数组（默认使用name字段）', () => {
      const campuses = [
        { id: '3', name: '晋美校区' },
        { id: '1', name: '盛邦校区' },
        { id: '2', name: '冀美校区' },
      ]
      const sorted = sortCampuses(campuses)
      expect(sorted.map(c => c.name)).toEqual(['盛邦校区', '冀美校区', '晋美校区'])
    })

    it('应该正确排序对象数组（指定字段名）', () => {
      const campuses = [
        { id: '3', campusName: '晋美校区' },
        { id: '1', campusName: '盛邦校区' },
        { id: '2', campusName: '冀美校区' },
      ]
      const sorted = sortCampuses(campuses, 'campusName')
      expect(sorted.map(c => c.campusName)).toEqual(['盛邦校区', '冀美校区', '晋美校区'])
    })

    it('应该保持对象的其他属性不变', () => {
      const campuses = [
        { id: '3', name: '晋美校区', code: 'JM' },
        { id: '1', name: '盛邦校区', code: 'SB' },
      ]
      const sorted = sortCampuses(campuses)
      expect(sorted[0]).toEqual({ id: '1', name: '盛邦校区', code: 'SB' })
      expect(sorted[1]).toEqual({ id: '3', name: '晋美校区', code: 'JM' })
    })
  })

  describe('getSortedCampusNames', () => {
    it('应该返回排序后的校区名称数组', () => {
      const names = ['晋美校区', '盛邦校区', '冀美校区']
      const sorted = getSortedCampusNames(names)
      expect(sorted).toEqual(['盛邦校区', '冀美校区', '晋美校区'])
    })
  })

  describe('getSortedCampusOptions', () => {
    it('应该返回排序后的选项数组', () => {
      const options = [
        { value: '晋美校区', label: '晋美校区' },
        { value: '盛邦校区', label: '盛邦校区' },
        { value: '冀美校区', label: '冀美校区' },
      ]
      const sorted = getSortedCampusOptions(options)
      expect(sorted.map(o => o.label)).toEqual(['盛邦校区', '冀美校区', '晋美校区'])
    })
  })

  describe('normalizeCampusName', () => {
    it('应该移除省份前缀', () => {
      expect(normalizeCampusName('河北盛邦')).toBe('盛邦')
      expect(normalizeCampusName('山西晋美')).toBe('晋美')
      expect(normalizeCampusName('广西桂美')).toBe('桂美')
      expect(normalizeCampusName('贵州黔美')).toBe('黔美')
    })

    it('应该保留不带省份的校区名称', () => {
      expect(normalizeCampusName('盛邦')).toBe('盛邦')
      expect(normalizeCampusName('冀美')).toBe('冀美')
    })

    it('应该保留"校区"后缀', () => {
      expect(normalizeCampusName('河北盛邦校区')).toBe('盛邦校区')
      expect(normalizeCampusName('盛邦校区')).toBe('盛邦校区')
    })
  })

  describe('isSameCampus', () => {
    it('应该正确判断相同的校区（忽略省份）', () => {
      expect(isSameCampus('河北盛邦', '盛邦')).toBe(true)
      expect(isSameCampus('河北盛邦校区', '盛邦校区')).toBe(true)
      expect(isSameCampus('山西晋美', '晋美')).toBe(true)
    })

    it('应该正确判断不同的校区', () => {
      expect(isSameCampus('盛邦', '冀美')).toBe(false)
      expect(isSameCampus('河北盛邦', '山西晋美')).toBe(false)
    })

    it('应该正确判断相同的校区（都带省份）', () => {
      expect(isSameCampus('河北盛邦', '河北盛邦')).toBe(true)
      expect(isSameCampus('山西晋美', '山西晋美')).toBe(true)
    })
  })

  describe('完整排序测试', () => {
    it('应该按照标准顺序排列所有校区', () => {
      const campuses = [
        '贵州黔美校区',
        '广西邕美校区',
        '广西桂美校区',
        '山西太美校区',
        '山西原美校区',
        '山西晋美校区',
        '河北石美校区',
        '河北冀美校区',
        '河北盛邦校区',
      ]
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual([
        '河北盛邦校区',
        '河北冀美校区',
        '河北石美校区',
        '山西晋美校区',
        '山西原美校区',
        '山西太美校区',
        '广西桂美校区',
        '广西邕美校区',
        '贵州黔美校区',
      ])
    })

    it('应该正确处理混合格式的完整校区列表', () => {
      const campuses = [
        { id: '9', name: '贵州黔美校区' },
        { id: '8', name: '邕美校区' },
        { id: '7', name: '广西桂美校区' },
        { id: '6', name: '太美' },
        { id: '5', name: '山西原美校区' },
        { id: '4', name: '晋美校区' },
        { id: '3', name: '河北石美校区' },
        { id: '2', name: '冀美' },
        { id: '1', name: '河北盛邦校区' },
      ]
      const sorted = sortCampuses(campuses)
      expect(sorted.map(c => c.id)).toEqual(['1', '2', '3', '4', '5', '6', '7', '8', '9'])
    })
  })

  describe('边界情况测试', () => {
    it('应该正确处理空数组', () => {
      expect(sortCampuses([])).toEqual([])
    })

    it('应该正确处理单个元素', () => {
      expect(sortCampuses(['盛邦'])).toEqual(['盛邦'])
    })

    it('应该正确处理重复元素', () => {
      const campuses = ['盛邦', '冀美', '盛邦']
      const sorted = sortCampuses(campuses)
      expect(sorted).toEqual(['盛邦', '盛邦', '冀美'])
    })

    it('应该不修改原数组', () => {
      const original = ['晋美', '盛邦', '冀美']
      const originalCopy = [...original]
      sortCampuses(original)
      expect(original).toEqual(originalCopy)
    })
  })
})
