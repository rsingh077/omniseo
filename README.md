<div align="center">

<img src="assets/omniseo-logo.jpg" alt="OmniSEO logo" width="180" />

# OmniSEO

**All-in-one SEO toolkit** - site audits, AI answer-engine optimization,
keyword research, rank tracking and Google Search Console data,
bundled in one repo with one launcher.

[GEO Optimizer](tools/geo-optimizer-skill) · [OpenSEO](tools/open-seo) · [GSC MCP](tools/mcp-gsc)

</div>

---

```
omniseo/
├── omniseo.py            # unified launcher
├── tools/
│   ├── geo-optimizer-skill/   # GEO / AEO audits for AI answer engines
│   ├── open-seo/             # keyword research, rank tracking, site audits
│   └── mcp-gsc/              # Google Search Console MCP server
├── licenses/             # upstream MIT license texts
└── ATTRIBUTION.md        # credits for the bundled projects
```

## What's inside

| Tool | What it does | Stack |
|------|--------------|-------|
| `geo` | Scores a site 0-100 on how ready it is for ChatGPT, Perplexity, Gemini, Claude and Google AI Overviews to crawl and cite it, then lists what to fix | Python |
| `seo` | Keyword research, rank tracking, backlinks, site audits, plus agent plugins | TypeScript / Vite |
| `gsc` | Connects Google Search Console to AI assistants over MCP | Python |

## Quick start

```powershell
git clone https://github.com/rsingh077/omniseo.git
cd omniseo
python omniseo.py            # list the tools
```

## Launcher

```powershell
python omniseo.py geo https://example.com   # GEO audit
python omniseo.py gsc        # start the Search Console MCP server
python omniseo.py seo        # start the OpenSEO web app
```

Each sub-command runs the bundled tool in its own folder, so the upstream CLIs
and their arguments work exactly as documented upstream.

## Setup

**GEO Optimizer** (Python 3.10+):

```powershell
pip install -e tools/geo-optimizer-skill
```

**Search Console MCP** (Python 3.11+, needs Google OAuth credentials):

```powershell
pip install -e tools/mcp-gsc
```

See [tools/mcp-gsc/README.md](tools/mcp-gsc/README.md) for the Google Cloud
credential setup.

**OpenSEO** (Node + pnpm):

```powershell
cd tools/open-seo
pnpm install
pnpm dev
```

See [tools/open-seo/README.md](tools/open-seo/README.md) for deployment and
configuration options.

## Use as a skill / plugin

The repo doubles as an agent skill and a multi-host plugin:

- **Any agent CLI** (Claude Code, Codex, Gemini CLI, Cursor, opencode...):
  copy [SKILL.md](SKILL.md) into your agent's skills folder, or `AGENTS.md`
  into a project root.
- **Claude Code**: `/plugin marketplace add rsingh077/omniseo`, then install `omniseo`
- **Codex CLI**: `/plugins` and install from the omniseo marketplace
- **MCP**: `.mcp.json` starts the Search Console server (`uvx mcp-search-console`)

## Licensing

All three bundled projects are MIT-licensed. Their original copyright notices
are kept in each `tools/<name>/LICENSE` file, with copies in `licenses/` and
credits in [ATTRIBUTION.md](ATTRIBUTION.md). OmniSEO bundles them as-is and
adds only the launcher and repository scaffolding.
