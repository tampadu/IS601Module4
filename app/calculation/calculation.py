from dataclasses import dataclass
from typing import Any
from app.operation.operations import get_operation_class


@dataclass
class Calculation:
    operation_token: str
    a: float
    b: float
    result: float | None = None
    error: str | None = None

    def perform(self) -> float:
        OpClass = get_operation_class(self.operation_token)
        if not OpClass:
            raise ValueError(f"Invalid operation: '{self.operation_token}'")

        op = OpClass()
        try:
            self.result = op.execute(self.a, self.b)
            return self.result
        except Exception as e:
            self.error = str(e)
            raise


class CalculationFactory:
    @staticmethod
    def create(operation_token: str, a: Any, b: Any) -> Calculation:
        if not operation_token or str(operation_token).strip() == "":
            raise ValueError("Operation must be provided")

        if isinstance(a, str) and a.strip() == "":
            raise ValueError("First operand is empty")
        if isinstance(b, str) and b.strip() == "":
            raise ValueError("Second operand is empty")

        try:
            fa = float(a)
            fb = float(b)
        except Exception as e:
            raise ValueError(f"Operands must be numbers: {e}")

        if not get_operation_class(operation_token):
            raise ValueError(f"Invalid operation: '{operation_token}'")

        return Calculation(operation_token, fa, fb)
