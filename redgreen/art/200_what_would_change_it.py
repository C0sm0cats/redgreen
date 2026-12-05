"""A belief no evidence could shift is loyalty, not a view."""
from redgreen.draw import *

TITLE = "What would change it?"
CAPTION = "A view no fact could move is a team you support."
THEME = "thinking"
ALT = ("Two balance scales. Left: one pan is held to the ground by a dashed red block of glue while six "
       "weights pile up on the raised pan. Right: one green weight is added to a pan and the beam tips "
       "towards it.")


def weight(cx, base, color=W):
    return rect(cx - 21, base - 34, 42, 34, color, MID, fill=color, r=4)


def scale(cx, ground, angle):
    """Post, beam tilted by `angle` degrees (positive: right end down), pans hung 290 below the beam ends."""
    py, half, hang = 380, 140, 290
    a = math.radians(angle)
    ends = [(cx - half * math.cos(a), py - half * math.sin(a)), (cx + half * math.cos(a), py + half * math.sin(a))]
    b = line(cx, py, cx, ground, W, MID) + line(cx - 70, ground, cx + 70, ground, W, MID)
    b += line(*ends[0], *ends[1], W, BOLD) + dot(cx, py, 14, W)
    pans = []
    for ex, ey in ends:
        pan = ey + hang
        b += poly([(ex - 60, pan), (ex, ey), (ex + 60, pan)], W, HAIR)
        b += path(f"M{n(ex - 70)} {n(pan)} Q{n(ex)} {n(pan + 26)} {n(ex + 70)} {n(pan)} Z", W, MID)
        pans.append((ex, pan))
    return b, pans


def draw():
    ground = 770
    # The trap: one pan glued down; the evidence piles up on the other, nothing moves.
    b, ((lx, lp), (rx, rp)) = scale(315, ground, -12)
    b += rect(lx - 75, lp + 16, 150, ground - lp - 16, R, BOLD, dash=True)
    b += line(lx - 82, ground, lx + 82, ground, W, MID)
    b += cross(lx + 120, lp - 40, 44, R)
    b += label(lx, ground + 50, "glued", R)
    for dx, row in ((-50, 0), (0, 0), (50, 0), (-25, 1), (25, 1), (0, 2)):
        b += weight(rx + dx, rp - 2 - 40 * row)
    # What works: one more fact and the beam tips.
    s, ((lx2, lp2), (rx2, rp2)) = scale(770, ground, 10)
    b += s
    b += weight(lx2, lp2 - 2)
    b += weight(rx2 - 26, rp2 - 2) + weight(rx2 + 26, rp2 - 2, G)
    b += arrow(rx2 + 26, rp2 - 115, rx2 + 26, rp2 - 46, G, MID)
    b += label(rx2, ground + 50, "+1 fact", G)
    return b
