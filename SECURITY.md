# Security Policy

## Reporting a vulnerability

Please **do not open a public issue** for security problems. Report them
privately through GitHub's
[private vulnerability reporting](https://github.com/rsingh077/omniseo/security/advisories/new)
or by email to **rsingh077@users.noreply.github.com**.

Include what you did, what happened, and the affected file or command. I aim to
reply within a week.

## Scope

OmniSEO's own code is `omniseo.py`, the skill and plugin manifests, and the
scripts in `_system/`. The tools under `tools/` are unmodified upstream code:
report vulnerabilities in them to their upstream projects (links in
[ATTRIBUTION.md](ATTRIBUTION.md)), though I am happy to help route them.

## Credentials

The GSC MCP server needs Google OAuth credentials. Keep them outside this repo
(e.g. in the location the mcp-gsc README describes). Never commit
`credentials.json`, `token.json`, `.env` files or client secrets; `.gitignore`
already excludes the common names.
