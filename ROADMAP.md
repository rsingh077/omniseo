# Roadmap

The direction: OmniSEO is the local-first SEO + AI-visibility workbench for
agent CLIs, covering the loop **Audit -> Track -> Verify -> Fix**.

## Now (done)

- [x] Bundle GEO Optimizer, OpenSEO and GSC MCP under `tools/`
- [x] Unified launcher with Windows-safe executable resolution
- [x] Cross-tool skill and multi-host plugin (Claude, Codex, Cursor)
- [x] Upstream sync workflow, CI with launcher tests, community files

## Next

- [ ] Split the skill into focused `geo-audit`, `gsc-analyst` and `seo-research` skills
- [ ] Installer that drops the skill into the right folder per agent
- [ ] Docs site (MkDocs Material on GitHub Pages)
- [ ] `tools.lock.json` recording the upstream commit of each bundled snapshot
- [ ] Expose the GEO Optimizer as an MCP server (not just a CLI)

## Later

- [ ] A combined "SEO report" skill: GEO audit + GSC data merged into one report
- [ ] `--json` output mode for automation
- [ ] PyPI release (`pip install omniseo`)
- [ ] Listings on MCP directories and awesome-seo lists

Have an idea? Open a feature request.
