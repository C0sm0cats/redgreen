"""Profile before optimising: intuition about where the time goes is usually wrong."""
from redgreen.draw import *

TITLE = "Measure, then cut"
CAPTION = "The slow part is rarely the part you suspected."
THEME = "engineering"
ALT = ("A bar chart of time spent in four steps: parse, query, render, log. Query towers over the rest. "
       "A dashed red arrow labelled suspect, 10%, points at the small parse bar; a solid green arrow labelled measured, 70%, "
       "points at the tall query bar.")

BASE = 760
BARS = (("parse", 70), ("query", 500), ("render", 110), ("log", 40))
BW, X_FIRST, STEP = 130, 150, 215


def draw():
    b = line(X0 + 30, BASE, X1 - 10, BASE, MUTE, HAIR)
    tops = []
    for i, (name, h) in enumerate(BARS):
        x = X_FIRST + i * STEP
        b += rect(x, BASE - h, BW, h, W, MID, fill=W)
        b += label(x + BW / 2, BASE + 50, name, MUTE)
        tops.append((x + BW / 2, BASE - h))
    (px, py), (qx, qy) = tops[0], tops[1]
    b += arrow(px, 470, px, py - 30, R, BOLD, dash=True)
    b += label(px, 436, "suspect · 10%", R)
    b += arrow(qx + 250, qy + 40, qx + BW / 2 + 28, qy + 40, G, BOLD)
    b += label(qx + 280, qy + 51, "measured · 70%", G, anchor="start")
    return b
