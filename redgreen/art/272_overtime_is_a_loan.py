"""Overtime borrows from the weeks after it, usually at a loss."""
from redgreen.draw import *

TITLE = "Overtime is a loan"
CAPTION = "The sixty-hour week is repaid by two slow ones after it."
THEME = "work"
ALT = ("Weekly hour bars against a grey 45-hour line. Left: dashed red bars of 60, 30 and 30 hours, three weeks totalling 120 useful hours. "
       "Right: three even solid green bars of 45 hours, three weeks totalling 135.")


def draw():
    base, per_h, bw = 760, 7.5, 84
    y45 = base - 45 * per_h
    b = line(100, base, 980, base, W, MID)
    b += line(100, y45, 980, y45, DIM, HAIR)
    b += label(980, y45 - 22, "45 h", MUTE, anchor="end")
    # The trap: one big week, two slow ones to pay it back.
    xs = (120, 250, 380)
    for x, hrs in zip(xs, (60, 30, 30)):
        top = base - hrs * per_h
        b += poly([(x, base), (x, top), (x + bw, top), (x + bw, base)], R, BOLD, dash=True)
    b += label(xs[0] + bw / 2, base - 60 * per_h - 30, "60 h", R)
    b += label((xs[1] + xs[2] + bw) / 2, base - 30 * per_h - 26, "30 h", MUTE)
    b += label(250, 262, "useful hours", MUTE, anchor="start")
    b += label((xs[0] + xs[-1] + bw) / 2, base + 60, "3 weeks · 120 h", R)
    # What works: three steady weeks.
    xs = (590, 710, 830)
    for x in xs:
        b += rect(x, y45, bw, 45 * per_h, G, BOLD, fill=G)
    b += label((xs[0] + xs[-1] + bw) / 2, base + 60, "3 weeks · 135 h", G)
    return b
