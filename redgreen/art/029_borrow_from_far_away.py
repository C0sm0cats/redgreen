"""Fresh ideas come from fields far from your own, not from recirculating the ones you already have."""
import math

from redgreen.draw import *

TITLE = "Borrow from far away"
CAPTION = "Ideas travel best between fields that never meet."
THEME = "creativity"
ALT = ("Two white circles far apart. Inside the left one, three dashed red arrows chase each other round a loop. "
       "A single long solid green arrow arcs across the empty space from a dot in the right circle into the left one.")

HOME, FAR, RH, RF = (290, 570), (835, 520), 200, 150


def at(c, r, a):
    return c[0] + r * math.sin(math.radians(a)), c[1] - r * math.cos(math.radians(a))


def draw():
    b = circle(*HOME, RH, W, MID) + circle(*FAR, RF, W, MID)
    # The loop: the same few ideas going round.
    loop = (HOME[0] - 20, HOME[1] - 10)
    for a in (0, 120, 240):
        b += arrow(*at(loop, 84, a + 20), *at(loop, 84, a + 100), R, MID, dash=True, bend=-18)
    b += label(HOME[0], HOME[1] + 132, "same ideas", R, size=28)
    # Other ideas in the far field, and the one that makes the trip.
    for a, r in ((150, 80), (225, 85), (95, 92)):
        b += dot(*at(FAR, r, a), 11, MUTE)
    src = at(FAR, 40, 320)
    b += dot(*src, 15, G)
    end = at(HOME, 140, 48)
    b += arrow(src[0] - 8, src[1] - 16, *end, G, BOLD, bend=150)
    b += label(560, 262, "borrowed", G)
    b += label(HOME[0], 826, "your field", MUTE)
    b += label(FAR[0], 726, "far field", MUTE)
    return b
