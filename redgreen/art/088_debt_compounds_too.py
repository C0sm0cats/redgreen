"""Compound interest is symmetric: the same curve that grows savings grows debt."""
from redgreen.draw import *

TITLE = "Debt compounds too"
CAPTION = "Interest works for whoever is on the right side of it."
THEME = "money"
ALT = ("A chart with a horizontal zero line. Above it, a solid green curve bends ever more steeply upward, "
       "labelled owned. Below it, a dashed red mirror image bends ever more steeply downward, labelled owed.")


def curve(sign, x0=170, x1=960, y0=525, amp=290, k=3.2, steps=40):
    pts = []
    for i in range(steps + 1):
        t = i / steps
        v = (math.exp(k * t) - 1) / (math.exp(k) - 1)
        pts.append((x0 + t * (x1 - x0), y0 - sign * amp * v))
    return pts


def draw():
    y0 = 525
    b = line(132, 225, 132, 825, MUTE, HAIR)
    b += line(132, y0, 990, y0, MUTE, HAIR)
    b += label(112, y0 + 11, "0", MUTE, anchor="end")
    b += poly(curve(-1), R, BOLD, dash=True)
    b += poly(curve(1), G, BOLD)
    b += dot(170, y0, 14, W)
    b += label(990, y0 + 52, "years", MUTE, anchor="end")
    b += label(760, 290, "owned", G, anchor="end")
    b += label(760, 790, "owed", R, anchor="end")
    return b
