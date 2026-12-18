# Changelog

All notable changes to OmniSEO are documented here.
Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), versioning: SemVer.

## [Unreleased]

### Added
- Cross-tool skill (`SKILL.md`), `AGENTS.md` and a multi-host plugin under `plugins/omniseo/` (Claude, Codex, Cursor).
- `update.sh` and a weekly **Sync upstream** workflow that opens a PR when the bundled tools change.
- CI job that validates manifests, runs launcher tests and smoke-tests the launcher.
- Community files: CONTRIBUTING, CODE_OF_CONDUCT, SECURITY, issue and PR templates, dependabot, CODEOWNERS.
- Launcher tests (`tests/test_omniseo.py`) and `--version`.

### Fixed
- Launcher now resolves executables with `shutil.which`, so `python omniseo.py seo` works on Windows where `pnpm` is a `.cmd` shim.

## [0.1.0] - 2026-12-18
### Added
- Initial bundle: GEO Optimizer, OpenSEO and GSC MCP server under `tools/`, with `omniseo.py`, README, logo, LICENSE and upstream attribution.
