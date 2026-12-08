import math, itertools, io, os

HERE = os.path.dirname(os.path.abspath(__file__))

phi = (1 + 5**0.5) / 2

# ---------------- truncated icosahedron ----------------
raw = []
for base in [(0, 1, 3*phi), (1, 2+phi, 2*phi), (phi, 2, 2*phi+1)]:
    for perm in [(base[0], base[1], base[2]), (base[1], base[2], base[0]), (base[2], base[0], base[1])]:
        for sx in (1, -1):
            for sy in (1, -1):
                for sz in (1, -1):
                    raw.append((sx*perm[0], sy*perm[1], sz*perm[2]))
verts = sorted(set((round(x, 6), round(y, 6), round(z, 6)) for x, y, z in raw))
assert len(verts) == 60, len(verts)

edges = []
for i in range(60):
    for j in range(i+1, 60):
        d = math.dist(verts[i], verts[j])
        if abs(d - 2) < 1e-6:
            edges.append((i, j))
assert len(edges) == 90, len(edges)

# rotate for a pleasing view
def rot(p):
    x, y, z = p
    a = math.radians(24); b = math.radians(-18)
    x, z = x*math.cos(a) + z*math.sin(a), -x*math.sin(a) + z*math.cos(a)
    y, z = y*math.cos(b) - z*math.sin(b), y*math.sin(b) + z*math.cos(b)
    return x, y, z

sc = 2.05
proj = []
for p in verts:
    x, y, z = rot(p)
    proj.append((x*sc, y*sc, z))
bucky = []
for i, j in edges:
    x1, y1, _ = proj[i]; x2, y2, _ = proj[j]
    bucky.append(r"\draw[stb] (%.2f,%.2f) -- (%.2f,%.2f);" % (x1, y1, x2, y2))
bucky = "\n".join(bucky)

# ---------------- helpers ----------------
def hlab_at(x, y, _label):
    return hlab(x, y)

def hlab(x, y):
    return r"\node[font=\fontsize{4.4}{5}\selectfont,text=muted] at (%.2f,%.2f) {H};" % (x, y)

def atom(style, x, y, label):
    return r"\node[%s] at (%.2f,%.2f) {%s};" % (style, x, y, label)

def bond(x1, y1, x2, y2, style="stb"):
    return r"\draw[%s] (%.2f,%.2f) -- (%.2f,%.2f);" % (style, x1, y1, x2, y2)

def dbond(x1, y1, x2, y2, off=0.42, style="stb"):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy)
    px, py = -dy/L*off, dx/L*off
    return (bond(x1+px, y1+py, x2+px, y2+py, style) + "\n" +
            bond(x1-px, y1-py, x2-px, y2-py, style))

# ---------------- diamond ----------------
diamond = []
c = (0, 0)
nbrs = [(0, 7.4), (-6.2, -4.2), (6.2, -4.2), (0, -5.6)]
for p in nbrs:
    diamond.append(bond(0, 0, p[0], p[1]))
for p in nbrs:
    diamond.append(atom("ca", p[0], p[1], "C"))
diamond.append(atom("ca", 0, 0, "C"))
# second shell on the three visible corners
for (px, py), (dx, dy) in [((0, 7.4), (-4.2, 3.4)), ((0, 7.4), (4.2, 3.4)),
                           ((-6.2, -4.2), (-3.4, -7.4)), ((6.2, -4.2), (3.4, -7.4))]:
    diamond.append(bond(px, py, px+dx, py+dy))
    diamond.append(atom("ca", px+dx, py+dy, "C"))
diamond.append(r"\node[font=\fontsize{4.4}{5}\selectfont,text=cPurple] at (2.7,3.9) {$109.5^\circ$};")
diamond.append(r"\node[font=\fontsize{4.4}{5}\selectfont,text=muted] at (0,-8.9) {154 pm};")
diamond = "\n".join(diamond)

# ---------------- graphite ----------------
gr = []
R = 2.55
h = math.sqrt(3)/2*R
layers = [(0, 0), (0, -8.2), (0, -16.4)]
for li, (ox, oy) in enumerate(layers):
    for i in range(3):
        for j in range(2):
            cx = ox - 5.0 + 1.5*R*i
            cy = oy + 2*h*j + (h if i % 2 else 0)
            pts = [(cx + R*math.cos(math.radians(60*k)), cy + R*math.sin(math.radians(60*k))) for k in range(6)]
            for k in range(6):
                x1, y1 = pts[k]; x2, y2 = pts[(k+1) % 6]
                gr.append(bond(x1, y1, x2, y2, "stb"))
                gr.append(r"\fill[cTeal] (%.2f,%.2f) circle (0.42mm);" % (x1, y1))
    if li < 2:
        y1 = oy - 0.9; y2 = oy - 7.3
        gr.append(r"\draw[<->,>=stealth,muted,line width=0.35pt] (6.2,%.2f) -- (6.2,%.2f);" % (y1, y2))

gr = "\n".join(gr)

# ---------------- C60 ----------------
c60 = bucky

# ---------------- CO2 ----------------
co2 = "\n".join([
    dbond(-6.2, 0, 0, 0), dbond(0, 0, 6.2, 0),
    atom("oa", -6.2, 0, "O"), atom("ca", 0, 0, "C"), atom("oa", 6.2, 0, "O"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-2.9) {115 pm};",
])

# ---------------- SiO2 ring ----------------
si = []
ang = [90, 45, 0, -45, -90, -135, 180, 135]
labels = ["Si", "O", "Si", "O", "Si", "O", "Si", "O"]
for k in range(8):
    x = 5.4*math.cos(math.radians(ang[k])); y = 5.4*math.sin(math.radians(ang[k]))
    x2 = 5.4*math.cos(math.radians(ang[(k+1) % 8])); y2 = 5.4*math.sin(math.radians(ang[(k+1) % 8]))
    si.append(bond(x, y, x2, y2))
for k in range(8):
    x = 5.4*math.cos(math.radians(ang[k])); y = 5.4*math.sin(math.radians(ang[k]))
    st = "sia" if labels[k] == "Si" else "oa"
    si.append(atom(st, x, y, labels[k]))
si.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-7.5) {8-membered ring: each Si 4 O, each O 2 Si};")
si = "\n".join(si)

# ---------------- silicones ----------------
sili = []
xs = [-7.5, -2.5, 2.5, 7.5]
labels = ["Si", "O", "Si", "O"]
for k in range(3):
    sili.append(bond(xs[k], 0, xs[k+1], 0))
for k, x in enumerate(xs):
    sili.append(atom("sia" if labels[k] == "Si" else "oa", x, 0, labels[k]))
for x in (-7.5, 2.5):
    sili.append(bond(x, 0.4, x-1.2, 3.4)); sili.append(r"\node[font=\fontsize{4.2}{5}\selectfont] at (%.2f,%.2f) {CH$_3$};" % (x-1.5, 4.0))
    sili.append(bond(x, -0.4, x-1.2, -3.4)); sili.append(r"\node[font=\fontsize{4.2}{5}\selectfont] at (%.2f,%.2f) {CH$_3$};" % (x-1.5, -4.0))
sili.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-5.6) {Si--O backbone, organic side groups};")
sili = "\n".join(sili)

# ---------------- P4 ----------------
p4 = []
verts4 = [(0, 7.6), (-6.4, -4.4), (6.4, -4.4), (0, -0.6)]
for i in range(4):
    for j in range(i+1, 4):
        p4.append(bond(verts4[i][0], verts4[i][1], verts4[j][0], verts4[j][1]))
for p in verts4:
    p4.append(atom("pa", p[0], p[1], "P"))
p4.append(r"\node[font=\fontsize{4.4}{5}\selectfont,text=cOrange] at (3.6,3.0) {$60^\circ$};")
p4 = "\n".join(p4)

# ---------------- red P chain ----------------
redp = []
chain = [(-8.4, 0), (-5.6, 2.6), (-2.8, 0), (0, 2.6), (2.8, 0), (5.6, 2.6), (8.4, 0)]
for k in range(len(chain)-1):
    redp.append(bond(chain[k][0], chain[k][1], chain[k+1][0], chain[k+1][1]))
for p in chain:
    redp.append(atom("pa", p[0], p[1], "P"))
redp.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-2.3) {polymeric P$_4$ units linked --- amorphous};")
redp = "\n".join(redp)

# ---------------- black P layers ----------------
blp = []
for lay, yy in enumerate([2.6, -1.0, -4.6]):
    pts = [(-7.5+1.9*k, yy + (1.4 if k % 2 else 0)) for k in range(8)]
    for k in range(7):
        blp.append(bond(pts[k][0], pts[k][1], pts[k+1][0], pts[k+1][1]))
    for k in range(4):
        blp.append(bond(pts[2*k][0], pts[2*k][1], pts[2*k][0], pts[2*k][1]-1.5))
    for p in pts:
        blp.append(r"\fill[cOrange] (%.2f,%.2f) circle (0.48mm);" % p)
blp.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-7.4) {puckered layers, held by van der Waals};")
blp = "\n".join(blp)

# ---------------- P4O6 ----------------
def p4o_shell(terminal=False):
    out = []
    v = [(0, 7.9), (-6.6, -4.6), (6.6, -4.6), (0, -0.6)]
    for i in range(4):
        for j in range(i+1, 4):
            x1, y1 = v[i]; x2, y2 = v[j]
            out.append(bond(x1, y1, x2, y2, "stb"))
            out.append(atom("oa", (x1+x2)/2, (y1+y2)/2, "O"))
    for p in v:
        out.append(atom("pa", p[0], p[1], "P"))
    if terminal:
        for x, y in v:
            dx, dy = x, y
            n = math.hypot(dx, dy) or 1
            out.append(bond(x, y, x+3.0*dx/n, y+3.0*dy/n))
            out.append(atom("oa", x+3.9*dx/n, y+3.9*dy/n, "O"))
    return "\n".join(out)

p4o6 = p4o_shell(False)
p4o10 = p4o_shell(True)

# ---------------- PCl5 ----------------
pcl5 = "\n".join([
    bond(0, 0, 0, 7.2), bond(0, 0, 0, -7.2),
    bond(0, 0, -6.6, -2.2), bond(0, 0, 6.6, -2.2), bond(0, 0, 0, -4.4),
    atom("pa", 0, 0, "P"),
    atom("cla", 0, 8.2, "Cl"), atom("cla", 0, -8.2, "Cl"),
    atom("cla", -7.5, -2.6, "Cl"), atom("cla", 7.5, -2.6, "Cl"), atom("cla", 0, -5.4, "Cl"),
])

# ---------------- PCl3 ----------------
pcl3 = "\n".join([
    bond(0, 1.4, -5.8, -3.6), bond(0, 1.4, 5.8, -3.6), bond(0, 1.4, 0, -6.2),
    atom("pa", 0, 1.4, "P"),
    atom("cla", -6.6, -4.1, "Cl"), atom("cla", 6.6, -4.1, "Cl"), atom("cla", 0, -7.0, "Cl"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,4.4) {lone pair};",
])

# ---------------- H3PO4 ----------------
h3po4 = "\n".join([
    dbond(0, 0, 0, 6.4), bond(0, 0, -6.0, -2.4), bond(0, 0, 6.0, -2.4), bond(0, 0, 0, -6.0),
    atom("pa", 0, 0, "P"),
    atom("oa", 0, 7.3, "O"),
    atom("oa", -6.9, -2.7, "O"), hlab_at(-9.0, -4.3, "H"),
    atom("oa", 6.9, -2.7, "O"), hlab_at(9.0, -4.3, "H"),
    atom("oa", 0, -6.9, "O"), hlab_at(0, -8.9, "H"),
])

# ---------------- S8 crown ----------------
def ring(n, r, label="S", style="sa", beat=0.0, labels=None):
    out = []
    pts = []
    for k in range(n):
        rr = r + (beat if k % 2 else 0)
        a = 90 + 360*k/n
        pts.append((rr*math.cos(math.radians(a)), rr*math.sin(math.radians(a))))
    for k in range(n):
        out.append(bond(pts[k][0], pts[k][1], pts[(k+1) % n][0], pts[(k+1) % n][1]))
    for k, p in enumerate(pts):
        out.append(atom(style, p[0], p[1], (labels[k] if labels else label)))
    return "\n".join(out)

s8 = ring(8, 4.6, beat=0.7)
s8 += "\n" + r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-6.6) {crown ring: S--S 205 pm, angle 108$^\circ$};"

s6 = ring(6, 4.3)
s6 += "\n" + r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-6.2) {chair ring (minor allotrope)};"

# ---------------- oxoacids ----------------
def oxo(kind):
    o = []
    if kind == "H2SO3":
        o += [dbond(0, 0, 0, 6.0), bond(0, 0, -5.4, -2.4), bond(0, 0, 5.4, -2.4)]
        o += [atom("sa", 0, 0, "S"), atom("oa", 0, 6.9, "O"),
              atom("oa", -6.3, -2.8, "O"), hlab_at(-8.2, -4.3, "H"),
              atom("oa", 6.3, -2.8, "O"), hlab_at(8.2, -4.3, "H")]
    elif kind == "H2SO4":
        o += [dbond(0, 0, 0, 6.0), dbond(0, 0, 0, -6.0), bond(0, 0, -6.2, 0), bond(0, 0, 6.2, 0)]
        o += [atom("sa", 0, 0, "S"), atom("oa", 0, 6.9, "O"), atom("oa", 0, -6.9, "O"),
              atom("oa", -7.1, 0, "O"), hlab_at(-9.2, 0, "H"),
              atom("oa", 7.1, 0, "O"), hlab_at(9.2, 0, "H")]
    elif kind == "H2S2O5":
        o += [bond(-4.0, 0, 0, 0), bond(0, 0, 4.0, 0),
              dbond(-4.0, 0, -4.0, 5.4), bond(-4.0, 0, -6.6, -3.6),
              dbond(4.0, 0, 4.0, 5.4), bond(4.0, 0, 6.6, -3.6)]
        o += [atom("oa", 0, 0, "O"), atom("sa", -4.0, 0, "S"), atom("sa", 4.0, 0, "S"),
              atom("oa", -4.0, 6.3, "O"),
              atom("oa", -7.5, -4.1, "O"), hlab_at(-9.4, -5.2, "H"),
              atom("oa", 4.0, 6.3, "O"),
              atom("oa", 7.5, -4.1, "O"), hlab_at(9.4, -5.2, "H")]
    elif kind == "H2S2O7":
        o += [bond(-4.2, 0, 0, 0), bond(0, 0, 4.2, 0),
              dbond(-4.2, 0, -4.2, 4.8), dbond(-4.2, 0, -4.2, -4.8), bond(-4.2, 0, -7.6, 0),
              dbond(4.2, 0, 4.2, 4.8), dbond(4.2, 0, 4.2, -4.8), bond(4.2, 0, 7.6, 0)]
        o += [atom("oa", 0, 0, "O"), atom("sa", -4.2, 0, "S"), atom("sa", 4.2, 0, "S"),
              atom("oa", -4.2, 5.7, "O"), atom("oa", -4.2, -5.7, "O"),
              atom("oa", -8.5, 0, "O"), hlab_at(-10.4, 0, "H"),
              atom("oa", 4.2, 5.7, "O"), atom("oa", 4.2, -5.7, "O"),
              atom("oa", 8.5, 0, "O"), hlab_at(10.4, 0, "H")]
    elif kind == "H2S2O8":
        o += [bond(-5.0, 0, -2.2, 0), bond(-2.2, 0, 2.2, 0), bond(2.2, 0, 5.0, 0),
              dbond(-5.0, 0, -5.0, 4.4), dbond(-5.0, 0, -5.0, -4.4), bond(-5.0, 0, -7.8, 0),
              dbond(5.0, 0, 5.0, 4.4), dbond(5.0, 0, 5.0, -4.4), bond(5.0, 0, 7.8, 0)]
        o += [atom("oa", -2.2, 0, "O"), atom("oa", 2.2, 0, "O"),
              atom("sa", -5.0, 0, "S"), atom("sa", 5.0, 0, "S"),
              atom("oa", -5.0, 5.3, "O"), atom("oa", -5.0, -5.3, "O"),
              atom("oa", -8.7, 0, "O"), hlab_at(-10.6, 0, "H"),
              atom("oa", 5.0, 5.3, "O"), atom("oa", 5.0, -5.3, "O"),
              atom("oa", 8.7, 0, "O"), hlab_at(10.6, 0, "H")]
    elif kind == "H2S2O4":
        o += [bond(-4.0, 0, 4.0, 0), dbond(-4.0, 0, -4.0, 5.0), bond(-4.0, 0, -6.6, -3.2),
              dbond(4.0, 0, 4.0, 5.0), bond(4.0, 0, 6.6, -3.2)]
        o += [atom("sa", -4.0, 0, "S"), atom("sa", 4.0, 0, "S"),
              atom("oa", -4.0, 5.9, "O"),
              atom("oa", -7.5, -3.7, "O"), hlab_at(-9.2, -4.8, "H"),
              atom("oa", 4.0, 5.9, "O"),
              atom("oa", 7.5, -3.7, "O"), hlab_at(9.2, -4.8, "H")]
    return "\n".join(o)

acids = {k: oxo(k) for k in ["H2SO3", "H2SO4", "H2S2O5", "H2S2O7", "H2S2O8", "H2S2O4"]}

# ---------------- emit test document ----------------
doc = r"""\documentclass[9pt]{extarticle}
\usepackage[a4paper,left=8mm,right=8mm,top=8mm,bottom=8mm]{geometry}
\usepackage{fontspec}
\setmainfont{Noto Sans}[Scale=0.85]
\usepackage{tikz}
\usetikzlibrary{arrows.meta}
\usepackage[table]{xcolor}
\usepackage[most]{tcolorbox}
\usepackage{amsmath}
\usepackage{multicol}
\definecolor{ink}{HTML}{1C1C1C}
\definecolor{muted}{HTML}{6B7280}
\definecolor{cPurple}{HTML}{6D28A8}
\definecolor{cTeal}{HTML}{0F766E}
\definecolor{cRed}{HTML}{B3261E}
\definecolor{cOrange}{HTML}{C2410C}
\definecolor{cGreen}{HTML}{2E7D4F}
\definecolor{navy}{HTML}{12304A}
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
\newcommand{\panel}[2]{\begin{tcolorbox}[enhanced,colback=white,colframe=navy!35,boxrule=0.4pt,arc=0.6mm,left=1.2mm,right=1.2mm,top=1mm,bottom=1mm]{\bfseries\fontsize{7}{8}\selectfont\color{navy}#1}\par\vspace{0.6mm}\centering #2\end{tcolorbox}}
\begin{document}
\begin{multicols}{3}
"""
panels = [
    ("DIAMOND", diamond), ("GRAPHITE", gr), ("C60 BUCKYBALL", c60),
    ("CO2", co2), ("SiO2 RING", si), ("SILICONE", sili),
    ("P4 WHITE", p4), ("RED P", redp), ("BLACK P", blp),
    ("P4O6", p4o6), ("P4O10", p4o10), ("PCl5", pcl5),
    ("PCl3", pcl3), ("H3PO4", h3po4), ("S8 CROWN", s8),
    ("S6", s6), ("H2SO3", acids["H2SO3"]), ("H2SO4", acids["H2SO4"]),
    ("H2S2O5", acids["H2S2O5"]), ("H2S2O7", acids["H2S2O7"]), ("H2S2O8", acids["H2S2O8"]),
    ("H2S2O4", acids["H2S2O4"]),
]
for title, code in panels:
    doc += r"\panel{%s}{\begin{tikzpicture}[x=1mm,y=1mm]" % title + "\n" + code + "\n" + r"\end{tikzpicture}}" + "\n\n"
doc += r"""\end{multicols}
\end{document}
"""
io.open(os.path.join(HERE, "structs.tex"), "w", encoding="utf-8").write(doc)
print("written", len(doc))


import json
figs = dict(diamond=diamond, graphite=gr, c60=c60, co2=co2, sio2=si, silicone=sili,
            p4=p4, redp=redp, blackp=blp, p4o6=p4o6, p4o10=p4o10, pcl3=pcl3,
            pcl5=pcl5, h3po4=h3po4, s8=s8, s6=s6)
figs.update(acids)
json.dump(figs, io.open(os.path.join(HERE, "figs.json"), "w"), indent=1)
print("figs dumped")
