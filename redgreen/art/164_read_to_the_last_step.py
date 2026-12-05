"""Instructions are a sequence: a later step can depend on an earlier choice."""
from redgreen.draw import *

TITLE = "Read to the last step"
CAPTION = "Four screws left over. The shelf knows which four."
THEME = "craft"
ALT = ("Left: a flat-pack shelf leaning over, four leftover screws in a dashed red ring with a red cross. "
       "Right: an instruction sheet with every step ticked in green, beside a shelf standing straight.")

GROUND = 790


def shelf(w=190, h=500):
    """A shelf with its feet at the origin."""
    b = rect(0, -h, w, h, W, BOLD)
    return b + "".join(line(0, -h + i * h / 4, w, -h + i * h / 4, W, MID) for i in (1, 2, 3))


def screw(x, y, rot):
    return group(line(0, 0, 0, 34, W, MID) + line(-12, 0, 12, 0, W, MID), x, y, rot)


def draw():
    b = line(X0 + 10, GROUND, X1 - 10, GROUND, MUTE, HAIR)
    # the trap: built without reading to the end
    b += group(shelf(), 170, GROUND - 6, -9)
    for x, y, rot in ((430, 700, 20), (470, 712, -35), (500, 696, 70), (458, 742, 100)):
        b += screw(x, y, rot)
    b += circle(465, 722, 62, R, MID, dash=True) + cross(465, 610, 50, R)
    b += label(465, 832, "4 screws", R)
    # what works: every step read, every step done
    b += group(shelf(), 775, GROUND)
    b += rect(575, 290, 170, 440, W, MID, r=8)
    for i in range(5):
        y = 350 + i * 80
        b += check(610, y, 34, G, MID) + line(645, y, 715, y, MUTE, HAIR)
    b += label(760, 832, "5 of 5 steps", G)
    return b
