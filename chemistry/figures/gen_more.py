import json, math, io, os

HERE = os.path.dirname(os.path.abspath(__file__))

p = os.path.join(HERE, "figs.json")
figs = json.load(io.open(p, encoding="utf-8"))


def atom(style, x, y, label):
    return r"\node[%s] at (%.2f,%.2f) {%s};" % (style, x, y, label)


def bond(x1, y1, x2, y2, style="stb"):
    return r"\draw[%s] (%.2f,%.2f) -- (%.2f,%.2f);" % (style, x1, y1, x2, y2)


def dbond(x1, y1, x2, y2, off=0.42, style="stb"):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy)
    px, py = -dy/L*off, dx/L*off
    return bond(x1+px, y1+py, x2+px, y2+py, style) + "\n" + bond(x1-px, y1-py, x2-px, y2-py, style)


def tbond(x1, y1, x2, y2, off=0.5, style="stb"):
    dx, dy = x2-x1, y2-y1
    L = math.hypot(dx, dy)
    px, py = -dy/L*off, dx/L*off
    out = [bond(x1, y1, x2, y2, style)]
    for s in (1, -1):
        out.append(bond(x1+s*px, y1+s*py, x2+s*px, y2+s*py, style))
    return "\n".join(out)


# ---------------- CO ----------------
co = "\n".join([
    tbond(-5.2, 0, 4.4, 0),
    atom("ca", -6.2, 0, "C"), atom("oa", 5.4, 0, "O"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-2.7) {113 pm; linear, $sp$};",
])

# ---------------- SiC ----------------
sic = []
v = [(0, 6.4), (-5.4, -3.4), (5.4, -3.4), (0, -6.2)]
for x, y in v:
    sic.append(bond(0, 0, x, y))
sic.append(atom("sia", 0, 0, "Si"))
for x, y in v:
    sic.append(atom("ca", x, y, "C"))
sic = "\n".join(sic)

# ---------------- silicate ----------------
sil = []
v = [(0, 6.4), (-5.4, -3.4), (5.4, -3.4), (0, -6.2)]
for x, y in v:
    sil.append(bond(0, 0, x, y))
for x, y in v:
    sil.append(atom("oa", x, y, "O"))
sil.append(atom("sia", 0, 0, "Si"))
sil.append(r"\node[font=\fontsize{4.4}{5.2}\selectfont,text=navy] at (7.6,0.8) {\ch{SiO4^4-}};")
sil = "\n".join(sil)

# ---------------- PH3 ----------------
ph3 = "\n".join([
    bond(0, 1.2, -5.6, -3.4), bond(0, 1.2, 5.6, -3.4), bond(0, 1.2, 0, -5.2),
    atom("pa", 0, 1.2, "P"),
    atom("ha", -6.4, -3.9, "H"), atom("ha", 6.4, -3.9, "H"), atom("ha", 0, -6.0, "H"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,4.2) {lone pair; pyramidal};",
])

# ---------------- N2O ----------------
n2o = "\n".join([
    tbond(-5.0, 0, 0, 0),
    bond(0, 0, 4.6, 0),
    atom("oa", -6.0, 0, "N"), atom("oa", 0, 0, "N"), atom("oa", 5.6, 0, "O"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-2.6) {linear, $sp$; N=N=O resonance};",
])

# ---------------- NO2 ----------------
no2 = "\n".join([
    dbond(0, 0, -5.0, -3.2), bond(0, 0, 5.0, -3.2),
    atom("oa", 0, 0, "N"), atom("oa", -5.8, -3.7, "O"), atom("oa", 5.8, -3.7, "O"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-5.4) {bent, 134$^\circ$; one odd electron};",
])

# ---------------- NO3- ----------------
no3 = []
pts = [(0, 5.6), (-4.9, -2.8), (4.9, -2.8)]
for x, y in pts:
    no3.append(dbond(0, 0, x, y))
for x, y in pts:
    no3.append(atom("oa", x, y, "O"))
no3.append(atom("oa", 0, 0, "N"))
no3.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-5.2) {trigonal planar, 120$^\circ$; resonance};")
no3 = "\n".join(no3)

# ---------------- SO2 ----------------
so2 = "\n".join([
    dbond(0, 0, -5.0, -3.2), dbond(0, 0, 5.0, -3.2),
    atom("sa", 0, 0, "S"), atom("oa", -5.8, -3.7, "O"), atom("oa", 5.8, -3.7, "O"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-5.4) {bent, 119$^\circ$; two equal S=O};",
])

# ---------------- SO3 ----------------
so3 = []
pts = [(0, 5.6), (-4.9, -2.8), (4.9, -2.8)]
for x, y in pts:
    so3.append(dbond(0, 0, x, y))
for x, y in pts:
    so3.append(atom("oa", x, y, "O"))
so3.append(atom("sa", 0, 0, "S"))
so3.append(r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-5.2) {trigonal planar, 120$^\circ$};")
so3 = "\n".join(so3)

# ---------------- S2O3 2- ----------------
s2o3 = "\n".join([
    bond(0, 0, 0, 5.4), bond(0, 0, -5.0, -2.8), bond(0, 0, 5.0, -2.8), bond(0, 0, 0, -5.4),
    atom("sa", 0, 0, "S"),
    atom("oa", 0, 6.3, "O"), atom("oa", -5.9, -3.3, "O"), atom("oa", 5.9, -3.3, "O"),
    atom("sa", 0, -6.3, "S"),
    r"\node[font=\fontsize{4.4}{5}\selectfont,text=navy] at (0,-8.2) {\ch{S2O3^2-}};",
])

# ---------------- H2SO5 ----------------
h2so5 = "\n".join([
    dbond(0, 0, 0, 5.6), dbond(0, 0, 0, -5.6), bond(0, 0, -5.6, 0),
    bond(0, 0, 5.6, 0), bond(5.6, 0, 8.8, 2.5),
    atom("sa", 0, 0, "S"), atom("oa", 0, 6.5, "O"), atom("oa", 0, -6.5, "O"),
    atom("oa", -6.6, 0, "O"), atom("ha", -8.6, 0, "H"),
    atom("oa", 6.5, 0, "O"), atom("oa", 9.7, 3.0, "O"), atom("ha", 11.5, 4.5, "H"),
    r"\node[font=\fontsize{4.2}{5}\selectfont,text=muted] at (0,-8.6) {Caro's acid: one O--O, one S--OH};",
])

figs.update(co=co, sic=sic, silicate=sil, ph3=ph3, n2o=n2o, no2=no2, no3=no3,
            so2=so2, so3=so3, s2o3=s2o3, h2so5=h2so5)
json.dump(figs, io.open(p, "w"), indent=1)
print("added", len(figs), "figures")
