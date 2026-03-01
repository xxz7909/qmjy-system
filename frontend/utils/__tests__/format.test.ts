import { formatCurrency, formatNumber, formatPercentage, formatDate } from '../format';

describe('format utilities', () => {
  describe('formatCurrency', () => {
    it('should format positive numbers correctly', () => {
      expect(formatCurrency(1234.56)).toBe('짜1,234.56');
      expect(formatCurrency(1000)).toBe('짜1,000.00');
    });

    it('should format negative numbers correctly', () => {
      expect(formatCurrency(-1234.56)).toBe('-짜1,234.56');
    });

    it('should format zero correctly', () => {
      expect(formatCurrency(0)).toBe('짜0.00');
    });
  });

  describe('formatNumber', () => {
    it('should format large numbers with commas', () => {
      expect(formatNumber(1234567)).toBe('1,234,567');
      expect(formatNumber(1000000)).toBe('1,000,000');
    });

    it('should format decimal numbers', () => {
      expect(formatNumber(1234.56)).toBe('1,234.56');
    });
  });

  describe('formatPercentage', () => {
    it('should format percentages correctly', () => {
      expect(formatPercentage(0.1234)).toBe('12.3%');
      expect(formatPercentage(0.5)).toBe('50.0%');
      expect(formatPercentage(1)).toBe('100.0%');
    });
  });

  describe('formatDate', () => {
    it('should format dates correctly', () => {
      const date = new Date('2024-01-01T10:30:00Z');
      expect(formatDate(date)).toBe('2024-01-01');
    });
  });
});
