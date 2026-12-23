"""Draws assets/header.svg. See the bottom of the file for how to export the PNG."""
import math
from pathlib import Path

W, H = 1600, 720
INK, CREAM, RED, ORANGE, GOLD, TEAL = "#13202c", "#fbecc9", "#df3a1c", "#f2652a", "#ffc23d", "#1f8a8c"
o = []
a = o.append


def rect(x, y, w, h, f, r=0, extra=""):
    a(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{f}" {extra}/>')


def circ(x, y, r, f, extra=""):
    a(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{f}" {extra}/>')


def path(d, f="none", s="none", sw=0, extra=""):
    a(f'<path d="{d}" fill="{f}" stroke="{s}" stroke-width="{sw}" stroke-linejoin="round" stroke-linecap="round" {extra}/>')


def text(x, y, t, size, f, font="DIN Condensed", extra=""):
    a(f'<text x="{x}" y="{y}" font-family="{font}" font-weight="bold" font-size="{size}" fill="{f}" {extra}>{t}</text>')


def gear(cx, cy, r, teeth, f, hole):
    pts = []
    for i in range(teeth):
        for off, rad in ((-.30, r * .8), (-.19, r), (.19, r), (.30, r * .8)):
            t = (i + off) * 2 * math.pi / teeth
            pts.append(f"{cx + rad * math.cos(t):.1f},{cy + rad * math.sin(t):.1f}")
    a(f'<polygon points="{" ".join(pts)}" fill="{f}"/>')
    circ(cx, cy, r * .42, hole)
    circ(cx, cy, r * .16, f)


a(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}">')
a(f'''<defs>
<clipPath id="frame"><rect width="{W}" height="{H}" rx="28"/></clipPath>
<pattern id="dots" width="12" height="12" patternUnits="userSpaceOnUse" patternTransform="rotate(35)"><circle cx="6" cy="6" r="2.6" fill="{RED}"/></pattern>
<linearGradient id="fade" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff"/><stop offset="1" stop-color="#000"/></linearGradient>
<mask id="sunmask"><circle cx="560" cy="300" r="250" fill="url(#fade)"/></mask>
</defs><g clip-path="url(#frame)">''')

# Sky: sunburst and sun
SX, SY = 560, 300
rect(0, 0, W, H, RED)
n = 44
for i in range(0, n, 2):
    t0, t1 = (2 * math.pi * k / n for k in (i, i + 1))
    path(f"M{SX},{SY}L{SX + 1900 * math.cos(t0):.1f},{SY + 1900 * math.sin(t0):.1f}L{SX + 1900 * math.cos(t1):.1f},{SY + 1900 * math.sin(t1):.1f}Z", ORANGE)
circ(SX, SY, 250, GOLD)
rect(0, 0, W, H, "url(#dots)", 0, 'mask="url(#sunmask)" opacity=".55"')

# Smokestacks and smoke
for x, top, puffs in (
    (1104, 146, [(1104, 116, 30), (1066, 92, 40), (1014, 86, 32), (972, 94, 20)]),
    (1238, 122, [(1240, 94, 28), (1210, 62, 40), (1262, 58, 30), (1166, 52, 26)]),
    (1378, 126, [(1380, 96, 32), (1420, 74, 44), (1478, 62, 38), (1526, 70, 24)]),
):
    for px, py, r in puffs:
        circ(px + 5, py + 7, r, INK)
    for px, py, r in puffs:
        circ(px, py, r, CREAM)
    path(f"M{x - 25},{top}L{x + 25},{top}L{x + 34},290L{x - 34},290Z", INK)
    rect(x - 32, top - 8, 64, 18, INK, 3)
    rect(x - 26, top + 20, 52, 11, CREAM)
for x, y, t in ((1048, 102, "{}"), (1216, 72, "&lt;/&gt;"), (1448, 82, "git push")):
    text(x, y, t, 34, RED, "Menlo" if t != "git push" else "DIN Condensed", 'text-anchor="middle"')

# Building: sawtooth roof, then the facade carrying the name
BX, BW, BY, BB = 90, 1420, 262, 520
teeth, tw = 8, BW / 8
for i in range(teeth):
    x = BX + i * tw
    path(f"M{x},{BY + 4}L{x},{BY - 74}L{x + tw},{BY + 4}Z", INK)
    path(f"M{x + 12},{BY - 10}L{x + 12},{BY - 52}L{x + 100},{BY - 10}Z", GOLD)
    for k in (40, 68):
        top = BY - 52 + (k - 12) * 42 / 88
        rect(x + k, top - 2, 5, BY - 8 - top, INK)
rect(BX, BY, BW, BB - BY, INK)
rect(BX - 16, BY - 6, BW + 32, 14, INK, 3)
rect(BX + 14, BY + 14, BW - 28, 4, ORANGE)
for dx, f in ((7, RED), (0, CREAM)):
    text(BX + 46 + dx, 489 + dx, "SOFTWARE FACTORY", 268, f, extra=f'style="font-kerning:none;letter-spacing:5px" textLength="{BW - 92}" lengthAdjust="spacingAndGlyphs"')

# Shop floor under the building
rect(0, BB, W, H - BB, INK)
rect(0, BB, W, 5, ORANGE)
BELT = 640

# Belt
rect(-20, BELT, W + 40, 34, "#2d4154", 17)
rect(-20, BELT, W + 40, 6, CREAM)
for x in range(10, W + 20, 58):
    circ(x, BELT + 20, 10, INK)
    circ(x, BELT + 20, 4, GOLD)
for i in range(-1, 46):
    path(f"M{i * 36},{H}l18,-22h18l-18,22Z", GOLD)


def bulb(x):
    y = BELT - 58
    for t in range(-150, -20, 30):
        r = math.radians(t)
        path(f"M{x + 40 * math.cos(r):.1f},{y + 40 * math.sin(r):.1f}L{x + 52 * math.cos(r):.1f},{y + 52 * math.sin(r):.1f}", s=GOLD, sw=5)
    circ(x, y, 30, GOLD)
    path(f"M{x - 15},{y + 20}h30v14h-30Z", GOLD)
    path(f"M{x - 10},{y + 4}l6,-8 4,8 4,-8 6,8", s=INK, sw=3.5)
    rect(x - 14, y + 36, 28, 7, CREAM, 2)
    rect(x - 14, y + 45, 28, 7, CREAM, 2)
    rect(x - 8, y + 53, 16, 5, CREAM, 2)


def card(x, done):
    rect(x - 34, BELT - 84, 68, 84, CREAM, 5)
    rect(x - 34, BELT - 84, 68, 15, TEAL if done else ORANGE, 5)
    for k in range(3):
        y = BELT - 58 + k * 18
        rect(x - 25, y, 11, 11, INK, 2)
        rect(x - 8, y + 3, 32 - k * 6, 5, INK, 2)
        if done:
            path(f"M{x - 23},{y + 5}l4,4 9,-11", s=GOLD, sw=4)


def code(x):
    rect(x - 48, BELT - 74, 96, 74, "#24384a", 7, f'stroke="{CREAM}" stroke-width="4"')
    for y, segs in ((0, [(0, 20, ORANGE), (26, 30, CREAM)]), (14, [(12, 26, GOLD), (44, 16, CREAM)]), (28, [(12, 14, CREAM), (32, 30, ORANGE)]), (42, [(0, 18, GOLD)])):
        for dx, w, f in segs:
            rect(x - 34 + dx, BELT - 58 + y, w, 6, f, 3)


def app(x, kind):
    rect(x - 62, BELT - 92, 124, 92, CREAM, 8)
    path(f"M{x - 62},{BELT - 72}v-12a8,8 0 0 1 8,-8h108a8,8 0 0 1 8,8v12Z", TEAL)
    for k in range(3):
        circ(x - 50 + k * 12, BELT - 82, 3.6, CREAM)
    if kind == "chart":
        for k, h in enumerate((18, 30, 24, 44)):
            rect(x - 48 + k * 18, BELT - 12 - h, 12, h, ORANGE if k < 3 else RED, 2)
        for k in range(3):
            rect(x + 28, BELT - 58 + k * 16, 24, 6, INK, 3)
    else:
        rect(x - 50, BELT - 62, 28, 50, INK, 3)
        rect(x - 12, BELT - 62, 62, 22, GOLD, 3)
        rect(x - 12, BELT - 32, 28, 20, ORANGE, 3)
        rect(x + 22, BELT - 32, 28, 20, RED, 3)


def arm(x, reach):
    """A robot arm bolted under the building, pointing down at the belt."""
    ex, ey = x + reach, BB + 46
    tx, ty = x + reach * .35, BB + 74
    rect(x - 24, BB, 48, 14, GOLD, 3)
    path(f"M{x},{BB + 10}L{ex},{ey}L{tx},{ty}", s=ORANGE, sw=13)
    circ(x, BB + 12, 10, CREAM)
    circ(ex, ey, 9, CREAM)
    path(f"M{tx - 12},{ty + 16}v-10l12,-8 12,8v10", s=CREAM, sw=6)


bulb(70); bulb(176)
arm(268, 34)
card(372, False); card(462, False)
arm(560, 34)
code(672); code(796)
arm(900, 34)
card(1004, True)
arm(1098, 34)
app(1222, "chart"); app(1376, "grid"); app(1530, "chart")

gear(38, 440, 64, 12, GOLD, INK)
gear(1562, 440, 64, 12, GOLD, INK)
a("</g></svg>")
Path(__file__).with_name("header.svg").write_text("\n".join(o))

# Export (the lettering uses fonts that ship with macOS, so the README uses the PNG):
#   python3 assets/header.py, then screenshot header.svg at 1600x720, 2x, transparent.
