"""A small session that happens beats a big one that does not."""
from redgreen.draw import *

TITLE = "Ten minutes counts"
CAPTION = "The skipped workout was an hour. The walk was ten."
THEME = "health"
ALT = ("A week of seven columns, twice. Top: seven tall dashed red outlines, planned 60 minutes, all empty, "
       "totalling 0. Bottom: seven short solid green bars, done 10 minutes, stacking up to a tall 70 total.")

K = 3.2            # px per minute
XS = [130 + i * 80 for i in range(7)]
BAR = 46
TOTAL_X = 860


def draw():
    b = ""
    # The trap: the hour that keeps not happening.
    base = 450
    for x in XS:
        b += poly([(x, base), (x, base - 60 * K), (x + BAR, base - 60 * K), (x + BAR, base)], R, MID, dash=True)
    b += line(X0 + 20, base, 690, base, MUTE, HAIR)
    b += label(XS[0] - 6, base - 60 * K - 26, "planned 60", R, anchor="start")
    b += arrow(724, base - 40, 780, base - 40, MUTE, HAIR)
    b += line(TOTAL_X - 50, base, TOTAL_X + 50, base, R, BOLD)
    b += label(TOTAL_X, base - 34, "0 min", R)
    # What works: ten minutes, every day, piling up.
    base = 820
    step = 10 * K
    for x in XS:
        b += rect(x, base - step + 5, BAR, step - 10, G, MID, fill=G)
    b += line(X0 + 20, base, 690, base, MUTE, HAIR)
    b += label(XS[0] - 6, base - step - 30, "done 10", G, anchor="start")
    b += arrow(724, base - 40, 780, base - 40, MUTE, HAIR)
    for i in range(7):
        b += rect(TOTAL_X - 50, base - (i + 1) * step + 5, 100, step - 10, G, MID, fill=G)
    b += label(TOTAL_X, base - 70 * K - 30, "70 min", G)
    return b
