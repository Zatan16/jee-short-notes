import io, json, os

BASE = os.path.dirname(os.path.abspath(__file__)) + "/"
figs = json.load(io.open(os.path.join(BASE, "figures", "figs.json"), encoding="utf-8"))

STYLES = r"""
\tikzset{
  stb/.style={line width=0.42pt,draw=ink!85},
  ca/.style={circle,draw=cPurple,fill=cPurple!10,inner sep=0pt,minimum size=3.0mm,font=\fontsize{4.3}{5}\selectfont},
  oa/.style={circle,draw=cRed,fill=cRed!10,inner sep=0pt,minimum size=3.0mm,font=\fontsize{4.3}{5}\selectfont},
  ha/.style={circle,draw=muted,fill=white,inner sep=0pt,minimum size=2.5mm,font=\fontsize{3.9}{4.6}\selectfont},
  pa/.style={circle,draw=cOrange,fill=cOrange!12,inner sep=0pt,minimum size=3.1mm,font=\fontsize{4.3}{5}\selectfont},
  sa/.style={circle,draw=yellow!55!black,fill=yellow!30,inner sep=0pt,minimum size=3.2mm,font=\fontsize{4.3}{5}\selectfont},
  cla/.style={circle,draw=cGreen,fill=cGreen!10,inner sep=0pt,minimum size=3.2mm,font=\fontsize{4.0}{4.8}\selectfont},
  sia/.style={circle,draw=navy,fill=navy!8,inner sep=0pt,minimum size=3.0mm,font=\fontsize{4.0}{4.8}\selectfont},
}
"""


SCALE = 1.0


def cell(fig, title, caption, scale=1.0):
    scale = scale * SCALE
    return (r"""\noindent\begin{minipage}{\linewidth}\centering
\begin{tikzpicture}[x=%.2fmm,y=%.2fmm]
%s
\end{tikzpicture}\par
{\fontsize{6.3}{7.3}\selectfont\bfseries\color{navy}%s}\par
{\fontsize{5.55}{6.4}\selectfont %s\par}
\end{minipage}\par\vspace{0.6mm}
""" % (scale, scale, figs.get(fig, figs.get(fig.upper())), title, caption))


def gallery(cols, cells, title, sub):
    w = "0.31" if cols == 3 else "0.23"
    blocks = []
    for i in range(0, len(cells), cols):
        chunk = list(cells[i:i+cols])
        while len(chunk) < cols:
            chunk.append("")
        blocks.append(("\\noindent\\begin{tabular}{@{}*{%d}{p{%s\\linewidth}}@{}}" % (cols, w)
                       + "\n" + " & ".join(chunk)
                       + "\n" + r"\\" + "\n" + r"\end{tabular}\par\vspace{3.2mm}"))
    return (r"""
\vspace{1.2mm}
\begin{plainbox}{cPurple}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cPurple}%s}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}%s}

\vspace{0.8mm}
{\centering
%s
\par}
\end{plainbox}
""" % (title, sub, "\n".join(blocks)))


def table(headers, rows, widths):
    spec = "@{}" + "".join(("X" if w == "X" else r">{\raggedright\arraybackslash}p{%s}" % w) for w in widths) + "@{}"
    out = [r"\setlength{\tabcolsep}{0.5mm}", r"\begin{tabularx}{\linewidth}{%s}" % spec]
    out.append(r"\hline")
    out.append(" & ".join(r"{\bfseries\color{navy}" + h + "}" for h in headers) + r"\\")
    out.append(r"\hline")
    for i, row in enumerate(rows):
        if i % 2 == 0:
            out.append(r"\rowcolor{gray!8}" + " & ".join(row) + r"\\")
        else:
            out.append(" & ".join(row) + r"\\")
    out.append(r"\end{tabularx}")
    return "\n".join(out)


# ======================================================================
# GROUP 14
# ======================================================================
g14_cells = [
    cell("diamond", "DIAMOND", r"Every C is $sp^3$; 4 C--C bonds point to a tetrahedron; the network repeats in 3-D.", 1.10),
    cell("graphite", "GRAPHITE", r"$sp^2$ honeycomb sheets; 141.5 pm inside a sheet, 340 pm between sheets.", 1.00),
    cell("c60", "BUCKMINSTERFULLERENE", r"Truncated icosahedron: 60 vertices, 20 hexagons and 12 pentagons.", 1.12),
    cell("co2", "CARBON DIOXIDE", r"$sp$, linear O=C=O; two equal bonds, 115 pm, zero dipole.", 1.10),
    cell("sio2", "SILICON DIOXIDE", r"Each Si has 4 O; each O bridges 2 Si; 8-membered rings in 3-D.", 1.10),
    cell("silicone", "SILICONE", r"Si--O backbone with two organic groups on every Si; a polymer.", 1.05),
    cell("co", "CARBON MONOXIDE", r"C$\equiv$O: triple bond, 113 pm, linear; binds haemoglobin.", 1.05),
    cell("sic", "SILICON CARBIDE", r"Every Si tetrahedral to 4 C; diamond-like network; abrasive.", 1.0),
    cell("silicate", "SILICATE ION", r"\ch{SiO4^4-} tetrahedron; sharing corners builds chains, sheets and 3-D networks.", 1.0),
]

g14_table = table(
    ["Structure", "What the drawing must show", "Label"],
    [
        ["Diamond", "C at every vertex of a tetrahedron; bonds continue in 3-D; no molecule", "154 pm; 109.5$^\\circ$"],
        ["Graphite", "Planar hexagons in layers; one delocalised $\\pi$ electron per C", "141.5 pm; 340 pm gap"],
        ["\\ch{C60}", "A pentagon ring surrounded by hexagons, closed into a cage", "60 C; 12 five-rings; 20 six-rings"],
        ["\\ch{CO2}", "O=C=O drawn straight, both C=O equal", "115 pm; 180$^\\circ$"],
        ["\\ch{SiO2}", "Si tetrahedron, O at every bridge, ring of 8 atoms", "Si--O--Si; no discrete molecule"],
        ["Silicone", "Si--O--Si chain, two R groups per Si", "$(\\ch{R2SiO})_n$; R = \\ch{CH3} or \\ch{C6H5}"],
    ],
    ["0.15\\linewidth", "X", "0.30\\linewidth"],
)

g14 = r"""
% ======================================================================
%  PAGE 4 : STRUCTURES YOU MUST BE ABLE TO DRAW
% ======================================================================
\newpage
\sechead{04}{STRUCTURES YOU MUST BE ABLE TO DRAW}{diamond \textperiodcentered\ graphite \textperiodcentered\ fullerene \textperiodcentered\ CO2 \textperiodcentered\ SiO2 \textperiodcentered\ silicones}
""" + gallery(3, g14_cells, "DRAW THE SHAPE FIRST --- THEN LABEL THE NUMBERS",
              "these are the figures NCERT expects you to reproduce") + r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}WHAT THE DRAWING MUST SHOW}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}one line per structure}

\vspace{0.8mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g14_table + r"""}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cRed}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cRed}DRAWING TRAPS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}where marks are lost}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{itemize}
\item Diamond is a \kw{network solid}: never draw discrete molecules, and remember there are \kw{no free electrons} $\Rightarrow$ insulator.
\item Graphite conducts \kw{along the sheet}; the 340 pm gap is a van der Waals gap, not a bond. Do not draw bonds across it.
\item \ch{C60} has \kw{two} C--C lengths (143.5 and 138.3 pm) --- not one. It is a molecule, not a network.
\item \ch{CO2} is \kw{linear with equal bonds} $\Rightarrow$ zero dipole even though each C=O is polar.
\item \ch{SiO2} is an \kw{empirical formula}; each O is shared by two Si, so the ratio is 1:2.
\item Silicones are \kw{polymers}, not small molecules; the repeat unit is \ch{R2SiO}.
\end{itemize}
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cTeal}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cTeal}NUMBERS THE DRAWING CARRIES}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}learn as a set}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\begin{itemize}
\item C--C: diamond \val{154 pm}; graphite \val{141.5 pm}; \ch{C60} \val{143.5} and \val{138.3 pm}.
\item C=C \val{134 pm}; C$\equiv$C \val{120 pm}; graphite interlayer \val{340 pm}.
\item Angles: diamond \val{109.5}$^\circ$; graphite \val{120}$^\circ$; \ch{CO2} \val{180}$^\circ$.
\item \ch{C60}: \val{60} vertices, \val{90} edges, \val{32} faces (\val{12} pentagons + \val{20} hexagons).
\item \ch{CO2}: C--O \val{115 pm}; \ch{SiO2}: \val{8}-membered rings.
\item $\Delta_fH^\circ$: graphite \val{0}; diamond \val{+1.90}; \ch{C60} \val{+38.1} kJ\,mol$^{-1}$.
\end{itemize}
\end{multicols}}
\end{plainbox}
"""

# ======================================================================
# GROUP 15
# ======================================================================
SCALE = 1.08
g15_cells = [
    cell("p4", "WHITE PHOSPHORUS", r"Discrete \ch{P4} tetrahedron; six P--P bonds; 60$^\circ$ angles.", 0.9),
    cell("redp", "RED PHOSPHORUS", r"Polymeric chains of \ch{P4} units; amorphous, iron-grey, less reactive.", 0.82),
    cell("blackp", "BLACK PHOSPHORUS", r"Puckered layers; $\alpha$ from red P at 803 K, $\beta$ from white P at 473 K/high $p$.", 0.85),
    cell("p4o6", "PHOSPHORUS TRIOXIDE", r"\ch{P4O6}: the \ch{P4} cage with one O on every P--P edge.", 0.85),
    cell("p4o10", "PHOSPHORUS PENTOXIDE", r"\ch{P4O10}: \ch{P4O6} plus one terminal P=O on each P.", 0.82),
    cell("pcl3", "PHOSPHORUS TRICHLORIDE", r"\ch{PCl3}: pyramidal, $sp^3$, one lone pair on P.", 0.95),
    cell("pcl5", "PHOSPHORUS PENTACHLORIDE", r"\ch{PCl5}: trigonal bipyramidal, $sp^3d$; axial bonds longer than equatorial.", 0.85),
    cell("h3po4", "ORTHOPHOSPHORIC ACID", r"\ch{H3PO4}: tetrahedral P with one P=O and three P--OH.", 0.9),
    cell("ph3", "PHOSPHINE", r"Pyramidal; one lone pair; weak base, P--H bonds reduce.", 1.0),
    cell("n2o", "DINITROGEN OXIDE", r"Linear N=N=O; `laughing gas', propellant.", 1.0),
    cell("no2", "NITROGEN DIOXIDE", r"Bent, 134$^\circ$; one odd electron; brown, dimerises to \ch{N2O4}.", 1.0),
    cell("no3", "NITRATE ION", r"Trigonal planar, 120$^\circ$; resonance; \ch{NO3^-}.", 1.0),
]

g15_table = table(
    ["Species", "Shape", "Hybridisation", "Exam point"],
    [
        ["\\ch{P4}", "tetrahedron", "$sp^3$", "60$^\\circ$ angle $\\Rightarrow$ strained, most reactive form"],
        ["\\ch{P4O6}", "P$_4$ cage + 6 bridging O", "$sp^3$", "12 P--O bonds; no terminal P=O"],
        ["\\ch{P4O10}", "P$_4$ cage + 4 terminal O", "$sp^3$", "6 bridging + 4 terminal P=O; drying agent"],
        ["\\ch{PCl3}", "trigonal pyramidal", "$sp^3$", "lone pair on P; hydrolyses to \\ch{H3PO3}"],
        ["\\ch{PCl5}", "trigonal bipyramidal", "$sp^3d$", "3 equatorial + 2 axial; axial longer"],
        ["\\ch{PH3}", "trigonal pyramidal", "$sp^3$", "almost 90$^\\circ$; weak base, P--H reducing"],
        ["\\ch{H3PO4}", "tetrahedral at P", "$sp^3$", "1 P=O + 3 P--OH; tribasic"],
        ["\\ch{H3PO3}", "pseudo-tetrahedral", "$sp^3$", "1 P--H + 2 P--OH; dibasic"],
    ],
    ["0.12\\linewidth", "X", "0.14\\linewidth", "0.34\\linewidth"],
)

g15 = r"""
% ======================================================================
%  PAGE 5 : STRUCTURES YOU MUST BE ABLE TO DRAW
% ======================================================================
\newpage
\sechead{05}{STRUCTURES YOU MUST BE ABLE TO DRAW}{white/red/black P \textperiodcentered\ P4O6 \textperiodcentered\ P4O10 \textperiodcentered\ PCl3 \textperiodcentered\ PCl5 \textperiodcentered\ H3PO4}
""" + gallery(4, g15_cells, "DRAW THE PHOSPHORUS CAGE",
              "one tetrahedron explains white P, P4O6 and P4O10") + r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}SHAPE, HYBRIDISATION, EXAMPLE}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}the table the examiner builds from the drawing}

\vspace{0.8mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g15_table + r"""}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cRed}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cRed}DRAWING TRAPS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}white P is a molecule; red and black are not}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{itemize}
\item White P = discrete \ch{P4}; red P = \kw{polymeric chains}; black P = \kw{layers}. Never draw red or black P as \ch{P4}.
\item \ch{P4O6} has \kw{no terminal P=O}; \ch{P4O10} has \kw{four}. Count them before labelling.
\item In \ch{PCl5}, the \kw{two axial bonds are longer} than the three equatorial bonds; in the solid it is \ch{[PCl4]+[PCl6]-}.
\item \ch{H3PO4}: one P=O and \kw{three P--OH}. The P=O oxygen is not ionisable; the three OH hydrogens are.
\item \ch{H3PO3} is \kw{dibasic} (one P--H), \ch{H3PO2} is \kw{monobasic} (two P--H); P--H bonds are not acidic.
\item Do not confuse \ch{P4O6}/\\ch{P4O10} (P oxidation state +3/+5) with \ch{P4} (0).
\end{itemize}
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cTeal}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cTeal}BONDS AND ANGLES IN THE CAGE}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}qualitative is enough for JEE Main}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\begin{itemize}
\item \ch{P4}: \val{6} P--P bonds, \val{4} P atoms, angle \val{60}$^\circ$.
\item \ch{P4O6}: \val{12} P--O bonds, \val{6} bridging O, \val{0} terminal O.
\item \ch{P4O10}: \val{6} bridging + \val{4} terminal P=O; \val{16} P--O bonds in all.
\item \ch{PCl5}: \val{5} P--Cl; axial \val{2}, equatorial \val{3}.
\item \ch{PH3}: angle \val{93.6}$^\circ$; \ch{NH3} \val{107}$^\circ$ --- less repulsion in \ch{PH3}.
\item Oxoacids: P is always \kw{tetrahedral}; count P--OH for basicity.
\end{itemize}
\end{multicols}}
\end{plainbox}
"""

# ======================================================================
# GROUP 16
# ======================================================================
g16_cells = [
    cell("s8", "S8 --- RHOMBIC / MONOCLINIC", r"Crown ring; S--S 205 pm, $\angle$S--S--S 108$^\circ$; both allotropes are \ch{S8}.", 0.85),
    cell("s6", "S6 --- MINOR ALLOTROPE", r"Chair-shaped six-membered ring; other rings \ch{S6}--\ch{S20} exist.", 0.9),
    cell("h3po4", "", "", 0),  # placeholder replaced below
    cell("h2so3", "SULPHUROUS ACID", r"\ch{H2SO3}: one S=O + two S--OH; dibasic, only in solution/salts.", 0.9),
    cell("h2so4", "SULPHURIC ACID", r"\ch{H2SO4}: two S=O + two S--OH; strong dibasic acid.", 0.9),
    cell("h2s2o5", "DISULPHUROUS ACID", r"\ch{H2S2O5}: S--O--S bridge; one S=O + one S--OH per S.", 0.85),
    cell("h2s2o7", "PYROSULPHURIC ACID", r"\ch{H2S2O7}: S--O--S bridge; two S=O + one S--OH per S; oleum.", 0.78),
    cell("h2s2o8", "PEROXODISULPHURIC ACID", r"\ch{H2S2O8}: S--O--O--S peroxide bridge; two S=O + one S--OH per S.", 0.72),
]
# fix the third cell: thiosulphate placeholder -> use H2S2O4 drawing under a different title
g16_cells[2] = cell("h2s2o4", "DITHIONOUS ACID", r"\ch{H2S2O4}: direct S--S bond; one S=O + one S--OH per S.", 0.9)
# nine cells: add thiosulphate? keep 8 for now
g16_cells = [g16_cells[0], g16_cells[1], g16_cells[3], g16_cells[4],
             g16_cells[5], g16_cells[6], g16_cells[7], g16_cells[2]]
g16_cells += [
    cell("so2", "SULPHUR DIOXIDE", r"Bent, 119$^\circ$; two equal S=O; reducing and bleaching.", 1.0),
    cell("so3", "SULPHUR TRIOXIDE", r"Trigonal planar, 120$^\circ$; anhydride of \ch{H2SO4}.", 1.0),
    cell("s2o3", "THIOSULPHATE ION", r"Tetrahedral; one S replaces O of \ch{SO4^2-}; \ch{S2O3^2-}.", 1.0),
    cell("h2so5", "CARO'S ACID", r"\ch{H2SO5}: one O--O and one S--OH; strong oxidiser.", 0.9),
]
SCALE = 1.0

g16_table = table(
    ["Acid / ion", "Bridge", "S--OH", "Other bonds", "Basicity", "O.S."],
    [
        ["\\ch{H2SO3}", "none", "2", "1 S=O", "2", "+4"],
        ["\\ch{H2SO4}", "none", "2", "2 S=O", "2", "+6"],
        ["\\ch{H2S2O4}", "S--S", "2", "1 S=O per S", "2", "+3"],
        ["\\ch{H2S2O5}", "S--O--S", "2", "1 S=O per S", "2", "+4"],
        ["\\ch{H2S2O7}", "S--O--S", "2", "2 S=O per S", "2", "+6"],
        ["\\ch{H2S2O8}", "O--O", "2", "2 S=O per S", "2", "+6"],
        ["\\ch{S2O3^2-}", "S--S", "0", "3 S=O (as sulphate)", "--", "+2"],
        ["\\ch{H2SO5}", "O--O", "1", "2 S=O", "1", "+6"],
    ],
    ["0.15\\linewidth", "0.14\\linewidth", "0.09\\linewidth", "X", "0.11\\linewidth", "0.08\\linewidth"],
)

g16 = r"""
% ======================================================================
%  PAGE 5 : STRUCTURES YOU MUST BE ABLE TO DRAW
% ======================================================================
\newpage
\sechead{05}{STRUCTURES YOU MUST BE ABLE TO DRAW}{S8/S6 \textperiodcentered\ sulphurous \textperiodcentered\ sulphuric \textperiodcentered\ pyro \textperiodcentered\ peroxo \textperiodcentered\ thiosulphuric}
""" + gallery(4, g16_cells, "DRAW THE SULPHUR RING AND THE BRIDGES",
              "same S centre --- the bridge decides the family") + r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}BRIDGE, BASICITY, OXIDATION STATE}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}read the structure, not the name}

\vspace{0.8mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g16_table + r"""}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cRed}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cRed}DRAWING TRAPS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}the bridge is the whole question}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{itemize}
\item Rhombic and monoclinic sulphur are \kw{both \ch{S8}}; only the packing differs. The ring is \kw{not planar} --- it is a crown.
\item \ch{H2SO4}: \kw{two S=O + two S--OH}, not four S--OH. Two ionisable H $\Rightarrow$ dibasic.
\item \ch{H2S2O7} has an \kw{S--O--S} bridge (oleum); \ch{H2S2O8} has an \kw{O--O} peroxide bridge; \ch{H2S2O4} has a direct \kw{S--S} bond.
\item In a peroxo acid each peroxide O counts as \val{-1}; in \ch{H2S2O8} that keeps S at +6.
\item Thiosulphate \ch{S2O3^2-}: one S of sulphate is replaced by S; the two S atoms are \kw{not equivalent} (central + terminal).
\item \ch{H2SO3} and \ch{H2S2O5} are unstable as free acids --- they exist in solution or as salts.
\end{itemize}
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cTeal}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cTeal}THE S8 RING IN NUMBERS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}two allotropes, one molecule}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\begin{itemize}
\item \ch{S8} crown: \val{8} S atoms, \val{8} S--S bonds, \val{205 pm}, \val{108}$^\circ$.
\item Transition \val{369 K}: rhombic ($\alpha$) $\to$ monoclinic ($\beta$); both stable at 369 K.
\item m.p. \val{385.8 K} (rhombic) / \val{393 K} (monoclinic); sp.\ gr.\ \val{2.06}/\val{1.98}.
\item Below 369 K rhombic is stable; above it monoclinic is stable.
\item At $\sim$\val{1000 K}, \ch{S2} vapour dominates and is \kw{paramagnetic} (like \ch{O2}).
\item Rhombic dissolves in \ch{CS2}; both forms are insoluble in water.
\end{itemize}
\end{multicols}}
\end{plainbox}
"""


g14 += r"""
\vspace{1.2mm}
\begin{plainbox}{cBlue}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cBlue}THREE STEPS FOR EACH DRAWING}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}draw it once, then repeat from memory}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\textbf{Diamond.} Draw one C; four bonds to the corners of a tetrahedron; repeat the same tetrahedron from every corner. Label 154 pm and 109.5$^\circ$.

\columnbreak

\textbf{Graphite.} Draw one hexagon; tile hexagons edge-to-edge into a sheet; stack three sheets with a sideways offset. Label 141.5 pm and the 340 pm gap.

\columnbreak

\textbf{\ch{C60}.} Draw a pentagon; add five hexagons around it; close the rim with five more pentagons. Label 60 C, 12 five-rings, 20 six-rings.
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cGreen}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cGreen}SELF-CHECK --- LABEL THE DRAWING}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}answers in bold}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{enumerate}[leftmargin=5mm,itemsep=0.35mm]
\item How many C--C bonds per C in diamond? \textbf{4.}
\item Why does graphite conduct? \textbf{Delocalised $\pi$ electron along the sheet.}
\item How many rings meet at one C in \ch{C60}? \textbf{3: one pentagon + two hexagons.}
\item Why is \ch{CO2} nonpolar? \textbf{Linear and both C=O equal.}
\item Ring size in \ch{SiO2}? \textbf{8 atoms: 4 Si + 4 O.}
\item Repeat unit of a silicone? \textbf{\ch{R2SiO}.}
\item Thermodynamically most stable allotrope? \textbf{Graphite.}
\item Why is diamond an insulator? \textbf{No free electrons.}
\end{enumerate}
\end{multicols}}
\end{plainbox}
"""

g15 += r"""
\vspace{1.2mm}
\begin{plainbox}{cBlue}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cBlue}WHITE $\to$ RED $\to$ BLACK}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}the three conversions in the syllabus}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\textbf{White \ch{P4}} $\xrightarrow{573\ \text{K, inert}}$ \textbf{red P} (polymeric, less reactive).

\columnbreak

\textbf{Red P} $\xrightarrow{803\ \text{K, sealed}}$ \textbf{$\alpha$-black P} (layered, opaque).

\columnbreak

\textbf{White P} $\xrightarrow{473\ \text{K, high }p}$ \textbf{$\beta$-black P} (layered).
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cGreen}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cGreen}SELF-CHECK --- PHOSPHORUS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}answers in bold}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{enumerate}[leftmargin=5mm,itemsep=0.35mm]
\item Shape and angle of \ch{P4}? \textbf{Tetrahedral; 60$^\circ$.}
\item Difference between \ch{P4O6} and \ch{P4O10}? \textbf{6 bridging O only vs 6 bridging + 4 terminal P=O.}
\item Shape of \ch{PCl5}? \textbf{Trigonal bipyramidal; axial bonds longer.}
\item Shape of \ch{PCl3}? \textbf{Trigonal pyramidal.}
\item Basicity of \ch{H3PO4}? \textbf{3, from three P--OH.}
\item Which oxide is the drying agent? \textbf{\ch{P4O10}.}
\item Why is white P more reactive than red P? \textbf{60$^\circ$ strain in the \ch{P4} tetrahedron.}
\item Why is \ch{PH3} a weaker base than \ch{NH3}? \textbf{Lone pair on the larger, more diffuse P atom.}
\end{enumerate}
\end{multicols}}
\end{plainbox}
"""

g16 += r"""
\vspace{1.2mm}
\begin{plainbox}{cBlue}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cBlue}BUILD ANY OXOACID IN THREE STEPS}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}S first, then the bridges}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{3}
\textbf{1. Fix the oxidation state.} Add S=O until S reaches +4 or +6. Each terminal S=O raises the count.

\columnbreak

\textbf{2. Add one S--OH per ionisable H.} Basicity = number of S--OH; H attached to S is not ionisable.

\columnbreak

\textbf{3. Join two units if it is a pyro/peroxo/thio acid.} \ch{H2S2O7}: S--O--S; \ch{H2S2O8}: O--O; \ch{H2S2O4}: S--S.
\end{multicols}}
\end{plainbox}

\vspace{1.2mm}
\begin{plainbox}{cGreen}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{cGreen}SELF-CHECK --- SULPHUR}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}answers in bold}

\vspace{0.6mm}
{\fontsize{6.55}{7.7}\selectfont
\begin{multicols}{2}
\begin{enumerate}[leftmargin=5mm,itemsep=0.35mm]
\item Shape of the \ch{S8} ring? \textbf{Crown; not planar.}
\item Rhombic vs monoclinic sulphur? \textbf{Both \ch{S8}; different packing; transition at 369 K.}
\item Basicity of \ch{H2SO4}? \textbf{2.}
\item Which acid has an O--O bond? \textbf{\ch{H2S2O8} (and \ch{H2SO5}).}
\item Which acid has an S--O--S bond? \textbf{\ch{H2S2O7} (oleum).}
\item O.S. of S in \ch{H2S2O8}? \textbf{+6.}
\item O.S. of S in \ch{S2O3^2-}? \textbf{+2.}
\item Why is \ch{H2SO4} a strong acid? \textbf{Large $K_{a1}$; \ch{HSO4^-} is only moderately weak.}
\end{enumerate}
\end{multicols}}
\end{plainbox}
"""


g14_props = table(
    ["Structure", "Property it explains", "Reason"],
    [
        ["Diamond", "hardest; insulator", "3-D covalent network; no free electrons"],
        ["Graphite", "soft; conducts", "layers slide; delocalised $\\pi$ along the sheet"],
        ["\\ch{C60}", "molecular; aromatic", "closed cage with delocalised $\\pi$"],
        ["\\ch{CO2}", "nonpolar gas", "linear; two equal C=O"],
        ["\\ch{SiO2}", "high m.p.; unreactive", "3-D Si--O network"],
        ["Silicone", "hydrophobic; stable", "Si--O backbone + nonpolar R groups"],
    ],
    ["0.16\\linewidth", "X", "0.40\\linewidth"],
)
g14 += r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}STRUCTURE $\to$ PROPERTY}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}the one-line link the examiner wants}

\vspace{0.6mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g14_props + r"""}
\end{plainbox}
"""

g15_props = table(
    ["Species", "Shape", "Point"],
    [
        ["\\ch{P4}", "tetrahedral", "60$^\\circ$ strain $\\Rightarrow$ most reactive"],
        ["\\ch{P4O6}", "P$_4$ cage + 6 O", "12 P--O bonds; no terminal P=O"],
        ["\\ch{P4O10}", "P$_4$ cage + 4 O", "6 bridging + 4 terminal P=O; drying agent"],
        ["\\ch{PCl3}", "pyramidal", "lone pair; hydrolyses to \\ch{H3PO3}"],
        ["\\ch{PCl5}", "trigonal bipyramidal", "axial longer; ionic solid"],
        ["\\ch{H3PO4}", "tetrahedral", "3 P--OH $\\Rightarrow$ tribasic"],
        ["\\ch{PH3}", "pyramidal", "weak base; P--H reduces"],
        ["\\ch{H3PO2}", "pseudo-tetrahedral", "1 P--OH $\\Rightarrow$ monobasic"],
    ],
    ["0.13\\linewidth", "0.28\\linewidth", "X"],
)
g15 += r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}SPECIES $\to$ SHAPE $\to$ ONE POINT}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}revise the row, not the paragraph}

\vspace{0.6mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g15_props + r"""}
\end{plainbox}
"""

g16_props = table(
    ["Species", "Shape", "Point"],
    [
        ["\\ch{S8}", "crown ring", "205 pm, 108$^\\circ$; rhombic $\\to$ monoclinic at 369 K"],
        ["\\ch{SO2}", "bent", "119$^\\circ$; reducing bleach"],
        ["\\ch{SO3}", "trigonal planar", "anhydride of \\ch{H2SO4}"],
        ["\\ch{H2SO4}", "tetrahedral S", "2 S=O + 2 S--OH; dibasic"],
        ["\\ch{H2S2O8}", "peroxo bridge", "O--O; strong oxidiser"],
        ["\\ch{S2O3^2-}", "tetrahedral", "reducing; gives \\ch{S4O6^2-}"],
        ["\\ch{H2SO3}", "pyramidal S", "1 S=O + 2 S--OH; dibasic"],
        ["\\ch{H2S2O7}", "S--O--S bridge", "oleum; 2 S=O + 1 S--OH per S"],
    ],
    ["0.16\\linewidth", "0.24\\linewidth", "X"],
)
g16 += r"""
\vspace{1.2mm}
\begin{plainbox}{cGrey}
{\fontsize{7.6}{8.6}\selectfont\bfseries\color{navy}SPECIES $\to$ SHAPE $\to$ ONE POINT}\hfill
{\fontsize{6.2}{7}\selectfont\color{muted}revise the row, not the paragraph}

\vspace{0.6mm}
{\fontsize{6.5}{7.6}\selectfont
""" + g16_props + r"""}
\end{plainbox}
"""

# ======================================================================
# insert
# ======================================================================
jobs = [
    ("Group 14 - Short Notes.tex", 4, g14, r"%  PAGE 4 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{04}{DEFINITIONS, SELF-CHECK \& INDEX}", r"%  PAGE 5 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{05}{DEFINITIONS, SELF-CHECK \& INDEX}"),
    ("Group 15 - Short Notes.tex", 5, g15, r"%  PAGE 5 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{05}{DEFINITIONS, SELF-CHECK \& INDEX}", r"%  PAGE 6 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{06}{DEFINITIONS, SELF-CHECK \& INDEX}"),
    ("Group 16 - Short Notes.tex", 5, g16, r"%  PAGE 5 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{05}{DEFINITIONS, SELF-CHECK \& INDEX}", r"%  PAGE 6 : DEFINITIONS, SELF-CHECK, INDEX",
     r"\sechead{06}{DEFINITIONS, SELF-CHECK \& INDEX}"),
]

for fname, oldpage, block, marker, oldhead, newmarker, newhead in jobs:
    p = BASE + fname
    s = io.open(p, encoding="utf-8").read()
    # idempotent: strip a previously inserted structures page
    skey = "%%  PAGE %d : STRUCTURES YOU MUST BE ABLE TO DRAW" % oldpage
    si = s.find(skey)
    if si != -1:
        si = s.rfind("% =====", 0, si)
        sj = s.find(marker, si)
        if sj == -1:
            sj = s.find(newmarker, si)
        assert sj != -1, (fname, "old block end")
        s = s[:si].rstrip("\n") + "\n" + s[sj:]
        s = s.replace(newhead, oldhead, 1)
        s = s.replace(newmarker, marker, 1)
    assert s.count(marker) == 1, (fname, "marker")
    assert s.count(oldhead) == 1, (fname, "head")
    if "stb/.style" not in s:
        s = s.replace(r"\begin{document}", STYLES + "\n" + r"\begin{document}", 1)
    s = s.replace(marker, block + "\n\n" + newmarker, 1)
    s = s.replace(oldhead, newhead, 1)
    io.open(p, "w", encoding="utf-8").write(s)
    print("inserted", fname)
