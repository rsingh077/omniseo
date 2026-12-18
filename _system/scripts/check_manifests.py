#!/usr/bin/env python3
"""Validate OmniSEO's own manifests: JSON files, plugin manifests, skill frontmatter."""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
errors: list[str] = []

# 1. Every JSON manifest parses.
for path in sorted(ROOT.rglob("*.json")):
    if "tools" in path.relative_to(ROOT).parts or "node_modules" in path.parts:
        continue
    try:
        json.loads(path.read_text(encoding="utf-8"))
    except json.JSONDecodeError as exc:
        errors.append(f"{path.relative_to(ROOT)}: invalid JSON ({exc})")

# 2. Each host manifest exists and agrees on name/version.
hosts = [".claude-plugin", ".codex-plugin", ".cursor-plugin"]
versions = {}
for host in hosts:
    manifest = ROOT / "plugins" / "omniseo" / host / "plugin.json"
    if not manifest.is_file():
        errors.append(f"missing {manifest.relative_to(ROOT)}")
        continue
    data = json.loads(manifest.read_text(encoding="utf-8"))
    for key in ("name", "version", "description"):
        if not data.get(key):
            errors.append(f"{manifest.relative_to(ROOT)}: missing {key!r}")
    versions[host] = data.get("version")
if len(set(versions.values())) > 1:
    errors.append(f"plugin versions disagree across hosts: {versions}")

# 3. Every SKILL.md has name + description frontmatter.
for skill in [ROOT / "SKILL.md", *ROOT.glob("plugins/omniseo/skills/*/SKILL.md")]:
    text = skill.read_text(encoding="utf-8")
    match = re.match(r"---\n(.*?)\n---\n", text, re.S)
    if not match:
        errors.append(f"{skill.relative_to(ROOT)}: missing frontmatter")
        continue
    keys = {line.split(":", 1)[0].strip() for line in match.group(1).splitlines() if ":" in line}
    for key in ("name", "description"):
        if key not in keys:
            errors.append(f"{skill.relative_to(ROOT)}: frontmatter missing {key!r}")

if errors:
    print("Manifest check failed:")
    for err in errors:
        print(f"  - {err}")
    sys.exit(1)
print("All manifests OK.")
