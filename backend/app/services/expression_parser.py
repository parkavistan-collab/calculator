"""Safe expression evaluator built on `ast` (never uses eval())."""
import ast
from decimal import Decimal

from app.operations import addition, division, multiplication, subtraction
from app.operations.base import CalculatorError, to_number

MAX_LENGTH = 200
_BINARY = {
    ast.Add: addition.execute,
    ast.Sub: subtraction.execute,
    ast.Mult: multiplication.execute,
    ast.Div: division.execute,
}


def _eval(node: ast.AST) -> Decimal:
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return Decimal(str(node.value))
    if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
        return _BINARY[type(node.op)](_eval(node.left), _eval(node.right))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, (ast.UAdd, ast.USub)):
        value = _eval(node.operand)
        return -value if isinstance(node.op, ast.USub) else value
    raise CalculatorError("Only numbers and + - * / ( ) are allowed")


def evaluate(expression: str) -> int | float:
    expression = expression.replace("×", "*").replace("÷", "/").strip()
    if not expression or len(expression) > MAX_LENGTH:
        raise CalculatorError(f"Expression must be 1-{MAX_LENGTH} characters")
    try:
        tree = ast.parse(expression, mode="eval")
    except (SyntaxError, ValueError, RecursionError):
        raise CalculatorError("Invalid expression") from None
    try:
        return to_number(_eval(tree.body))
    except RecursionError:
        raise CalculatorError("Expression is too deeply nested") from None
