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


def pointer(x, y, target, h=H):
    """A standing figure whose front arm points straight at `target`. Returns (svg, hand, unit vector)."""
    flip = target[0] < x
    j = joints(x, y, "stand", h, flip=flip)
    (nx, ny), (hx, hy) = j["neck"], j["hip"]
    sx, sy = nx + (hx - nx) * 0.10, ny + (hy - ny) * 0.10
    d = math.hypot(target[0] - sx, target[1] - sy)
    ux, uy = (target[0] - sx) / d, (target[1] - sy) / d
    hand = (sx + ux * 0.30 * h, sy + uy * 0.30 * h)
    w = h / 20
    out = poly([j["hip"], j["neck"]], W, w)
    out += poly([(sx, sy), j["elbow_back"], j["hand_back"]], W, w)
    out += poly([(sx, sy), hand], W, w)
    for side in ("back", "front"):
        out += poly([j["hip"], j[f"knee_{side}"], j[f"foot_{side}"]], W, w)
    return out + dot(*j["head"], 0.105 * h, W), hand, (ux, uy)


def draw():
    b = line(CX, 240, CX, 800, DIM, HAIR)
    # The trap: a ring of blame, every arm and arrow aimed at a person.
    cx = 300
    # A loop, laid out so no arm has to point straight up through its own head.
    cy, rx, ry = 610, 210, 150
    feet = [(cx + rx * math.sin(math.radians(a)), cy - ry * math.cos(math.radians(a))) for a in (330, 30, 90, 180, 270)]
    chest = [(x, y - 0.52 * H) for x, y in feet]
    for i, (x, y) in enumerate(feet):
        tx, ty = chest[(i + 1) % 5]
        body, (hx, hy), (ux, uy) = pointer(x, y, (tx, ty))
        b += body
        b += arrow(hx + ux * 14, hy + uy * 14, tx - ux * 40, ty - uy * 40, R, MID, dash=True)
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
