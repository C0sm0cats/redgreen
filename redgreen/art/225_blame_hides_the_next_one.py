"""Blaming whoever reports a problem stops the reports, not the problems."""
from redgreen.draw import *

TITLE = "Blame hides the next one"
CAPTION = "Punish the first report and the next five never arrive."
THEME = "teams"
ALT = ("Two charts of incidents per week as grey ghost bars that stay steady. Top: the reported line follows "
       "the bars until a red cross labelled blame, then falls as a dashed red line to zero. Bottom: a solid green line keeps tracking the bars.")

INC = (3, 4, 3, 5, 4, 3, 4, 5, 3, 4)
LEFT, STEP, BW = 130, 86, 44
U = 26  # px per incident


def chart(base, after=None):
    b = line(LEFT - 20, base, LEFT + STEP * len(INC) - 20, base, MUTE, HAIR)
    pts = []
    for i, k in enumerate(INC):
        x = LEFT + i * STEP
        b += rect(x, base - k * U, BW, k * U, DIM, HAIR, fill=DIM)
        pts.append((x + BW / 2, base - k * U))
    return b, pts


def draw():
    # Top: blame in week 5; five weeks follow.
    base = 490
    b, pts = chart(base)
    cut = 4
    b += poly(pts[:cut + 1], W, BOLD) + dot(*pts[cut], 13, W)
    zero = [(pts[cut][0] + STEP * 0.6, base - 14)] + [(x, base - 14) for x, _ in pts[cut + 1:]]
    b += poly([pts[cut]] + zero[:1] + zero, R, BOLD, dash=True)
    b += cross(pts[cut][0], pts[cut][1] - 60, 44, R, BOLD)
    b += label(pts[cut][0] + 44, pts[cut][1] - 49, "blame", R, anchor="start")
    b += label(LEFT + STEP * 9 + BW, base + 50, "0 reported", R, anchor="end")
    # Bottom: no blame.
    base = 790
    c, pts = chart(base)
    b += c + poly(pts, G, BOLD)
    b += label(LEFT + STEP * 9 + BW, base + 44, "all reported", G, anchor="end")
    b += label(LEFT - 20, 240, "incidents vs reported", MUTE, anchor="start")
    return b
