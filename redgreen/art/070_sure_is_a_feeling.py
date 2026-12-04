"""How certain you feel is a reading of your mood; only the evidence measures the claim."""
from redgreen.draw import *

TITLE = "Sure is a feeling"
CAPTION = "Confidence measures your mood, not the evidence."
THEME = "thinking"
ALT = ("Two rows of paired half-dial gauges, one sure and one evidence. Top row in dashed red: sure pinned at "
       "full, evidence near empty, and a cross. Bottom row in solid green: both needles at half, and a tick.")

R_ = 120
XS = (300, 640)


def gauge(cx, cy, v, color, dash):
    """A half dial; v from 0 (left) to 1 (right)."""
    a = -90 + 180 * v
    tip = (cx + (R_ - 34) * math.sin(math.radians(a)), cy - (R_ - 34) * math.cos(math.radians(a)))
    b = arc(cx, cy, R_, a, 90, DIM, MID) if v < 0.99 else ""
    b += arc(cx, cy, R_, -90, a, color, BOLD, dash)
    return b + line(cx, cy, *tip, W, MID) + dot(cx, cy, 13, W)


def draw():
    b = label(XS[0], 238, "sure", MUTE) + label(XS[1], 238, "evidence", MUTE)
    top, bottom = 440, 770
    b += gauge(XS[0], top, 1.0, R, True) + gauge(XS[1], top, 0.08, R, True)
    b += label(XS[0], top + 54, "100%", R) + label(XS[1], top + 54, "5%", R)
    b += cross(900, top - 50, 64, R)
    b += gauge(XS[0], bottom, 0.5, G, False) + gauge(XS[1], bottom, 0.5, G, False)
    b += label(XS[0], bottom + 54, "50%", G) + label(XS[1], bottom + 54, "50%", G)
    b += check(900, bottom - 50, 80, G)
    return b
