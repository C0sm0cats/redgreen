"""Precision is not accuracy: a tight cluster can be tightly wrong."""
from redgreen.draw import *

TITLE = "Precisely wrong"
CAPTION = "Three decimals on a guess is still a guess."
THEME = "thinking"
ALT = ("Two targets. Left: a tight cluster of red crosses far from the bullseye, labelled precise. "
       "Right: a looser spread of green dots scattered around the bullseye, labelled accurate.")

RAD = 212


def target(cx, cy):
    b = "".join(circle(cx, cy, r, MUTE, HAIR) for r in (RAD, RAD * 2 / 3, RAD / 3))
    return b + dot(cx, cy, 10, W)


def draw():
    cy = 428
    lx, rx = 300, 780
    b = target(lx, cy) + target(rx, cy)
    for dx, dy in ((0, 0), (36, -12), (-26, 22), (14, 36), (-14, -34)):
        b += cross(lx + 118 + dx, cy - 112 + dy, 26, R, MID)
    b += label(lx, cy + RAD + 70, "precise", R)
    b += label(lx, cy + RAD + 120, "41.372", MUTE)
    for dx, dy in ((-64, 30), (38, -80), (78, 34), (-24, -50), (16, 92), (-100, -34), (44, 10)):
        b += dot(rx + dx, cy + dy, 14, G)
    b += label(rx, cy + RAD + 70, "accurate", G)
    b += label(rx, cy + RAD + 120, "about 40", MUTE)
    return b
