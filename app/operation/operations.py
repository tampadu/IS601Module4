# app/operation/operations.py
from __future__ import annotations
from typing import Protocol

class Operation(Protocol):
    def execute(self, a: float, b: float) -> float:
        ...

class Add:
    name = "add"
    symbol = "+"

    def execute(self, a: float, b: float) -> float:
        return a + b

class Subtract:
    name = "subtract"
    symbol = "-"

    def execute(self, a: float, b: float) -> float:
        return a - b

class Multiply:
    name = "multiply"
    symbol = "*"

    def execute(self, a: float, b: float) -> float:
        return a * b

class Divide:
    name = "divide"
    symbol = "/"

    def execute(self, a: float, b: float) -> float:
        if b == 0:
            raise ZeroDivisionError("Cannot divide by zero")
        return a / b

# registry for the factory
_OPERATION_REGISTRY = {
    Add.name: Add,
    Add.symbol: Add,
    Subtract.name: Subtract,
    Subtract.symbol: Subtract,
    Multiply.name: Multiply,
    Multiply.symbol: Multiply,
    Divide.name: Divide,
    Divide.symbol: Divide,
}

def get_operation_class(op_token: str):
    token = op_token.strip().lower()
    return _OPERATION_REGISTRY.get(token)
