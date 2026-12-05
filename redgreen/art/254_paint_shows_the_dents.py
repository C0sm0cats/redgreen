"""A glossy finish follows every flaw beneath it and makes it catch the light."""
from redgreen.draw import *

TITLE = "Paint shows the dents"
CAPTION = "A coat changes the colour, never the shape."
THEME = "craft"
ALT = ("Two surface profiles with three dents. Top: a dashed red gloss coat follows each dent, with red glints "
       "above them. Bottom: the dents are filled level in grey, then a straight solid green coat runs across.")

DENTS = (300, 540, 780)
L, Rx = 110, 970


def surface(y, color=W):
    d = f"M{L} {y}"
    for x in DENTS:
        d += f" L{x - 60} {y} Q{x} {y + 80} {x + 60} {y}"
    d += f" L{Rx} {y}"
    return path(d, color, MID)


def draw():
    # Red: gloss on dents.
    yr = 400
    b = surface(yr)
    d = f"M{L} {yr - 22}"
    for x in DENTS:
        d += f" L{x - 60} {yr - 22} Q{x} {yr + 58} {x + 60} {yr - 22}"
    d += f" L{Rx} {yr - 22}"
    b += path(d, R, BOLD, dash=True)
    for x in DENTS:
        b += line(x, yr - 70, x, yr - 110, R, MID)
        b += line(x - 34, yr - 60, x - 58, yr - 88, R, MID)
        b += line(x + 34, yr - 60, x + 58, yr - 88, R, MID)
    b += label(L, yr + 110, "gloss on dents", R, anchor="start")
    # Green: fill level, then coat.
    yg = 690
    b += surface(yg)
    for x in DENTS:
        b += path(f"M{x - 56} {yg + 3} Q{x} {yg + 76} {x + 56} {yg + 3} Z", DIM, HAIR, fill=DIM)
    b += line(L, yg - 22, Rx, yg - 22, G, BOLD)
    b += label(L, yg + 110, "filled, then coat", G, anchor="start")
    b += label(DENTS[1], yg + 110, "filler", MUTE)
    return b
