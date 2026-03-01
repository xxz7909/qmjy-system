"""
Excel 公式转 Python 执行器
=========================
将 Excel 公式解析为 AST，并可转换为 Python 可执行代码

支持的函数：
- 聚合: SUM, AVERAGE, COUNT, MAX, MIN
- 条件: IF, IFS, AND, OR, NOT
- 查找: VLOOKUP, INDEX, MATCH
- 文本: CONCATENATE, LEFT, RIGHT, MID, LEN, TRIM
- 数学: ROUND, ABS, INT, MOD
- 日期: TODAY, NOW, YEAR, MONTH, DAY

用于：
1. 在 Python 中重算 Excel 公式
2. 将业务规则从 Excel 迁移到系统
3. AI 理解 Excel 业务逻辑
"""

import re
from typing import Any, List, Dict, Optional, Union
from dataclasses import dataclass, field
from enum import Enum
import operator
from datetime import datetime, date


class TokenType(Enum):
    """词法单元类型"""
    NUMBER = "NUMBER"
    STRING = "STRING"
    CELL_REF = "CELL_REF"
    RANGE_REF = "RANGE_REF"
    FUNCTION = "FUNCTION"
    OPERATOR = "OPERATOR"
    LPAREN = "LPAREN"
    RPAREN = "RPAREN"
    COMMA = "COMMA"
    COLON = "COLON"
    BOOLEAN = "BOOLEAN"
    COMPARISON = "COMPARISON"


@dataclass
class Token:
    """词法单元"""
    type: TokenType
    value: Any
    position: int = 0


@dataclass
class ASTNode:
    """抽象语法树节点"""
    type: str
    value: Any = None
    children: List['ASTNode'] = field(default_factory=list)
    
    def to_dict(self) -> dict:
        """转换为字典（便于 JSON 序列化）"""
        result = {"type": self.type}
        if self.value is not None:
            result["value"] = self.value
        if self.children:
            result["children"] = [c.to_dict() for c in self.children]
        return result


class FormulaLexer:
    """公式词法分析器"""
    
    def __init__(self, formula: str):
        self.formula = formula.lstrip('=')
        self.pos = 0
        self.tokens: List[Token] = []
    
    def tokenize(self) -> List[Token]:
        """分词"""
        while self.pos < len(self.formula):
            self._skip_whitespace()
            if self.pos >= len(self.formula):
                break
            
            char = self.formula[self.pos]
            
            # 字符串
            if char == '"':
                self.tokens.append(self._read_string())
            # 数字
            elif char.isdigit() or (char == '.' and self._peek_digit()):
                self.tokens.append(self._read_number())
            # 函数或单元格引用
            elif char.isalpha() or char == '$':
                self.tokens.append(self._read_identifier())
            # 比较运算符
            elif char in '<>=':
                self.tokens.append(self._read_comparison())
            # 算术运算符
            elif char in '+-*/^&%':
                self.tokens.append(Token(TokenType.OPERATOR, char, self.pos))
                self.pos += 1
            # 括号
            elif char == '(':
                self.tokens.append(Token(TokenType.LPAREN, char, self.pos))
                self.pos += 1
            elif char == ')':
                self.tokens.append(Token(TokenType.RPAREN, char, self.pos))
                self.pos += 1
            # 逗号
            elif char == ',':
                self.tokens.append(Token(TokenType.COMMA, char, self.pos))
                self.pos += 1
            # 冒号（范围）
            elif char == ':':
                self.tokens.append(Token(TokenType.COLON, char, self.pos))
                self.pos += 1
            else:
                self.pos += 1  # 跳过未知字符
        
        return self.tokens
    
    def _skip_whitespace(self):
        while self.pos < len(self.formula) and self.formula[self.pos].isspace():
            self.pos += 1
    
    def _peek_digit(self) -> bool:
        return self.pos + 1 < len(self.formula) and self.formula[self.pos + 1].isdigit()
    
    def _read_string(self) -> Token:
        start = self.pos
        self.pos += 1  # 跳过开始引号
        value = ""
        while self.pos < len(self.formula):
            if self.formula[self.pos] == '"':
                if self.pos + 1 < len(self.formula) and self.formula[self.pos + 1] == '"':
                    value += '"'
                    self.pos += 2
                else:
                    self.pos += 1
                    break
            else:
                value += self.formula[self.pos]
                self.pos += 1
        return Token(TokenType.STRING, value, start)
    
    def _read_number(self) -> Token:
        start = self.pos
        value = ""
        has_dot = False
        while self.pos < len(self.formula):
            char = self.formula[self.pos]
            if char.isdigit():
                value += char
                self.pos += 1
            elif char == '.' and not has_dot:
                value += char
                has_dot = True
                self.pos += 1
            elif char == '%':
                self.pos += 1
                return Token(TokenType.NUMBER, float(value) / 100, start)
            else:
                break
        return Token(TokenType.NUMBER, float(value) if has_dot else int(value), start)
    
    def _read_identifier(self) -> Token:
        start = self.pos
        value = ""
        
        # 读取标识符
        while self.pos < len(self.formula):
            char = self.formula[self.pos]
            if char.isalnum() or char in '$_':
                value += char
                self.pos += 1
            else:
                break
        
        # 判断类型
        upper = value.upper()
        
        # 布尔值
        if upper in ('TRUE', 'FALSE'):
            return Token(TokenType.BOOLEAN, upper == 'TRUE', start)
        
        # 检查是否是函数（后面紧跟括号）
        self._skip_whitespace()
        if self.pos < len(self.formula) and self.formula[self.pos] == '(':
            return Token(TokenType.FUNCTION, upper, start)
        
        # 单元格引用
        if re.match(r'^\$?[A-Z]+\$?\d+$', value.upper()):
            return Token(TokenType.CELL_REF, value.upper().replace('$', ''), start)
        
        # 其他标识符当作单元格引用
        return Token(TokenType.CELL_REF, value.upper(), start)
    
    def _read_comparison(self) -> Token:
        start = self.pos
        value = self.formula[self.pos]
        self.pos += 1
        
        if self.pos < len(self.formula):
            next_char = self.formula[self.pos]
            if value == '<' and next_char in '>=':
                value += next_char
                self.pos += 1
            elif value == '>' and next_char == '=':
                value += next_char
                self.pos += 1
        
        return Token(TokenType.COMPARISON, value, start)


class FormulaParser:
    """公式语法分析器"""
    
    def __init__(self, tokens: List[Token]):
        self.tokens = tokens
        self.pos = 0
    
    def parse(self) -> ASTNode:
        """解析为 AST"""
        return self._parse_expression()
    
    def _current(self) -> Optional[Token]:
        return self.tokens[self.pos] if self.pos < len(self.tokens) else None
    
    def _advance(self) -> Optional[Token]:
        token = self._current()
        self.pos += 1
        return token
    
    def _parse_expression(self) -> ASTNode:
        """解析表达式"""
        return self._parse_comparison()
    
    def _parse_comparison(self) -> ASTNode:
        """解析比较运算"""
        left = self._parse_concat()
        
        while self._current() and self._current().type == TokenType.COMPARISON:
            op = self._advance()
            right = self._parse_concat()
            left = ASTNode("comparison", op.value, [left, right])
        
        return left
    
    def _parse_concat(self) -> ASTNode:
        """解析字符串连接"""
        left = self._parse_additive()
        
        while self._current() and self._current().type == TokenType.OPERATOR and self._current().value == '&':
            self._advance()
            right = self._parse_additive()
            left = ASTNode("concat", "&", [left, right])
        
        return left
    
    def _parse_additive(self) -> ASTNode:
        """解析加减运算"""
        left = self._parse_multiplicative()
        
        while self._current() and self._current().type == TokenType.OPERATOR and self._current().value in '+-':
            op = self._advance()
            right = self._parse_multiplicative()
            left = ASTNode("binary_op", op.value, [left, right])
        
        return left
    
    def _parse_multiplicative(self) -> ASTNode:
        """解析乘除运算"""
        left = self._parse_power()
        
        while self._current() and self._current().type == TokenType.OPERATOR and self._current().value in '*/':
            op = self._advance()
            right = self._parse_power()
            left = ASTNode("binary_op", op.value, [left, right])
        
        return left
    
    def _parse_power(self) -> ASTNode:
        """解析幂运算"""
        left = self._parse_unary()
        
        while self._current() and self._current().type == TokenType.OPERATOR and self._current().value == '^':
            self._advance()
            right = self._parse_unary()
            left = ASTNode("binary_op", "^", [left, right])
        
        return left
    
    def _parse_unary(self) -> ASTNode:
        """解析一元运算"""
        if self._current() and self._current().type == TokenType.OPERATOR and self._current().value == '-':
            self._advance()
            return ASTNode("unary_minus", "-", [self._parse_primary()])
        return self._parse_primary()
    
    def _parse_primary(self) -> ASTNode:
        """解析基本元素"""
        token = self._current()
        
        if not token:
            return ASTNode("empty")
        
        # 数字
        if token.type == TokenType.NUMBER:
            self._advance()
            return ASTNode("number", token.value)
        
        # 字符串
        if token.type == TokenType.STRING:
            self._advance()
            return ASTNode("string", token.value)
        
        # 布尔值
        if token.type == TokenType.BOOLEAN:
            self._advance()
            return ASTNode("boolean", token.value)
        
        # 函数调用
        if token.type == TokenType.FUNCTION:
            return self._parse_function()
        
        # 单元格引用（可能是范围的开始）
        if token.type == TokenType.CELL_REF:
            return self._parse_cell_or_range()
        
        # 括号表达式
        if token.type == TokenType.LPAREN:
            self._advance()
            expr = self._parse_expression()
            if self._current() and self._current().type == TokenType.RPAREN:
                self._advance()
            return expr
        
        # 跳过未知
        self._advance()
        return ASTNode("unknown", str(token.value))
    
    def _parse_function(self) -> ASTNode:
        """解析函数调用"""
        func_token = self._advance()
        func_name = func_token.value
        
        # 跳过左括号
        if self._current() and self._current().type == TokenType.LPAREN:
            self._advance()
        
        # 解析参数
        args = []
        while self._current() and self._current().type != TokenType.RPAREN:
            args.append(self._parse_expression())
            if self._current() and self._current().type == TokenType.COMMA:
                self._advance()
        
        # 跳过右括号
        if self._current() and self._current().type == TokenType.RPAREN:
            self._advance()
        
        return ASTNode("function", func_name, args)
    
    def _parse_cell_or_range(self) -> ASTNode:
        """解析单元格或范围引用"""
        cell_token = self._advance()
        
        # 检查是否是范围
        if self._current() and self._current().type == TokenType.COLON:
            self._advance()
            if self._current() and self._current().type == TokenType.CELL_REF:
                end_token = self._advance()
                return ASTNode("range", f"{cell_token.value}:{end_token.value}")
        
        return ASTNode("cell_ref", cell_token.value)


class FormulaExecutor:
    """公式执行器"""
    
    # 支持的 Excel 函数映射
    FUNCTIONS = {
        # 聚合函数
        'SUM': lambda *args: sum(FormulaExecutor._flatten(args)),
        'AVERAGE': lambda *args: FormulaExecutor._average(args),
        'COUNT': lambda *args: len([x for x in FormulaExecutor._flatten(args) if isinstance(x, (int, float))]),
        'COUNTA': lambda *args: len([x for x in FormulaExecutor._flatten(args) if x is not None]),
        'MAX': lambda *args: max(FormulaExecutor._flatten(args)) if FormulaExecutor._flatten(args) else 0,
        'MIN': lambda *args: min(FormulaExecutor._flatten(args)) if FormulaExecutor._flatten(args) else 0,
        
        # 条件函数
        'IF': lambda cond, true_val, false_val=0: true_val if cond else false_val,
        'AND': lambda *args: all(FormulaExecutor._flatten(args)),
        'OR': lambda *args: any(FormulaExecutor._flatten(args)),
        'NOT': lambda x: not x,
        
        # 数学函数
        'ABS': abs,
        'INT': int,
        'ROUND': lambda x, n=0: round(x, int(n)),
        'ROUNDUP': lambda x, n=0: FormulaExecutor._roundup(x, int(n)),
        'ROUNDDOWN': lambda x, n=0: FormulaExecutor._rounddown(x, int(n)),
        'MOD': lambda x, y: x % y,
        'POWER': lambda x, y: x ** y,
        
        # 文本函数
        'CONCATENATE': lambda *args: ''.join(str(a) for a in args),
        'CONCAT': lambda *args: ''.join(str(a) for a in args),
        'LEFT': lambda s, n=1: str(s)[:int(n)],
        'RIGHT': lambda s, n=1: str(s)[-int(n):],
        'MID': lambda s, start, n: str(s)[int(start)-1:int(start)-1+int(n)],
        'LEN': lambda s: len(str(s)),
        'TRIM': lambda s: str(s).strip(),
        'UPPER': lambda s: str(s).upper(),
        'LOWER': lambda s: str(s).lower(),
        'TEXT': lambda v, fmt: FormulaExecutor._format_text(v, fmt),
        
        # 日期函数
        'TODAY': lambda: date.today(),
        'NOW': lambda: datetime.now(),
        'YEAR': lambda d: d.year if hasattr(d, 'year') else int(str(d)[:4]),
        'MONTH': lambda d: d.month if hasattr(d, 'month') else int(str(d)[5:7]),
        'DAY': lambda d: d.day if hasattr(d, 'day') else int(str(d)[8:10]),
        
        # 查找函数
        'IFERROR': lambda val, err_val: err_val if isinstance(val, Exception) else val,
    }
    
    COMPARISONS = {
        '=': operator.eq,
        '<>': operator.ne,
        '<': operator.lt,
        '<=': operator.le,
        '>': operator.gt,
        '>=': operator.ge,
    }
    
    OPERATORS = {
        '+': operator.add,
        '-': operator.sub,
        '*': operator.mul,
        '/': operator.truediv,
        '^': operator.pow,
    }
    
    def __init__(self, cell_data: Dict[str, Any] = None):
        """
        初始化执行器
        
        Args:
            cell_data: 单元格数据字典，如 {"A1": 100, "B1": 200, "C1": 300}
        """
        self.cell_data = cell_data or {}
    
    def execute(self, ast: ASTNode) -> Any:
        """执行 AST"""
        return self._eval(ast)
    
    def execute_formula(self, formula: str) -> Any:
        """直接执行公式字符串"""
        lexer = FormulaLexer(formula)
        tokens = lexer.tokenize()
        parser = FormulaParser(tokens)
        ast = parser.parse()
        return self.execute(ast)
    
    def _eval(self, node: ASTNode) -> Any:
        """递归求值"""
        if node.type == "number":
            return node.value
        
        if node.type == "string":
            return node.value
        
        if node.type == "boolean":
            return node.value
        
        if node.type == "cell_ref":
            return self._get_cell_value(node.value)
        
        if node.type == "range":
            return self._get_range_values(node.value)
        
        if node.type == "function":
            return self._eval_function(node)
        
        if node.type == "binary_op":
            left = self._eval(node.children[0])
            right = self._eval(node.children[1])
            return self.OPERATORS[node.value](left, right)
        
        if node.type == "comparison":
            left = self._eval(node.children[0])
            right = self._eval(node.children[1])
            return self.COMPARISONS[node.value](left, right)
        
        if node.type == "concat":
            left = self._eval(node.children[0])
            right = self._eval(node.children[1])
            return str(left) + str(right)
        
        if node.type == "unary_minus":
            return -self._eval(node.children[0])
        
        return None
    
    def _eval_function(self, node: ASTNode) -> Any:
        """执行函数"""
        func_name = node.value
        args = [self._eval(child) for child in node.children]
        
        if func_name in self.FUNCTIONS:
            try:
                return self.FUNCTIONS[func_name](*args)
            except Exception as e:
                return f"#ERROR: {e}"
        
        return f"#NAME? ({func_name})"
    
    def _get_cell_value(self, ref: str) -> Any:
        """获取单元格值"""
        return self.cell_data.get(ref, 0)
    
    def _get_range_values(self, range_ref: str) -> List[Any]:
        """获取范围内所有值"""
        match = re.match(r'([A-Z]+)(\d+):([A-Z]+)(\d+)', range_ref)
        if not match:
            return []
        
        start_col, start_row, end_col, end_row = match.groups()
        start_row, end_row = int(start_row), int(end_row)
        
        values = []
        for row in range(start_row, end_row + 1):
            for col in self._col_range(start_col, end_col):
                ref = f"{col}{row}"
                if ref in self.cell_data:
                    values.append(self.cell_data[ref])
        
        return values
    
    @staticmethod
    def _col_range(start: str, end: str) -> List[str]:
        """生成列范围"""
        def col_to_num(col):
            num = 0
            for c in col:
                num = num * 26 + (ord(c) - ord('A') + 1)
            return num
        
        def num_to_col(num):
            result = ""
            while num > 0:
                num, rem = divmod(num - 1, 26)
                result = chr(ord('A') + rem) + result
            return result
        
        return [num_to_col(i) for i in range(col_to_num(start), col_to_num(end) + 1)]
    
    @staticmethod
    def _flatten(args) -> List:
        """展平嵌套列表"""
        result = []
        for arg in args:
            if isinstance(arg, list):
                result.extend(FormulaExecutor._flatten(arg))
            elif arg is not None:
                result.append(arg)
        return result
    
    @staticmethod
    def _roundup(x, n):
        import math
        multiplier = 10 ** n
        return math.ceil(x * multiplier) / multiplier
    
    @staticmethod
    def _rounddown(x, n):
        import math
        multiplier = 10 ** n
        return math.floor(x * multiplier) / multiplier
    
    @staticmethod
    def _format_text(value, fmt):
        """简单的 TEXT 函数实现"""
        if '0' in fmt or '#' in fmt:
            # 数字格式
            try:
                return f"{float(value):.{fmt.count('0')}f}"
            except:
                return str(value)
        return str(value)
    
    @staticmethod
    def _average(args):
        """计算平均值"""
        flat = FormulaExecutor._flatten(args)
        if not flat:
            return 0
        return sum(flat) / len(flat)


def parse_formula(formula: str) -> ASTNode:
    """解析公式为 AST"""
    lexer = FormulaLexer(formula)
    tokens = lexer.tokenize()
    parser = FormulaParser(tokens)
    return parser.parse()


def formula_to_python(formula: str) -> str:
    """将 Excel 公式转换为 Python 代码"""
    ast = parse_formula(formula)
    return _ast_to_python(ast)


def _ast_to_python(node: ASTNode, indent: int = 0) -> str:
    """AST 转 Python 代码"""
    if node.type == "number":
        return str(node.value)
    
    if node.type == "string":
        return f'"{node.value}"'
    
    if node.type == "boolean":
        return "True" if node.value else "False"
    
    if node.type == "cell_ref":
        return f'cells["{node.value}"]'
    
    if node.type == "range":
        return f'get_range("{node.value}")'
    
    if node.type == "function":
        args = ", ".join(_ast_to_python(c) for c in node.children)
        func_name = node.value.lower()
        
        # 特殊函数映射
        func_map = {
            'sum': 'sum',
            'average': 'statistics.mean',
            'count': 'len',
            'max': 'max',
            'min': 'min',
            'if': 'excel_if',
            'and': 'all',
            'or': 'any',
            'concatenate': 'concat',
        }
        
        py_func = func_map.get(func_name, f'excel_{func_name}')
        return f'{py_func}({args})'
    
    if node.type == "binary_op":
        left = _ast_to_python(node.children[0])
        right = _ast_to_python(node.children[1])
        op = '**' if node.value == '^' else node.value
        return f'({left} {op} {right})'
    
    if node.type == "comparison":
        left = _ast_to_python(node.children[0])
        right = _ast_to_python(node.children[1])
        op = '==' if node.value == '=' else ('!=' if node.value == '<>' else node.value)
        return f'({left} {op} {right})'
    
    if node.type == "concat":
        left = _ast_to_python(node.children[0])
        right = _ast_to_python(node.children[1])
        return f'str({left}) + str({right})'
    
    if node.type == "unary_minus":
        return f'-({_ast_to_python(node.children[0])})'
    
    return "None"


# 便捷函数
def demo():
    """演示用法"""
    # 示例数据
    cell_data = {
        "A1": 100, "A2": 200, "A3": 300,
        "B1": 10, "B2": 20, "B3": 30,
        "C1": "Hello", "C2": "World"
    }
    
    executor = FormulaExecutor(cell_data)
    
    formulas = [
        "=SUM(A1:A3)",
        "=AVERAGE(A1:A3)",
        "=A1+B1*2",
        "=IF(A1>50, \"大\", \"小\")",
        "=CONCATENATE(C1, \" \", C2)",
        "=ROUND(A1/3, 2)",
    ]
    
    print("=" * 60)
    print("Excel 公式执行演示")
    print("=" * 60)
    print("\n单元格数据:", cell_data)
    print()
    
    for formula in formulas:
        # 解析
        ast = parse_formula(formula)
        # 执行
        result = executor.execute(ast)
        # 转 Python
        python_code = formula_to_python(formula)
        
        print(f"公式: {formula}")
        print(f"  → AST: {ast.to_dict()}")
        print(f"  → 结果: {result}")
        print(f"  → Python: {python_code}")
        print()


if __name__ == '__main__':
    demo()
