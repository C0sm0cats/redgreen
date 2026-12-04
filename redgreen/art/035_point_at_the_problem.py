"""Blame spreads around a team; the same attention aimed at the fault ends it."""
import math

from redgreen.draw import *

TITLE = "Point at the problem"
CAPTION = "Five fingers aimed at each other fix nothing."
THEME = "teams"
ALT = ("Left: five figures in a ring, each pointing at the next with a dashed red arrow, so the arrows go round "
       "and round. Right: five figures in an arc, all pointing solid green arrows at one white box.")

H = 130


def toward(a, b, cut):
    """Shorten the segment a-b by `cut` px at both ends."""
    (x1, y1), (x2, y2) = a, b
    d = math.hypot(x2 - x1, y2 - y1)
    ux, uy = (x2 - x1) / d, (y2 - y1) / d
    return x1 + ux * cut, y1 + uy * cut, x2 - ux * cut, y2 - uy * cut


def draw():
    b = line(CX, 240, CX, 800, DIM, HAIR)
    # The trap: a ring of blame, every arrow lands on a person.
    cx, cy, rx, ry = 300, 575, 180, 185
    feet = [(cx + rx * math.sin(math.radians(a)), cy - ry * math.cos(math.radians(a))) for a in range(0, 360, 72)]
    for i, (x, y) in enumerate(feet):
        nx, ny = feet[(i + 1) % 5]
        flip = nx < x
        b += fig(x, y, "point", H, W, flip=flip)
        hx, hy = joints(x, y, "point", H, flip=flip)["hand_front"]
        tx, ty = nx + (34 if hx > nx else -34), ny - 0.6 * H
        x1, y1, _, _ = toward((hx, hy), (tx, ty), 14)
        _, _, x2, y2 = toward((hx, hy), (tx, ty), 16)
        b += arrow(x1, y1, x2, y2, R, MID, dash=True)
    b += label(cx, 840, "five targets", R)
    # What works: the same five, one target.
    bx, by, s = 790, 440, 104
    b += rect(bx - s / 2, by - s / 2, s, s, W, MID)
    b += label(bx, by + 11, "bug", W, bg=False)
    spots = [(600, 560, "point"), (612, 790, "reach"), (980, 560, "point"), (968, 790, "reach"), (735, 720, "reach")]
    for x, y, pose in spots:
        flip = x > bx + 60
        b += fig(x, y, pose, H, W, flip=flip)
        hx, hy = joints(x, y, pose, H, flip=flip)["hand_front"]
        dx, dy = hx - bx, hy - by
        stop = (s / 2 + 22) / max(abs(dx), abs(dy))
        x1, y1, _, _ = toward((hx, hy), (bx, by), 14)
        b += arrow(x1, y1, bx + dx * stop, by + dy * stop, G, MID)
    b += label(790, 840, "one target", G)
    return b
