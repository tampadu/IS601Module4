import builtins
import pytest
from app.calculator import cli
from app.calculator.cli import calculator
import subprocess
import sys

def run_cli_with_inputs(monkeypatch, inputs):
    """Helper to simulate user input for cli.calculator()."""
    it = iter(inputs)
    monkeypatch.setattr(builtins, "input", lambda _: next(it))
    cli.calculator()


def test_help_command(monkeypatch, capsys):
    inputs = ["help", "exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "Calculator Help:" in output
    assert "Available operations:" in output


def test_history_empty(monkeypatch, capsys):
    inputs = ["history", "exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "No calculations yet." in output


def test_history_after_calculation(monkeypatch, capsys):
    inputs = ["add", "1", "2", "history", "exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "add 1.0 2.0 = 3.0" in output


def test_exit_command(monkeypatch, capsys):
    inputs = ["exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "Goodbye!" in output


def test_invalid_operation(monkeypatch, capsys):
    inputs = ["foo", "exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "Invalid operation" in output


def test_divide_by_zero_error(monkeypatch, capsys):
    inputs = ["divide", "5", "0", "history", "exit"]
    run_cli_with_inputs(monkeypatch, inputs)
    output = capsys.readouterr().out
    assert "Error: Cannot divide by zero" in output
    assert "ERROR: Cannot divide by zero" in output


def test_cli_help_command(monkeypatch, capsys):
    inputs = iter(["help", "quit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    calculator()
    output = capsys.readouterr().out
    assert "Calculator Help:" in output


def test_cli_history_command(monkeypatch, capsys):
    inputs = iter(["add", "1", "2", "history", "quit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    calculator()
    output = capsys.readouterr().out
    assert "add 1.0 2.0 = 3.0" in output


def test_cli_exit_command(monkeypatch, capsys):
    inputs = iter(["exit"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    calculator()
    output = capsys.readouterr().out
    assert "Goodbye!" in output

def test_get_number_invalid_then_valid(monkeypatch, capsys):
    inputs = iter(["foo", "42"])
    monkeypatch.setattr("builtins.input", lambda _: next(inputs))
    from app.calculator.cli import get_number
    result = get_number("Enter a number: ")
    output = capsys.readouterr().out
    assert "Invalid input" in output
    assert result == 42.0

def test_main_block_execution(monkeypatch, capsys):
    """Test the main block execution to cover line 79."""
    import importlib.util
    import sys
    import os
    
    monkeypatch.setattr('builtins.input', lambda _: 'exit')
    
    cli_path = os.path.join(os.path.dirname(__file__), '..', 'app', 'calculator', 'cli.py')
    cli_path = os.path.abspath(cli_path)
    
    spec = importlib.util.spec_from_file_location("__main__", cli_path)
    module = importlib.util.module_from_spec(spec)
    
    spec.loader.exec_module(module)
    
    output = capsys.readouterr().out
    assert "Welcome to the IS601 Command Line Calculator!" in output
    assert "Goodbye!" in output