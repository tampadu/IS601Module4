import pytest
from app.calculation.calculation import CalculationFactory


@pytest.mark.parametrize("operation,a,b,expected", [
    ("add", 2, 3, 5),
    ("subtract", 5, 2, 3),
    ("multiply", 4, 5, 20),
    ("divide", 10, 2, 5)
])
def test_calculation_operations(operation, a, b, expected):
    calc = CalculationFactory.create(operation, a, b)
    assert calc.perform() == expected


def test_divide_by_zero():
    calc = CalculationFactory.create("divide", 5, 0)
    with pytest.raises(ZeroDivisionError):
        calc.perform()


def test_invalid_operation():
    with pytest.raises(ValueError):
        CalculationFactory.create("modulus", 5, 3)


def test_empty_operation_token():
    with pytest.raises(ValueError):
        CalculationFactory.create("", 5, 3)


def test_empty_operands():
    with pytest.raises(ValueError):
        CalculationFactory.create("add", "", 3)
    with pytest.raises(ValueError):
        CalculationFactory.create("add", 5, "")


def test_non_numeric_operands():
    with pytest.raises(ValueError):
        CalculationFactory.create("add", "foo", 3)
    with pytest.raises(ValueError):
        CalculationFactory.create("add", 5, "bar")


def test_factory_with_symbols():
    assert CalculationFactory.create("+", 2, 3).perform() == 5
    assert CalculationFactory.create("-", 5, 2).perform() == 3
    assert CalculationFactory.create("*", 3, 4).perform() == 12
    assert CalculationFactory.create("/", 8, 2).perform() == 4


def test_generic_exception(monkeypatch):
    class FaultyOp:
        def execute(self, a, b):
            raise RuntimeError("Forced error")

    from app.operation.operations import _OPERATION_REGISTRY
    _OPERATION_REGISTRY["faulty"] = FaultyOp  # Inject faulty op for test

    calc = CalculationFactory.create("faulty", 1, 2)
    with pytest.raises(RuntimeError):
        calc.perform()


def test_unknown_operation():
    with pytest.raises(ValueError) as exc:
        calc = CalculationFactory.create("unknown", 1, 2)
        calc.perform()

    assert "Invalid operation" in str(exc.value)

def test_invalid_operation_perform():
    from app.calculation.calculation import Calculation
    calc = Calculation("invalid_op", 1, 2)
    import pytest
    with pytest.raises(ValueError, match="Invalid operation"):
        calc.perform()

def test_cli_perform_exception(monkeypatch, capsys):
    """Force an exception in perform() to cover cli.py line 76."""
    from app.calculation.calculation import Calculation

    def faulty_perform(self):
        raise RuntimeError("Forced perform error")

    # Monkeypatch perform to throw
    monkeypatch.setattr(Calculation, "perform", faulty_perform)

    # Inputs for the CLI loop
    inputs = iter(["add", "1", "2", "history", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    from app.calculator.cli import calculator
    calculator()

    output = capsys.readouterr().out
    assert "Error: Forced perform error" in output
    assert "ERROR: Forced perform error" in output
