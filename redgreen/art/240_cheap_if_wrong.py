"""Weigh a precaution by what it costs if unneeded against what it saves if needed."""
import math

from redgreen.draw import *

TITLE = "Cheap if wrong"
CAPTION = "A 30% chance of rain is worth carrying 300 grams."
THEME = "thinking"
ALT = ("A balance scale. The left pan rides high, holding a small solid green umbrella labelled 300 g. The right pan "
       "sinks, holding a red figure under dashed red rain, labelled 30% × soaked.")

PIVOT = (540, 580)
HALF, TILT = 330, 11


def draw():
    px, py = PIVOT
    a = math.radians(TILT)
    lx, ly = px - HALF * math.cos(a), py - HALF * math.sin(a)
    rx, ry = px + HALF * math.cos(a), py + HALF * math.sin(a)
    b = line(380, 810, 700, 810, MUTE, HAIR)
    b += poly([(px - 70, 810), (px, py), (px + 70, 810)], W, MID, close=True)
    b += line(lx, ly, rx, ry, W, BOLD)
    b += dot(px, py, 16, W)
    # Pans on top of the ends.
    for x, y in ((lx, ly), (rx, ry)):
        b += line(x, y, x, y - 40, W, MID) + line(x - 95, y - 40, x + 95, y - 40, W, MID)
    # Left: an umbrella, light.
    ux, uy = lx, ly - 40
    b += path(f"M{n(ux - 75)} {n(uy - 120)} A75 75 0 0 1 {n(ux + 75)} {n(uy - 120)} Z", G, MID, fill=G)
    b += path(f"M{n(ux)} {n(uy - 120)} V{n(uy - 22)} A14 14 0 0 1 {n(ux - 28)} {n(uy - 22)}", G, MID)
    b += label(ux, uy - 230, "300 g", G)
    # Right: soaked, heavy.
    fx, fy = rx, ry - 40
    b += fig(fx, fy, "slump", 200, R)
    for i, x in enumerate(range(int(fx) - 80, int(fx) + 100, 40)):
        top = fy - 310 + (i % 2) * 20
        b += line(x, top, x - 12, top + 70, R, MID, dash=True)
    b += label(fx, fy - 340, "30% × soaked", R)
    return b
