# OmniSEO plugin

Installable plugin for the OmniSEO toolkit.

- **Claude Code**: `/plugin marketplace add rsingh077/omniseo` then install `omniseo`
- **Codex CLI**: `/plugins` and install from the omniseo marketplace
- **Cursor**: add the repository as a plugin marketplace from `.cursor-plugin/marketplace.json`
- **Any agent**: copy `skills/omniseo/` into your agent's skills folder, or
  point it at the `.mcp.json` / `mcp.json` servers

The skill routes SEO work to the bundled tools: GEO Optimizer (AI
answer-engine audits), OpenSEO (keyword research, rank tracking, site audits)
and the Google Search Console MCP server. The MCP server needs Google OAuth
credentials - see `tools/mcp-gsc/README.md` in the OmniSEO repository.
