# JEE Main Short Notes — Chemistry & Physics

Dense, colour-coded revision sheets built from NCERT, with clearly separated
JEE-level extensions, in the style of handwritten short notes: trend graphs,
structure galleries, formula tables and one-line recall boxes instead of text walls.

## Layout

```
chemistry/          LaTeX sources, figures and gallery generator
physics/            LaTeX sources and the shared physics style file
pdfs/chemistry/     built chemistry PDFs
pdfs/physics/       built physics PDFs
```

Build in the source folder, then keep the PDF in `pdfs/<subject>/`;
`sync.sh` does both steps automatically.

## Chemistry — p-block, d-block & f-block

| Chapter | Source | PDF | Pages |
|---|---|---|---|
| Group 13 — The Boron Family | `chemistry/Group 13 - Short Notes.tex` | `pdfs/chemistry/Group 13 - Short Notes.pdf` | 4 |
| Group 14 — The Carbon Family | `chemistry/Group 14 - Short Notes.tex` | `pdfs/chemistry/Group 14 - Short Notes.pdf` | 5 |
| Group 15 — The Nitrogen Family | `chemistry/Group 15 - Short Notes.tex` | `pdfs/chemistry/Group 15 - Short Notes.pdf` | 6 |
| Group 16 — The Oxygen Family | `chemistry/Group 16 - Short Notes.tex` | `pdfs/chemistry/Group 16 - Short Notes.pdf` | 6 |
| Group 17 — The Halogens | `chemistry/Group 17 - Short Notes.tex` | `pdfs/chemistry/Group 17 - Short Notes.pdf` | 6 |
| Group 18 — The Noble Gases | `chemistry/Group 18 - Short Notes.tex` | `pdfs/chemistry/Group 18 - Short Notes.pdf` | 5 |
| d-Block — The Transition Elements | `chemistry/d-Block - Short Notes.tex` | `pdfs/chemistry/d-Block - Short Notes.pdf` | 8 |
| f-Block — Lanthanoids & Actinoids | `chemistry/f-Block - Short Notes.tex` | `pdfs/chemistry/f-Block - Short Notes.pdf` | 4 |

Each chemistry chapter: concept pages → "structures you must be able to draw"
gallery → definitions / self-check / compound index.

## Physics — mechanics & modern physics

| Chapter | Source | PDF | Pages |
|---|---|---|---|
| Dual Nature of Radiation and Matter | `physics/Dual Nature - Short Notes.tex` | `pdfs/physics/Dual Nature - Short Notes.pdf` | 4 |
| Atoms | `physics/Atoms - Short Notes.tex` | `pdfs/physics/Atoms - Short Notes.pdf` | 5 |
| Nuclei | `physics/Nuclei - Short Notes.tex` | `pdfs/physics/Nuclei - Short Notes.pdf` | 4 |
| Gravitation | `physics/Gravitation - Short Notes.tex` | `pdfs/physics/Gravitation - Short Notes.pdf` | 7 |

Most modern-physics chapters are four or five sides: a formula/concept opening, a
definitions-and-physical-picture page, an advanced JEE page (derivations, graphs,
worked examples), then the formula sheet, traps and recall numbers. Gravitation is
a seven-page arc: field and potential → the shape gallery and formula bank → g,
energy and escape → Kepler and the ellipse → satellites and transfers → JEE Main
and Advanced PYQ workshops. The shared layout lives in `physics/physics-style.tex`.

## Build

Requires `lualatex` (TeX Live with `mhchem`, `tcolorbox`, `tikz`, `multicol`).
Run each file twice: the second pass resolves the `LastPage` reference in the
footer.

```sh
cd chemistry
for f in "Group 1"[3-8]" - Short Notes" "d-Block - Short Notes" "f-Block - Short Notes"; do
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex"
  lualatex -interaction=nonstopmode -halt-on-error "$f.tex"
  mv -f "$f.pdf" ../pdfs/chemistry/
done

cd ../physics
for f in "Dual Nature" "Atoms" "Nuclei" "Gravitation"; do
  lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex"
  lualatex -interaction=nonstopmode -halt-on-error "$f - Short Notes.tex"
  mv -f "$f - Short Notes.pdf" ../pdfs/physics/
done
```

`./sync.sh` builds everything, moves the PDFs, commits, and pushes.

## Structure galleries

The "structures you must be able to draw" pages are generated, not hand-edited.
From a clean clone:

```sh
cd chemistry
python3 figures/gen_structs.py   # geometry-heavy figures -> figures/figs.json
python3 figures/gen_more.py      # hand-built molecules  -> figures/figs.json
python3 make_galleries.py        # inject galleries into Groups 14/15/16
```

`make_galleries.py` is idempotent: it strips a previously inserted structures
page before re-inserting it. Edit the generator, not the injected block.
