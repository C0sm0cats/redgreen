"""How certain you feel is a reading of your mood; only the evidence measures the claim."""
from redgreen.draw import *

TITLE = "Sure is a feeling"
CAPTION = "Confidence measures your mood, not the evidence."
THEME = "thinking"
ALT = ("Two large half-dial gauges, sure and evidence: sure pinned at full in dashed red, evidence near empty "
       "in white, 95 points of mood between them. Below, one solid green gauge with two needles side by side at "
       "half, labelled sure equals evidence, and a tick.")

R_ = 188
XS = (300, 780)


def gauge(cx, cy, v, color, dash, r=R_, needles=1):
    """A half dial; v from 0 (left) to 1 (right). `needles=2` draws two needles side by side."""
    a = -90 + 180 * v
    sa, ca = math.sin(math.radians(a)), math.cos(math.radians(a))
    tip = (cx + (r - 34) * sa, cy - (r - 34) * ca)
    b = arc(cx, cy, r, a, 90, DIM, MID) if v < 0.99 else ""
    b += arc(cx, cy, r, -90, a, color, BOLD, dash)
    if needles == 1:
        b += line(cx, cy, *tip, W, MID)
    else:   # offset perpendicular to the needle
        for k in (-8, 8):
            ox, oy = k * ca, k * sa
            b += line(cx + ox, cy + oy, tip[0] + ox, tip[1] + oy, W, MID)
    return b + dot(cx, cy, 13, W)


def draw():
    b = label(XS[0], 238, "sure", MUTE) + label(XS[1], 238, "evidence", MUTE)
    top, bottom = 470, 780
    b += gauge(XS[0], top, 1.0, R, True) + gauge(XS[1], top, 0.08, W, False)
    b += label(XS[0], top + 54, "100%", R) + label(XS[1], top + 54, "5%", W)
    b += label(CX, top + 112, "95 points of mood", R)
    # What it should be: the two needles agree.
    b += gauge(CX, bottom, 0.5, G, False, r=150, needles=2)
    b += label(CX, bottom + 54, "sure = evidence", G)
    b += check(CX + 230, bottom - 70, 70, G)
    return b
