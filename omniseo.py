#!/usr/bin/env python3
"""OmniSEO - one command for the bundled SEO, GEO and Search Console tools.

Usage:
    python omniseo.py              # list the bundled tools
    python omniseo.py geo ...      # GEO Optimizer  (audit, score, fix)
    python omniseo.py gsc         # Google Search Console MCP server
    python omniseo.py seo         # OpenSEO web app

The three tools live under tools/ and keep their own upstream code and
licenses. This launcher only dispatches into them.
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

__version__ = "0.1.0"

ROOT = Path(__file__).resolve().parent
TOOLS = ROOT / "tools"

TOOL_INFO = {
    "geo": {
        "path": TOOLS / "geo-optimizer-skill",
        "title": "GEO Optimizer - audit how ready a site is for AI answer engines",
        "command": ["geo"],
    },
    "gsc": {
        "path": TOOLS / "mcp-gsc",
        "title": "Google Search Console MCP server for AI assistants",
        "command": ["mcp-gsc"],
    },
    "seo": {
        "path": TOOLS / "open-seo",
        "title": "OpenSEO - keyword research, rank tracking and site audits",
        "command": ["pnpm", "dev"],
    },
}


def resolve_executable(name: str) -> str | None:
    """Find the real executable for a command.

    On Windows many CLIs (pnpm, npm, uvx...) are .cmd/.bat shims, and
    subprocess cannot start them by bare name. shutil.which applies PATHEXT,
    so it finds pnpm.cmd where a plain subprocess call would fail.
    """
    return shutil.which(name)


def show_help() -> int:
    print(f"OmniSEO {__version__} - bundled SEO, GEO and Search Console tools\n")
    print("  python omniseo.py <tool> [args...]\n")
    for name, info in TOOL_INFO.items():
        print(f"  {name:<5} {info['title']}")
        print(f"        runs in tools/{info['path'].name}")
    print("\nSetup: see README.md for installing each tool's dependencies.")
    return 0


def run(tool: str, extra: list[str]) -> int:
    info = TOOL_INFO.get(tool)
    if info is None:
        print(f"Unknown tool: {tool!r}\n")
        show_help()
        return 2
    workdir: Path = info["path"]
    if not workdir.is_dir():
        print(f"Tool folder missing: {workdir}")
        return 1
    cmd = list(info["command"]) + extra
    exe = resolve_executable(cmd[0])
    if exe is None:
        print(
            f"\nCould not start {cmd[0]!r} - is it installed and on PATH?\n"
            "See README.md for setup instructions."
        )
        return 1
    cmd[0] = exe
    print(f"-> {' '.join(cmd)}   (in {workdir})")
    return subprocess.call(cmd, cwd=str(workdir))


def main() -> int:
    args = sys.argv[1:]
    if not args or args[0] in {"-h", "--help", "help", "list"}:
        return show_help()
    if args[0] in {"-V", "--version", "version"}:
        print(f"omniseo {__version__}")
        return 0
    return run(args[0], args[1:])


if __name__ == "__main__":
    sys.exit(main())
