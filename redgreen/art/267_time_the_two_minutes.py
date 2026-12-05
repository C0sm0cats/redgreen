"""Brushing by feel stops well short of the two minutes it feels like."""
from redgreen.draw import *

TITLE = "Time the two minutes"
CAPTION = "By feel, two minutes of brushing is forty-five seconds."
THEME = "health"
ALT = ("Two timer dials split into four quarters, a toothbrush in each. Left: a dashed red arc covers only the first 45 seconds, labelled "
       "by feel. Right: a solid green ring runs the full two minutes, labelled timed.")


def dial(cx, cy, r):
    b = circle(cx, cy, r, DIM, HAIR)
    for dx, dy in ((0, -1), (1, 0), (0, 1), (-1, 0)):
        b += line(cx + dx * (r - 34), cy + dy * (r - 34), cx + dx * (r - 18), cy + dy * (r - 18), MUTE, HAIR)
    return b


def brush(cx, cy):
    """A toothbrush lying flat, bristles up."""
    b = rect(cx - 90, cy, 130, 18, W, MID, fill=W, r=9)
    b += rect(cx + 40, cy - 2, 52, 22, W, MID, fill=W, r=6)
    for i in range(4):
        x = cx + 48 + i * 12
        b += line(x, cy - 10, x, cy - 30, W, HAIR)
    return b


def draw():
    r = 180
    lx, rx, cy = 295, 785, 460
    b = dial(lx, cy, r)
    b += arc(lx, cy, r, 0, 135, R, BOLD, dash=True)
    b += brush(lx, cy)
    b += label(lx, cy + r + 90, "by feel · 0:45", R)
    b += dial(rx, cy, r)
    b += circle(rx, cy, r, G, BOLD)
    b += brush(rx, cy)
    b += label(rx, cy + r + 90, "timed · 2:00", G)
    return b
