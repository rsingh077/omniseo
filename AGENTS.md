# OmniSEO

All-in-one SEO toolkit: GEO Optimizer (AI answer-engine audits), OpenSEO
(keyword research, rank tracking, site audits) and a Google Search Console MCP
server, bundled under `tools/` with a unified launcher.

## Layout

- `omniseo.py` - launcher: `python omniseo.py geo|gsc|seo [args...]`
- `tools/geo-optimizer-skill/` - GEO/AEO audit CLI (Python, `geo` command)
- `tools/open-seo/` - OpenSEO app + agent plugin skills (TypeScript, pnpm)
- `tools/mcp-gsc/` - Search Console MCP server (Python, `mcp-gsc` command)
- `SKILL.md` - the OmniSEO skill for agent CLIs that support skills
- `plugins/omniseo/` - multi-host plugin (Claude, Codex, Cursor manifests)
- `licenses/`, `ATTRIBUTION.md` - upstream MIT licenses and credits

## Conventions

- Keep each bundled tool's upstream code unchanged; put OmniSEO-specific work
  in the launcher, `SKILL.md`, `plugins/`, or new top-level docs.
- Never mix two domains' data in one report unless the user asks for a
  comparison.
- Never present estimated numbers as Search Console data.
- Python 3.10+ for GEO, 3.11+ for the GSC server, Node + pnpm for OpenSEO.
