"""The dull daily habits are load-bearing; you only notice one when it is gone."""
from redgreen.draw import *

TITLE = "Boring holds the roof"
CAPTION = "Sleep, a walk, dinner at seven. Remove one and watch."
THEME = "life"
ALT = ("A white roof slab rests on three pillars. Two are solid green, labelled sleep and walk. The third, "
       "labelled dinner, is only a dashed red outline with a red cross, and the roof has snapped: its end piece "
       "hangs down into the empty bay.")

XS = (230, 540, 850)
PW = 76


def draw():
    ground, top = 740, 330
    b = line(X0 + 5, ground, X1 - 5, ground, W, MID)
    for x in XS[:2]:
        b += rect(x - PW / 2, top + 14, PW, ground - top - 14, G, MID, fill=G)
    # The missing pillar: where it stood, and the roof hanging into the space.
    b += rect(XS[2] - PW / 2, top + 14, PW, ground - top - 14, R, MID, dash=True)
    b += cross(XS[2], 650, 50, R)
    b += line(690, top, 925, top, DIM, HAIR)
    b += poly([(95, top), (660, top)], W, 22)
    b += line(660, top, 772, 610, W, 22)
    for x, name in zip(XS[:2], ("sleep", "walk")):
        b += label(x, 800, name, G)
    b += label(XS[2], 800, "dinner", R)
    return b
