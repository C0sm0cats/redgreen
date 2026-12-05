"""Rare per person is common per planet."""
from redgreen.draw import *

TITLE = "One in a million, daily"
CAPTION = "Eight billion people: one in a million is 8,000 a day."
THEME = "thinking"
ALT = ("Left: one white dot inside a dashed red ring, labelled one in a million. Right: a large globe "
       "circle sprinkled with dozens of solid green dots, labelled 8,000 today.")

GX, GY, GR = 720, 500, 250


def draw():
    # the trap: picturing one person
    b = circle(230, 480, 110, R, BOLD, dash=True) + dot(230, 480, 18, W)
    b += label(230, 670, "1 in a million", R)
    # what works: the whole planet, today
    b += circle(GX, GY, GR, W, MID)
    b += path(f"M{GX} {GY - GR} C{GX - 150} {GY - 150} {GX - 150} {GY + 150} {GX} {GY + GR}", DIM, HAIR)
    b += path(f"M{GX} {GY - GR} C{GX + 150} {GY - 150} {GX + 150} {GY + 150} {GX} {GY + GR}", DIM, HAIR)
    b += line(GX - GR, GY, GX + GR, GY, DIM, HAIR)
    seed = 7
    placed = []
    while len(placed) < 46:
        seed = (seed * 1103515245 + 12345) % 2 ** 31
        px = GX - GR + 30 + seed % (2 * GR - 60)
        seed = (seed * 1103515245 + 12345) % 2 ** 31
        py = GY - GR + 30 + seed % (2 * GR - 60)
        if math.hypot(px - GX, py - GY) < GR - 30 and all(math.hypot(px - a, py - c) > 44 for a, c in placed):
            placed.append((px, py))
    b += "".join(dot(px, py, 10, G) for px, py in placed)
    b += label(GX, 820, "8,000 today", G)
    return b
