"""The dull daily habits are load-bearing; you only notice one when it is gone."""
from redgreen.draw import *

TITLE = "Boring holds the roof"
CAPTION = "Sleep, a walk, dinner at seven. Remove one and watch."
THEME = "life"
ALT = ("A white roof slab rests on four pillars. Three are solid green, labelled sleep, walk and dinner. "
       "The fourth is only a dashed red outline, and the roof cracks and sags down over it.")

XS = (200, 413, 627, 840)
PW = 76


def draw():
    ground, top = 740, 330
    b = line(X0 + 5, ground, X1 - 5, ground, W, MID)
    for x in XS[:3]:
        b += rect(x - PW / 2, top + 14, PW, ground - top - 14, G, MID, fill=G)
    # The missing pillar: where it stood, and the roof falling into the space.
    crack, end, drop = 712, 975, 200
    b += rect(XS[3] - PW / 2, top + 14, PW, ground - top - 14, R, MID, dash=True)
    b += poly([(95, top), (crack, top)], W, 22)
    b += path(f"M{crack + 16} {top + 8} Q{crack + 120} {top + 24} {end} {top + drop}", W, 22)
    for x, name in zip(XS, ("sleep", "walk", "dinner")):
        b += label(x, 800, name, G)
    b += label(XS[3], 800, "skipped", R)
    return b
