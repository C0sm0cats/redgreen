"""Ship a release to one server before all of them, so a bad one stays small."""
from redgreen.draw import *

TITLE = "One server first"
CAPTION = "Broken on one server is a bug. On twenty, an outage."
THEME = "engineering"
ALT = ("Two grids of twenty servers. Left, released to all: every server drawn in dashed red, 20 of 20 down. "
       "Right, released to one: the first server in dashed red, the other nineteen in solid green.")


def server(x, y, color, dash):
    b = rect(x, y, 60, 84, color, MID, dash)
    return b + line(x + 14, y + 24, x + 46, y + 24, color, HAIR) + line(x + 14, y + 42, x + 46, y + 42, color, HAIR)


def rack(x0, y0, bad):
    b = ""
    for i in range(20):
        x, y = x0 + (i % 5) * 78, y0 + (i // 5) * 104
        b += server(x, y, R, True) if i < bad else server(x, y, G, False)
    return b


def draw():
    b = line(540, 250, 540, 820, DIM, HAIR)
    # The trap: the release goes everywhere at once.
    b += label(286, 262, "release to all", MUTE)
    b += rack(100, 290, 20)
    b += label(286, 760, "20 of 20 down", R)
    # What works: one server finds the bug for the other nineteen.
    b += label(794, 262, "release to one", MUTE)
    b += rack(608, 290, 1)
    b += label(794, 760, "19 never saw it", G)
    return b
