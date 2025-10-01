import pytest
from app.operation.operations import Add, Subtract, Multiply, Divide


@pytest.mark.parametrize("a,b,expected", [
    (1, 2, 3),
    (0, 0, 0),
    (-1, -2, -3),
    (1.5, 2.5, 4.0)
])
def test_add(a, b, expected):
    assert Add().execute(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [
    (5, 3, 2),
    (0, 0, 0),
    (-1, -2, 1),
    (2.5, 1.5, 1.0)
])
def test_subtract(a, b, expected):
    assert Subtract().execute(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [
    (2, 3, 6),
    (0, 5, 0),
    (-2, -3, 6),
    (1.5, 2, 3.0)
])
def test_multiply(a, b, expected):
    assert Multiply().execute(a, b) == expected


@pytest.mark.parametrize("a,b,expected", [
    (6, 3, 2),
    (-6, -3, 2),
    (5, 2, 2.5),
])
def test_divide(a, b, expected):
    assert Divide().execute(a, b) == expected


def test_divide_by_zero():
    with pytest.raises(ZeroDivisionError):
        Divide().execute(5, 0)

def test_calculator_perform_exception(monkeypatch, capsys):
    """Force an error in calc.perform() inside calculator() to cover cli.py line 76."""
    from app.calculation.calculation import Calculation

    def faulty_perform(self):
        raise RuntimeError("Forced perform error")

    monkeypatch.setattr(Calculation, "perform", faulty_perform)

    inputs = iter(["add", "1", "2", "history", "exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))

    from app.calculator.cli import calculator
    calculator()

    output = capsys.readouterr().out
    assert "Error: Forced perform error" in output
    assert "ERROR: Forced perform error" in output
