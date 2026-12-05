"""A drawn outline for each tool makes putting it back fast and a missing one obvious."""
from redgreen.draw import *

TITLE = "Every tool has an outline"
CAPTION = "Ten seconds to hang it up, ten minutes to find it."
THEME = "craft"
ALT = ("A pegboard of seven tools, each hanging inside a solid green outline of its shape. Two outlines are empty, "
       "drawn in dashed red. Below, a person bends over the floor, searching along a dashed red path.")

TOOLS = [
    [(-50, 0), (50, 0), (50, 36), (10, 36), (10, 230), (-10, 230), (-10, 36), (-50, 36)],                 # hammer
    [(-16, 0), (16, 0), (16, 90), (5, 100), (5, 230), (-5, 230), (-5, 100), (-16, 90)],                    # screwdriver
    [(-24, 0), (-9, 0), (-9, 26), (9, 26), (9, 0), (24, 0), (24, 42), (9, 56), (9, 230), (-9, 230),
     (-9, 56), (-24, 42)],                                                                                  # wrench
    [(-22, 0), (22, 0), (22, 64), (44, 74), (34, 230), (-8, 230), (-22, 74)],                             # saw
    [(-40, 0), (-20, 0), (-20, 210), (60, 210), (60, 230), (-40, 230)],                                     # square
    [(-40, 0), (40, 0), (40, 30), (-12, 30), (-12, 200), (40, 200), (40, 230), (-40, 230)],               # clamp
    [(-13, 0), (13, 0), (13, 100), (8, 110), (8, 210), (0, 230), (-8, 210), (-8, 110), (-13, 100)],       # chisel
]
MISSING = (2, 5)


def at(shape, x, y):
    return [(x + px, y + py) for px, py in shape]


def bent(x, y, h):
    """A person bent double, looking at the floor, facing right, feet on (x, y)."""
    w = h / 20
    hip = (x, y - 0.40 * h)
    neck = (x + 0.34 * h, y - 0.49 * h)
    b = poly([(x - 0.08 * h, y), (x - 0.03 * h, y - 0.2 * h), hip, (x + 0.03 * h, y - 0.2 * h), (x + 0.08 * h, y)], W, w)
    b += poly([hip, neck], W, w)
    b += poly([(x + 0.30 * h, y - 0.48 * h), (x + 0.33 * h, y - 0.30 * h), (x + 0.40 * h, y - 0.14 * h)], W, w)
    return b + dot(x + 0.47 * h, y - 0.50 * h, 0.105 * h, W)


def draw():
    b = rect(110, 215, 870, 350, W, MID, r=8)
    b += "".join(dot(140 + i * 45, 240 + j * 45, 3, DIM) for i in range(19) for j in range(7))
    for i, shape in enumerate(TOOLS):
        pts = at(shape, 190 + i * 120, 290)
        if i in MISSING:
            b += poly(pts, R, MID, dash=True, close=True)
        else:
            b += poly(pts, G, 30, close=True, fill=G) + poly(pts, BG, 16, close=True, fill=BG)
            b += poly(pts, W, HAIR, close=True, fill=W)
    b += label(110, 625, "5 hung", G, anchor="start")
    b += label(980, 625, "2 missing · 10 min", R, anchor="end")
    # searching the floor for the two that were put down somewhere
    b += line(100, 830, 980, 830, W, MID)
    b += bent(500, 830, 240)
    b += path("M690 812 C740 760 820 800 860 770 C900 740 960 780 930 812", R, MID, dash=True)
    b += path("M460 812 C420 770 330 800 290 775 C250 750 200 790 230 812", R, MID, dash=True)
    return b
