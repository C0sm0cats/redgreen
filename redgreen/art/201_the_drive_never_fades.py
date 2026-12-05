"""People adapt to a smaller home within months; the daily strain of a long commute does not wear off."""
from redgreen.draw import *

TITLE = "The drive never fades"
CAPTION = "A small flat stops bothering you. The drive never does."
THEME = "life"
ALT = ("A chart of daily annoyance over twelve months. Two lines start at the same height. A dashed red line, "
       "the far house with a one-hour drive, stays level all year. A solid green curve, the small flat in "
       "town, sinks close to zero within four months.")


def house(x, y, s, color, dash=False):
    """A house icon, base centred on (x, y), `s` px wide."""
    w, h, roof = s, s * 0.7, s * 0.5
    return poly([(x - w / 2, y), (x - w / 2, y - h), (x, y - h - roof), (x + w / 2, y - h), (x + w / 2, y)],
                color, MID, dash=dash, close=True)


def draw():
    x0, x1, base, top = 300, 960, 780, 420
    x = lambda m: x0 + (x1 - x0) * m / 12
    b = poly([(x0, 250), (x0, base), (x1 + 20, base)], MUTE, HAIR)
    b += label(x0 + 20, 262, "annoyance, daily", MUTE, anchor="start", bg=False)
    for m in range(1, 13):
        b += line(x(m), base, x(m), base + 14, MUTE, HAIR)
    b += label(x1 + 20, 838, "12 months", MUTE, anchor="end", bg=False)
    # The trap: the big house far out. The drive costs the same on day 300 as on day 1.
    b += house(170, top + 70, 130, R, dash=True)
    b += line(x0, top, x1, top, R, BOLD, dash=True)
    b += label(x1, top - 36, "1 h drive", R, anchor="end")
    # What works: the small flat near work. The cramped feeling wears off.
    b += house(170, 720, 80, G)
    pts = [(x(m / 10), base - (base - top) * (0.06 + 0.94 * 0.5 ** (m / 10 / 1.2))) for m in range(121)]
    b += poly(pts, G, BOLD)
    b += label(x(7), base - 70, "small flat", G)
    return b
