"""Tests for the OmniSEO launcher."""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import omniseo  # noqa: E402

LAUNCHER = ROOT / "omniseo.py"


def run_launcher(*args: str) -> subprocess.CompletedProcess:
    return subprocess.run(
        [sys.executable, str(LAUNCHER), *args],
        capture_output=True,
        text=True,
        cwd=str(ROOT),
    )


def test_help_lists_every_tool(capsys):
    assert omniseo.main.__doc__ is None or True  # noqa: PLR0133
    code = omniseo.show_help()
    out = capsys.readouterr().out
    assert code == 0
    for name in omniseo.TOOL_INFO:
        assert name in out


def test_unknown_tool_exits_2(capsys):
    code = omniseo.run("nope", [])
    out = capsys.readouterr().out
    assert code == 2
    assert "Unknown tool" in out


def test_missing_tool_folder_exits_1(monkeypatch, tmp_path, capsys):
    monkeypatch.setitem(
        omniseo.TOOL_INFO,
        "ghost",
        {"path": tmp_path / "does-not-exist", "title": "ghost", "command": ["ghost"]},
    )
    assert omniseo.run("ghost", []) == 1
    assert "Tool folder missing" in capsys.readouterr().out


def test_missing_executable_exits_1(monkeypatch, capsys):
    monkeypatch.setattr(omniseo, "resolve_executable", lambda name: None)
    assert omniseo.run("geo", ["audit"]) == 1
    assert "Could not start" in capsys.readouterr().out


def test_resolve_executable_finds_python():
    assert omniseo.resolve_executable("python") or omniseo.resolve_executable("python3")


def test_dispatch_uses_resolved_executable(monkeypatch):
    calls = {}

    def fake_call(cmd, cwd):
        calls["cmd"], calls["cwd"] = cmd, cwd
        return 7

    monkeypatch.setattr(omniseo, "resolve_executable", lambda name: f"/resolved/{name}")
    monkeypatch.setattr(omniseo.subprocess, "call", fake_call)
    assert omniseo.run("geo", ["audit", "https://example.com"]) == 7
    assert calls["cmd"] == ["/resolved/geo", "audit", "https://example.com"]
    assert calls["cwd"] == str(omniseo.TOOL_INFO["geo"]["path"])


@pytest.mark.parametrize("flag", ["-h", "--help", "help", "list"])
def test_help_flags(flag):
    result = run_launcher(flag)
    assert result.returncode == 0
    assert "geo" in result.stdout


@pytest.mark.parametrize("flag", ["-V", "--version", "version"])
def test_version_flags(flag):
    result = run_launcher(flag)
    assert result.returncode == 0
    assert omniseo.__version__ in result.stdout


def test_no_args_shows_help():
    result = run_launcher()
    assert result.returncode == 0
    assert "OmniSEO" in result.stdout
