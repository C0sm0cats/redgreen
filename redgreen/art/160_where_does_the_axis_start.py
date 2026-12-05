"""A truncated axis turns noise into drama."""
from redgreen.draw import *

TITLE = "Where does the axis start?"
CAPTION = "Start the axis at 98 and a 1% dip looks like a cliff."
THEME = "thinking"
ALT = ("The same data drawn twice. Left: a y-axis running from 98 to 100, the line in dashed red falling off a cliff "
       "halfway down, marked −1%. Right: a y-axis from 0 to 100, the line in solid green near the top, its −1% dip barely visible.")

DATA = [99.9, 100.0, 99.85, 99.95, 99.0, 99.05]
TOP, BOT = 260, 720


def chart(x0, x1, lo, color, dash):
    b = poly([(x0, TOP - 20), (x0, BOT), (x1, BOT)], MUTE, HAIR)
    b += label(x0 - 16, TOP + 11, "100", MUTE, anchor="end")
    b += label(x0 - 16, BOT + 11, n(lo), MUTE, anchor="end")
    step = (x1 - 30 - x0 - 30) / (len(DATA) - 1)
    pts = [(x0 + 30 + i * step, BOT - (v - lo) / (100 - lo) * (BOT - TOP)) for i, v in enumerate(DATA)]
    return b + poly(pts, color, BOLD, dash)


def draw():
    # The trap: zoomed in until a wobble is a fall.
    b = chart(180, 500, 98, R, True)
    b += label(440, 560, "−1%", MUTE)
    b += label(340, 800, "axis from 98", R)
    # What works: the honest baseline.
    b += chart(660, 980, 0, G, False)
    b += label(920, 320, "−1%", MUTE)
    b += label(820, 800, "axis from 0", G)
    return b
