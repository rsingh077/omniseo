# Contributing to OmniSEO

Thanks for wanting to help. OmniSEO is a bundle: three upstream tools under
`tools/` plus the launcher, skill and plugin layer that OmniSEO owns.

## What belongs where

- **Upstream tool bugs** (a GEO score that looks wrong, a GSC query that fails,
  an OpenSEO UI issue) belong in the upstream repositories, not here:
  - https://github.com/Auriti-Labs/geo-optimizer-skill
  - https://github.com/every-app/open-seo
  - https://github.com/AminForou/mcp-gsc
- **OmniSEO-layer changes** go here: `omniseo.py`, `SKILL.md`, `AGENTS.md`,
  `plugins/omniseo/`, `_system/scripts/`, docs and tests.

## Development setup

You need Python 3.10+ (3.11+ for the GSC server). Node + pnpm only if you work
on the OpenSEO parts.

```powershell
git clone https://github.com/rsingh077/omniseo.git
cd omniseo
pip install pytest
```

## Before you open a PR

Run the same checks CI runs:

```powershell
python _system/scripts/check_manifests.py
python -m pytest tests
python omniseo.py
```

All three must pass.

## Pull requests

- Keep each PR small and about one thing.
- Use Conventional Commit style titles (`fix(launcher): ...`, `docs: ...`).
- Add or update tests when you change `omniseo.py`.
- If you edit `SKILL.md`, update the copy in `plugins/omniseo/skills/omniseo/`
  too (CI checks they match).
- Don't modify files under `tools/` by hand; they are re-synced from upstream
  by `update.sh`.

## Code of conduct

By taking part you agree to follow the [Code of Conduct](CODE_OF_CONDUCT.md).
