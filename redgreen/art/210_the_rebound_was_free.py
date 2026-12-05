"""Regression to the mean: after an extreme month, the next one is closer to normal with or without a fix."""
from redgreen.draw import *

TITLE = "The rebound was free"
CAPTION = "After the worst month, any fix looks like it worked."
THEME = "thinking"
ALT = ("Twelve white monthly bars around a grey average line. After the lowest bar, a dashed red flag labelled "
       "fix stands on the next, ordinary bar. A solid green arrow rises from the low bar back to the average.")

VALS = [62, 48, 57, 66, 52, 60, 22, 55, 64, 50, 58, 61]


def draw():
    base, scale, x0, w, step = 790, 6.2, 110, 50, 72
    avg = base - 56 * scale
    b = line(110, base, 990, base, MUTE, HAIR)
    for i, v in enumerate(VALS):
        x = x0 + i * step
        b += rect(x, base - v * scale, w, v * scale, W, MID)
    b += line(90, avg, 990, avg, MUTE, HAIR)
    b += label(100, avg - 20, "average", MUTE, anchor="start")
    low = x0 + 6 * step + w / 2
    nxt = x0 + 7 * step + w / 2
    top_next = base - VALS[7] * scale
    b += flag(nxt, top_next - 12, 170, R, dash=True)
    b += label(nxt + 120, top_next - 140, "fix", R, anchor="start")
    b += arrow(low, base - VALS[6] * scale - 20, low, avg + 18, G, BOLD)
    b += dot(low, base - VALS[6] * scale - 20, 12, G)
    b += label(low, base + 50, "back to average", G)
    return b
