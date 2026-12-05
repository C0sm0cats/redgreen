"""A spare kept next to the original fails with it: a copy only helps if it lives somewhere else."""
from redgreen.draw import *

TITLE = "Spare key, other house"
CAPTION = "A spare kept indoors is locked in with the first."
THEME = "life"
ALT = ("Two houses. In the left one, behind a padlocked door, a white key and a dashed red spare key, with a "
       "cross. A person stands outside. In the house next door, a solid green key, a green arrow toward it, a tick.")


def key(x, y, color, dash=False, fill=None):
    """A key lying flat: ring at (x, y), shaft to the right, two teeth down."""
    b = circle(x, y, 26, color, MID, dash, fill)
    b += line(x + 26, y, x + 104, y, color, MID, dash)
    b += line(x + 80, y, x + 80, y + 22, color, MID) + line(x + 100, y, x + 100, y + 22, color, MID)
    return b


def house(x0, x1, wall, apex, ground):
    mid = (x0 + x1) / 2
    return poly([(x0, ground), (x0, wall), (mid, apex), (x1, wall), (x1, ground)], W, MID)


def draw():
    ground = 790
    b = line(90, ground, 990, ground, W, MID)
    # Home: both keys behind the same locked door.
    b += house(110, 470, 470, 330, ground)
    b += label(290, 300, "home", MUTE)
    b += rect(380, 640, 60, 150, W, MID)
    b += rect(408, 712, 32, 26, W, HAIR, fill=W) + arc(424, 712, 11, -90, 90, W, HAIR)
    b += key(170, 640, W, fill=W)
    b += key(170, 730, R, dash=True)
    b += cross(330, 560, 48)
    b += label(290, 838, "spare: locked in", R)
    # Next door: the spare that survives the locked door.
    b += house(690, 950, 520, 410, ground)
    b += label(820, 380, "next door", MUTE)
    b += key(770, 690, G, fill=G)
    b += check(900, 610, 56, G)
    b += fig(560, ground, "think", 200)
    b += arrow(606, 680, 668, 680, G, MID)
    b += label(820, 838, "spare: 20 m away", G)
    return b
