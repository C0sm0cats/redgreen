"""Iterate over the whole thing instead of perfecting one part at a time."""
import math

from redgreen.draw import *

TITLE = "Rough, then round"
CAPTION = "Finish the whole shape badly before any part well."
THEME = "craft"
ALT = ("Two rows of four passes at drawing a circle. Green: a square, an octagon, a 16-gon, a circle. "
       "Dashed red: a flawless arc that grows slowly and after four passes is still only a third of a circle.")

XS, RADIUS = (175, 415, 655, 895), 88


def ngon(cx, cy, r, sides):
    turn = math.pi / sides
    return [(cx + r * math.sin(turn + 2 * math.pi * i / sides), cy - r * math.cos(turn + 2 * math.pi * i / sides))
            for i in range(sides)]


def draw():
    top, bottom = 335, 640
    b = ""
    for i, x in enumerate(XS):
        if i < 3:
            b += poly(ngon(x, top, RADIUS / math.cos(math.pi / (4 * 2 ** i)), 4 * 2 ** i), G, BOLD, close=True)
        else:
            b += circle(x, top, RADIUS, G, BOLD)
        b += circle(x, bottom, RADIUS, DIM, HAIR)
        b += arc(x, bottom, RADIUS, 0, 30 * (i + 1), R, BOLD, dash=True)
        if i:
            for y in (top, bottom):
                b += arrow(x - 148, y, x - 108, y, MUTE, HAIR)
    b += label(XS[0] - RADIUS, top + 150, "rough all over, 4 passes", G, anchor="start")
    b += label(XS[0] - RADIUS, bottom + 150, "flawless, bit by bit", R, anchor="start")
    return b
