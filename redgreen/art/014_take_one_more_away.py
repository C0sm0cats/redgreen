"""A design is done when nothing is left that could go without breaking it."""
import math

from redgreen.draw import *

TITLE = "Take one more away"
CAPTION = "It is finished when removing anything else breaks it."
THEME = "craft"
ALT = ("Two stone arches of three stones each. The white one on the left is smothered in dashed red props, "
       "braces, buttresses, a cap, a roof and a pennant. The one on the right is solid green: three stones, nothing else.")

GROUND = 800
RO, RI = 185, 104  # outer and inner radius of the arch


def pt(cx, r, a):
    """Point on a circle around (cx, GROUND) at angle a, degrees clockwise from 12 o'clock."""
    return cx + r * math.sin(math.radians(a)), GROUND - r * math.cos(math.radians(a))


def stone(cx, a0, a1, color):
    """One voussoir between angles a0 and a1, as a closed path."""
    (x0, y0), (x1, y1) = pt(cx, RO, a0), pt(cx, RO, a1)
    (x2, y2), (x3, y3) = pt(cx, RI, a1), pt(cx, RI, a0)
    d = (f"M{n(x0)} {n(y0)} A{RO} {RO} 0 0 1 {n(x1)} {n(y1)} L{n(x2)} {n(y2)} "
         f"A{RI} {RI} 0 0 0 {n(x3)} {n(y3)} Z")
    return path(d, color, MID)


def arch(cx, color):
    return "".join(stone(cx, a0, a1, color) for a0, a1 in ((-90, -16), (-16, 16), (16, 90)))


def extras(cx, color, w, dash):
    """The add-ons: props, braces, buttresses, a cap, a roof, a spire, a pennant. Red on the left, ghosts on the right."""
    s = rect(cx - 20, GROUND - RI + 8, 40, RI - 8, color, w, dash)                       # centre prop
    for k in (-1, 1):
        s += line(cx + k * (RI - 10), GROUND, cx + k * 28, GROUND - RI + 24, color, w, dash)   # braces
        s += rect(cx + k * (RO + 36) - 22, GROUND - 104, 44, 104, color, w, dash)        # buttresses
    top = GROUND - RO
    s += rect(cx - 54, top - 58, 108, 50, color, w, dash)                                # cap
    s += poly([(cx - 76, top - 58), (cx, top - 118), (cx + 76, top - 58)], color, w, dash)  # roof
    s += line(cx, top - 128, cx, top - 330, color, w, dash)                               # spire
    s += poly([(cx, top - 330), (cx + 76, top - 300), (cx, top - 270)], color, w, dash, close=True)  # pennant
    return s


def draw():
    left, right = 327, 806
    b = line(X0 + 3, GROUND, X1 - 3, GROUND, MUTE, HAIR)
    b += extras(left, R, MID, True) + arch(left, W)
    b += arch(right, G)
    b += label(left, 846, "3 stones + 9 extras", R)
    b += label(right, 846, "3 stones · 0 spare", G)
    return b
