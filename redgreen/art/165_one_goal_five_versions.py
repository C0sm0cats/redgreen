"""A goal everyone nods at is five goals until somebody writes it down."""
from redgreen.draw import *

TITLE = "One goal, five versions"
CAPTION = "Five people agreed on the goal until it was written."
THEME = "teams"
ALT = ("Two rows of five cards. Top: each card holds a different dashed red shape, a circle, a triangle, "
       "a square, a diamond and a hexagon. Bottom, after one rewrite: five identical solid green triangles.")

CW, CH, GAP, LEFT = 150, 180, 30, 105


def shape(kind, cx, cy, color, dash, fill=None):
    r = 48
    if kind == "circle":
        return circle(cx, cy, r, color, MID, dash, fill)
    pts = {"tri": [(0, -r), (r, r * .8), (-r, r * .8)],
           "square": [(-r * .85, -r * .85), (r * .85, -r * .85), (r * .85, r * .85), (-r * .85, r * .85)],
           "diamond": [(0, -r * 1.1), (r * .8, 0), (0, r * 1.1), (-r * .8, 0)],
           "hex": [(r * math.cos(math.radians(a)), r * math.sin(math.radians(a))) for a in range(0, 360, 60)]}[kind]
    return poly([(cx + x, cy + y) for x, y in pts], color, MID, dash, close=True, fill=fill)


def row(top, kinds, color, dash, fill=None):
    b = ""
    for i, k in enumerate(kinds):
        x = LEFT + i * (CW + GAP)
        b += rect(x, top, CW, CH, W, MID, r=12) + shape(k, x + CW / 2, top + CH / 2 + 4, color, dash, fill)
    return b


def draw():
    b = row(210, ("circle", "tri", "square", "diamond", "hex"), R, True)
    b += label(LEFT, 450, "5 people, 5 goals", R, anchor="start")
    b += arrow(CX, 410, CX, 480, MUTE, MID)
    b += label(LEFT + 5 * CW + 4 * GAP, 450, "written once", MUTE, anchor="end")
    b += row(500, ("tri",) * 5, G, False, G)
    b += label(LEFT, 750, "5 people, 1 goal", G, anchor="start")
    return b
