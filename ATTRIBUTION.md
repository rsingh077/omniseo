# Attribution

OmniSEO bundles three MIT-licensed open-source SEO projects into a single monorepo. Each tool remains the work of its original authors and keeps its own copyright notice and license. The complete MIT license text for each upstream project is preserved in [`licenses/`](./licenses/).

The MIT License permits use, modification, and redistribution of this software, provided the original copyright notice and permission notice are included with all copies or substantial portions.

## geo-optimizer-skill (GEO Optimizer)

- **Upstream:** https://github.com/Auriti-Labs/geo-optimizer-skill
- **Copyright holder:** Juan Camilo Auriti (Auriti Labs)
- **License:** MIT, 2026
- **Location:** `tools/geo-optimizer-skill/`

A Generative Engine Optimization (GEO) and Answer Engine Optimization (AEO) toolkit. It audits how ready a website is for AI answer engines such as ChatGPT, Perplexity, Gemini, Claude, and Google AI Overviews by checking crawler access, structured data, content, and discovery signals, then scores the site and suggests fixes. It is usable as a CLI, a Python library, an MCP server, and a GitHub Action.

## open-seo (OpenSEO)

- **Upstream:** https://github.com/every-app/open-seo
- **Copyright holder:** Ben Senescu
- **License:** MIT, 2026
- **Location:** `tools/open-seo/`

An open-source alternative to commercial SEO suites like Semrush and Ahrefs. It brings keyword research, rank tracking, competitor and backlink insights, site audits, and AI visibility into one tool, and exposes an MCP server and agent skills so AI assistants can work with the same SEO data.

## mcp-gsc

- **Upstream:** https://github.com/AminForou/mcp-gsc
- **Copyright holder:** Amin Foroutan
- **License:** MIT, 2025
- **Location:** `tools/mcp-gsc/`

A Model Context Protocol (MCP) server that connects Google Search Console to AI assistants. It lets an assistant query search analytics and performance data, inspect URLs for indexing problems, and review or manage properties and sitemaps in natural language, and works with any MCP-compatible client.

## Notes

Each project is kept in its own directory under `tools/`, alongside its original `LICENSE` and `README`. A copy of every upstream license is also kept in [`licenses/`](./licenses/). OmniSEO's own CLI entry point is `omniseo.py` at the repository root.
