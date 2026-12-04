"""Stress arrives at a steady drip; what decides the outcome is whether there is a way out for it."""
from redgreen.draw import *

TITLE = "Empty the cup daily"
CAPTION = "Stress is not the problem. Never draining it is."
THEME = "health"
ALT = ("Two glasses under identical dripping taps. The left one is full to the brim and spills over in dashed red. "
       "The right one has a small drain at its base and stays half full of solid green.")

RIM, BASE, TW, BW = 420, 755, 230, 170  # glass rim and base y, top and bottom widths


def wall(x, y, inset=0):
    """x of the left and right walls at height y, moved `inset` px inwards."""
    t = (y - RIM) / (BASE - RIM)
    half = (TW + (BW - TW) * t) / 2 - inset
    return x - half, x + half


def tap(x):
    b = poly([(x - 120, 222), (x, 222), (x, 262)], W, MID)
    b += line(x - 60, 222, x - 60, 204, W, MID)
    return b + dot(x, 310, 10, W) + dot(x, 360, 10, W)


def glass(x):
    (l0, r0), (l1, r1) = wall(x, RIM), wall(x, BASE)
    return poly([(l0, RIM), (l1, BASE), (r1, BASE), (r0, RIM)], W, MID)


def draw():
    a, c = 300, 740
    b = tap(a) + tap(c) + glass(a) + glass(c)
    b += label((a + c) / 2, 322, "same drip", MUTE)
    # The trap: no way out, so it rises until it spills.
    for y in range(RIM + 4, BASE - 20, 40):
        l, r = wall(a, y, 24)
        b += line(l, y, r, y, R, MID, dash=True)
    l0, r0 = wall(a, RIM)
    for x0, s in ((l0, -1), (r0, 1)):
        b += path(f"M{n(x0)} {RIM - 6} C{n(x0 + s * 40)} {RIM - 6} {n(x0 + s * 48)} {RIM + 60} {n(x0 + s * 48)} {BASE}",
                  R, MID, dash=True)
    b += line(a - 170, BASE + 30, a + 170, BASE + 30, R, MID, dash=True)
    b += label(a, BASE + 88, "overflow", R)
    # What works: the same drip, and a way out.
    lv, rv = wall(c, 590, 18)
    lb, rb = wall(c, BASE - 18, 18)
    b += poly([(lv, 590), (lb, BASE - 18), (rb, BASE - 18), (rv, 590)], G, MID, close=True, fill=G)
    r1 = wall(c, BASE - 26)[1]
    b += poly([(r1, BASE - 26), (r1 + 70, BASE - 26), (r1 + 70, BASE)], W, MID)
    b += dot(r1 + 70, BASE + 30, 9, G) + dot(r1 + 70, BASE + 60, 7, G)
    b += label(c, BASE + 88, "drain", G)
    return b
