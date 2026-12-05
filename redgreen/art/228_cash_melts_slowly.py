"""Inflation shrinks idle cash a little every year; the losses are invisible until they are large."""
from redgreen.draw import *

TITLE = "Cash melts slowly"
CAPTION = "At 3% inflation, idle cash loses a third in thirteen years."
THEME = "money"
ALT = ("Two coin stacks on a baseline. Year 0: a full white stack. Year 13: a white stack two thirds as tall, its missing third "
       "a dashed red outline. A dashed red line slopes between their tops; a solid green line runs level at the full height.")

BASE, H0, SW = 780, 440, 150
X_A, X_B = 110, 740
KEEP = 1 / 1.03 ** 13  # 0.68


def coins(x, h):
    b = rect(x, BASE - h, SW, h, W, MID, fill=W)
    for y in range(BASE - 40, int(BASE - h) + 20, -40):
        b += line(x + 6, y, x + SW - 6, y, BG, MID)
    return b


def draw():
    b = line(X_A - 20, BASE, X_B + SW + 20, BASE, MUTE, HAIR)
    b += coins(X_A, H0)
    b += coins(X_B, H0 * KEEP)
    b += rect(X_B, BASE - H0, SW, H0 * (1 - KEEP), R, MID, dash=True)
    top_a, top_b = BASE - H0, BASE - H0 * KEEP
    b += line(X_A + SW + 20, top_a + 6, X_B - 20, top_b, R, BOLD, dash=True)
    b += line(X_A + SW + 20, top_a, X_B - 20, top_a, G, BOLD)
    b += label((X_A + X_B + SW) / 2, top_a - 34, "invested at 3%: level", G)
    b += label(560, 515, "idle −32%", R)
    b += label(X_A + SW / 2, BASE + 48, "year 0", MUTE)
    b += label(X_B + SW / 2, BASE + 48, "year 13", MUTE)
    return b
