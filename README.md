<div align="center">

<img src="assets/omniseo-logo.jpg" alt="OmniSEO logo" width="180" />

# OmniSEO

[![M8ven Score](https://m8ven.ai/badge/mcp/rsingh077-omniseo-gk3zda?v=2997a18faef15cfc2f92d48d094b566c)](https://m8ven.ai/mcp/rsingh077-omniseo-gk3zda?s=readme)

**Rank on Google. Get cited by ChatGPT. Prove it with your own Search Console data.**

The local-first SEO + AI-visibility toolkit that runs inside your agent.

[GEO Optimizer](tools/geo-optimizer-skill) · [OpenSEO](tools/open-seo) · [GSC MCP](tools/mcp-gsc)

[![CI](https://github.com/rsingh077/omniseo/actions/workflows/ci.yml/badge.svg)](https://github.com/rsingh077/omniseo/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Sync upstream](https://github.com/rsingh077/omniseo/actions/workflows/sync-upstream.yml/badge.svg)](https://github.com/rsingh077/omniseo/actions/workflows/sync-upstream.yml)
[![Use as skill](https://img.shields.io/badge/agent%20skill-SKILL.md-blue)](#use-as-a-skill--plugin)
[![Works with](https://img.shields.io/badge/works%20with-Claude%20Code%20%7C%20Codex%20%7C%20Cursor%20%7C%20Gemini%20CLI%20%7C%20opencode-purple)](#use-as-a-skill--plugin)

</div>

---

Most SEO and AI-visibility tools watch one stage of the problem. OmniSEO
bundles a tool for each stage into one local, MIT-licensed workbench:

| Stage | Question | Tool |
|-------|----------|------|
| **Audit** | Can AI crawlers reach, parse and cite my site? | GEO Optimizer |
| **Track** | What am I ranking for, and who competes with me? | OpenSEO |
| **Verify** | What does Google *actually* send me? | GSC MCP |
| **Fix** | What do I change first? | GEO Optimizer (`geo fix`) |

Because it runs on your machine with your own credentials, the numbers are
measured, not estimated: real Search Console clicks, impressions and CTR,
not sampled guesses. Your client data never leaves your laptop.

## Quick start

Requirements: Python 3.10+ (3.11+ for the GSC server), Node + pnpm for OpenSEO.

```powershell
git clone https://github.com/rsingh077/omniseo.git
cd omniseo
python omniseo.py
```

You should see:

```
OmniSEO 0.1.0 - bundled SEO, GEO and Search Console tools

  python omniseo.py <tool> [args...]

  geo   GEO Optimizer - audit how ready a site is for AI answer engines
        runs in tools/geo-optimizer-skill
  gsc   Google Search Console MCP server for AI assistants
        runs in tools/mcp-gsc
  seo   OpenSEO - keyword research, rank tracking and site audits
        runs in tools/open-seo

Setup: see README.md for installing each tool's dependencies.
```

First real win, a GEO audit of any site (needs `pip install -e tools/geo-optimizer-skill`):

```powershell
python omniseo.py geo audit --url https://example.com
```

That prints a 0-100 score across categories with prioritized fixes: AI crawler
rules in `robots.txt`, `llms.txt`, JSON-LD schema, meta tags and content
citability. `geo fix --url ...` previews the fixes (robots.txt for 27 AI bots,
`llms.txt`, schema, discovery endpoints) and writes them only with `--apply`.

<img src="tools/geo-optimizer-skill/assets/tui-audit.svg" alt="Example GEO audit output" width="720" />

## What's inside

| Command | Tool | What it does |
|---------|------|--------------|
| `geo` | [GEO Optimizer](tools/geo-optimizer-skill) | Scores a site 0-100 for AI answer-engine readiness (ChatGPT, Perplexity, Gemini, Claude, Google AI Overviews), generates `llms.txt` and AI-crawler `robots.txt` rules, JSON-LD schema, historical tracking with regression detection |
| `seo` | [OpenSEO](tools/open-seo) | Keyword research, rank tracking, backlinks, competitor analysis, site audits, plus its own agent plugin skills |
| `gsc` | [GSC MCP](tools/mcp-gsc) | Google Search Console data for AI assistants over MCP: queries, pages, CTR, indexing, cannibalization, AI performance |

Each bundled tool is unmodified upstream code with its own MIT license.

### Why tools, not just prompts

Most "SEO skills" are prompt packs: they ask the model to imagine an audit.
OmniSEO's skill calls real binaries that fetch the page, parse the markup and
compute the score the same way every time. The same input gives the same
number, and you can read the code that produced it.

## Use as a skill / plugin

The repo doubles as an agent skill and a multi-host plugin:

- **Any agent CLI** (Claude Code, Codex, Gemini CLI, Cursor, opencode...):
  copy [SKILL.md](SKILL.md) into your agent's skills folder, or `AGENTS.md`
  into a project root.
- **Claude Code**: `/plugin marketplace add rsingh077/omniseo`, then install `omniseo`
- **Codex CLI**: `/plugins` and install from the omniseo marketplace
- **MCP**: `.mcp.json` starts the Search Console server (`uvx mcp-search-console`)

## Setup per tool

**GEO Optimizer** (Python 3.10+):

```powershell
pip install -e tools/geo-optimizer-skill
```

**Search Console MCP** (Python 3.11+, needs Google OAuth credentials):

```powershell
pip install -e tools/mcp-gsc
```

See [tools/mcp-gsc/README.md](tools/mcp-gsc/README.md) for the Google Cloud
credential setup, and keep those files out of the repo.

**OpenSEO** (Node + pnpm):

```powershell
cd tools/open-seo
pnpm install
pnpm dev
```

See [tools/open-seo/README.md](tools/open-seo/README.md) for deployment and
configuration options.

## Why local

- **Privacy**: Search Console and client data stay on your machine.
- **No seat pricing**: free and MIT-licensed; bring your own keys where a tool needs them.
- **Forkable**: every score and rule is open source.

## Layout

```
omniseo/
├── omniseo.py                  # unified launcher
├── SKILL.md, AGENTS.md          # agent skill + repo instructions
├── plugins/omniseo/            # multi-host plugin (Claude, Codex, Cursor)
├── tools/
│   ├── geo-optimizer-skill/    # Audit + Fix
│   ├── open-seo/               # Track
│   └── mcp-gsc/                # Verify
├── tests/                      # launcher tests (pytest)
├── _system/scripts/            # repo checks
├── licenses/                   # upstream MIT license texts
├── ATTRIBUTION.md              # credits for the bundled projects
└── update.sh                   # re-sync tools/ from upstream
```

## Keeping the tools up to date

```powershell
bash update.sh
```

The **Sync upstream** GitHub Action also runs every Monday and opens a pull
request when anything changed upstream.

## Contributing

Issues and pull requests are welcome. See [CONTRIBUTING.md](CONTRIBUTING.md).
This project follows the [Contributor Covenant](CODE_OF_CONDUCT.md); report
security issues privately per [SECURITY.md](SECURITY.md).

## Built with

This repository was assembled and documented with the help of **Claude Code**.
Credit also goes to the upstream projects and their authors, listed in
[ATTRIBUTION.md](ATTRIBUTION.md).

## Licensing

All three bundled projects are MIT-licensed. Their original copyright notices
are kept in each `tools/<name>/LICENSE` file, with copies in `licenses/` and
credits in [ATTRIBUTION.md](ATTRIBUTION.md). OmniSEO bundles them as-is and
adds the launcher, skill and repository scaffolding.
