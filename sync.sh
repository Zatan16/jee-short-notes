#!/usr/bin/env bash
# Build every chapter, move the PDFs into pdfs/, then commit and push.
set -euo pipefail
cd "$(dirname "$0")"

# Chemistry sources live in chemistry/; built PDFs go to pdfs/chemistry/.
for f in "Group 13" "Group 14" "Group 15" "Group 16" "Group 17" "Group 18" "d-Block" "f-Block" "Qualitative Analysis"; do
  echo "== chemistry/$f"
  (
    cd chemistry
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
    mv -f "$f - Short Notes.pdf" ../pdfs/chemistry/
  )
done

# Physics sources live in physics/; built PDFs go to pdfs/physics/.
for f in "Dual Nature" "Atoms" "Nuclei"; do
  echo "== physics/$f"
  (
    cd physics
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" >/dev/null
    mv -f "$f - Short Notes.pdf" ../pdfs/physics/
  )
done

git add -A
if git diff --cached --quiet; then
  echo "nothing to commit"
else
  git commit -m "Update notes ($(date +%Y-%m-%d\ %H:%M))"
fi
git push
