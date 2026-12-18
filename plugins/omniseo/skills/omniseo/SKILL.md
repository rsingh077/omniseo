---
name: omniseo
description: All-in-one SEO toolkit that bundles GEO Optimizer, OpenSEO and a Google Search Console MCP server. Use when the user wants to audit a site's SEO or AI answer-engine readiness, check if ChatGPT/Perplexity/Claude/Gemini can crawl and cite a page, fix robots.txt for AI crawlers, generate llms.txt or JSON-LD schema, do keyword research, inspect Search Console data (queries, pages, indexing, cannibalization), or get an SEO weekly report. Make sure to use this skill whenever the user mentions SEO, GEO, AEO, AI visibility, Search Console, or asks why a site isn't ranking or being cited by AI.
---

# OmniSEO

One toolkit for traditional SEO and AI search visibility (GEO/AEO). You do not
have to write the analysis from scratch: three production tools are bundled
under `tools/`, each documented in its own folder. Route the request to the
right tool, run it, then interpret the output for the user.

## Route the request

| The user wants... | Use | How |
|---|---|---|
| Audit a site for AI search readiness, score 0-100, fix robots.txt / llms.txt / schema | **GEO Optimizer** | `python omniseo.py geo <url>` (or `geo audit <url>` if installed) |
| Keyword research, rank tracking, backlinks, site audit, competitor analysis | **OpenSEO** | See `tools/open-seo/README.md`; skills in `tools/open-seo/plugins/openseo/skills/` |
| Real Search Console data: queries, pages, CTR, indexing, cannibalization, weekly report | **GSC MCP** | See `tools/mcp-gsc/skills/<name>/SKILL.md` and its MCP tools |

If the request spans more than one (e.g. "audit my site and show what search
console says"), run them in sequence: GEO audit first, then GSC data, then a
short combined report.

## Setup check

Run `python omniseo.py` to see the bundled tools. If a tool is not installed
yet, the launcher tells you and `README.md` has the install command for each.
Don't install dependencies without asking the user first.

## Reading the results

- GEO Optimizer prints a 0-100 score per category with concrete fixes. Lead
  with the score and the top 3 fixes, not the whole dump.
- GSC data is raw Search Console numbers. Always name the date range and the
  property they came from, and separate "what the data says" from "what I
  think it means".
- OpenSEO output follows its own skills; cite which skill produced a number.

## Rules

- Never present generated or estimated numbers as Search Console data. If a
  tool fails or has no credentials, say so and offer the manual alternative.
- Keep credentials out of the transcript: GSC OAuth files live where the
  mcp-gsc README says, never inline them in commands you print.
- One project per user request: don't mix two domains' data in one report
  unless the user asked for a comparison.
