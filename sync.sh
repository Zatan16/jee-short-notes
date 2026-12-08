#!/usr/bin/env bash
# Build every chapter, then commit and push the result.
set -euo pipefail
cd "$(dirname "$0")"

for f in "Group 1"[3-6]" - Short Notes"; do
  echo "== $f"
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex" >/dev/null
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex" >/dev/null
done

for f in "Dual Nature" "Atoms" "Nuclei"; do
  echo "== physics/$f"
  (
    cd physics
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
  )
done

git add -A
if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git commit -m "Update notes ($(date +%Y-%m-%d\ %H:%M))"
fi
git push
