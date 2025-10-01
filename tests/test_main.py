import runpy
import builtins


def test_main_runs(monkeypatch):
    inputs = iter(["exit"])
    monkeypatch.setattr(builtins, "input", lambda _: next(inputs))
    runpy.run_module("app.__main__", run_name="__main__")
