# JEE Main Short Notes — Chemistry & Physics

Dense, colour-coded revision sheets built strictly from NCERT, in the style of
handwritten short notes: trend graphs, structure galleries, formula tables and
one-line recall boxes instead of text walls.

## Chemistry — p-block

| Chapter | File | Pages |
|---|---|---|
| Group 13 — The Boron Family | `Group 13 - Short Notes.tex` | 4 |
| Group 14 — The Carbon Family | `Group 14 - Short Notes.tex` | 5 |
| Group 15 — The Nitrogen Family | `Group 15 - Short Notes.tex` | 6 |
| Group 16 — The Oxygen Family | `Group 16 - Short Notes.tex` | 6 |

Each chemistry chapter: concept pages → "structures you must be able to draw"
gallery → definitions / self-check / compound index.

## Physics — modern physics

| Chapter | File | Pages |
|---|---|---|
| Dual Nature of Radiation and Matter | `physics/Dual Nature - Short Notes.tex` | 2 |
| Atoms | `physics/Atoms - Short Notes.tex` | 2 |
| Nuclei | `physics/Nuclei - Short Notes.tex` | 2 |

Two sides per chapter: formulas, key theory, shape-only graphs and compact
tables. The shared layout lives in `physics/physics-style.tex`.

## Build

Requires `lualatex` (TeX Live with `mhchem`, `tcolorbox`, `tikz`, `multicol`).
Run each file twice: the second pass resolves the `LastPage` reference in the
footer.

```sh
for f in "Group 1"[3-6]" - Short Notes"; do
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex"
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex"
done

for f in "Dual Nature" "Atoms" "Nuclei"; do
  ( cd physics
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex"
    lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex" )
done
```

`./sync.sh` builds everything, commits, and pushes.

## Structure galleries

The "structures you must be able to draw" pages are generated, not hand-edited.
From a clean clone:

```sh
python3 figures/gen_structs.py   # geometry-heavy figures -> figures/figs.json
python3 figures/gen_more.py      # hand-built molecules  -> figures/figs.json
python3 make_galleries.py        # inject galleries into Groups 14/15/16
```

`make_galleries.py` is idempotent: it strips a previously inserted structures
page before re-inserting it. Edit the generator, not the injected block.
