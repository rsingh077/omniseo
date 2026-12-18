#!/usr/bin/env bash
# Sync the bundled tools under tools/ with their upstream repositories.
# Run from anywhere:   bash update.sh
# Then review with:    git status && git diff --stat
set -euo pipefail
cd "$(dirname "$0")"

UPSTREAM=(
  "geo-optimizer-skill https://github.com/Auriti-Labs/geo-optimizer-skill"
  "open-seo https://github.com/every-app/open-seo"
  "mcp-gsc https://github.com/AminForou/mcp-gsc"
)

for entry in "${UPSTREAM[@]}"; do
  name="${entry%% *}"
  url="${entry#* }"
  tmp="$(mktemp -d)"
  echo "==> syncing $name from $url"
  git clone --depth 1 --quiet "$url" "$tmp/repo"
  rm -rf "tools/$name"
  mkdir -p "tools/$name"
  (cd "$tmp/repo" && git archive HEAD) | tar -x -C "tools/$name"
  rm -rf "$tmp"
done

echo
if git diff --quiet -- tools && [ -z "$(git ls-files -o --exclude-standard -- tools)" ]; then
  echo "All bundled tools are already up to date."
else
  echo "Bundled tools changed - review with: git status && git diff --stat"
fi
