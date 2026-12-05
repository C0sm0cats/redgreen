"""Past a few replies, an email thread costs more than the call it is avoiding."""
from redgreen.draw import *

TITLE = "Call after the third reply"
CAPTION = "Fourteen emails, or one four-minute call."
THEME = "work"
ALT = ("Top: two people, one above the other, with a dashed red line zigzagging fourteen envelopes between their rows. "
       "Bottom: the same two people joined by one short solid green line labelled 4 min.")


def envelope(x, y):
    return rect(x - 26, y - 18, 52, 36, W, HAIR, fill=BG) + poly([(x - 26, y - 18), (x, y + 2), (x + 26, y - 18)], W, HAIR)


def draw():
    # the thread: fourteen replies bouncing back and forth over three days
    a, c = 298, 505
    pts = [(200 + i * 55, a if i % 2 == 0 else c) for i in range(15)]
    b = fig(120, a + 58, "stand", 150) + fig(120, c + 58, "stand", 150)
    b += poly(pts, R, MID, dash=True)
    b += "".join(envelope(x, y) for x, y in pts[1:])
    b += label(CX, 600, "14 emails · 3 days", R)
    # the call: same two people, one short line
    b += fig(340, 830, "stand", 160) + fig(740, 830, "stand", 160, flip=True)
    b += line(410, 730, 670, 730, G, BOLD)
    b += label(CX, 700, "1 call · 4 min", G)
    return b
