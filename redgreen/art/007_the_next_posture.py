"""No sitting position is healthy for hours; the fix is changing position, not finding the perfect one."""
from redgreen.draw import *

TITLE = "The next posture"
CAPTION = "No chair fixes eight hours of holding still."
THEME = "health"
ALT = ("Two rows across one working day. Red: the same seated figure at 9, 11, 14 and 16 o'clock, on a dashed "
       "red chair. Green: a figure that sits, then stands, then walks, then stretches.")

XS = (185, 420, 655, 890)
HOURS = ("9:00", "11:00", "14:00", "16:00")
H = 190


def chair(x, y, color, dash):
    seat = y - 0.29 * H + 8
    return poly([(x - 34, seat - 105), (x - 34, y)], color, MID, dash) + poly([(x - 34, seat), (x + 30, seat), (x + 30, y)], color, MID, dash)


def draw():
    top, bottom = 405, 800
    b = ""
    for x, hour in zip(XS, HOURS):
        b += chair(x - 22, top, R, True) + fig(x - 22, top, "sit", H, R)
        b += line(x, 492, x, 512, MUTE, HAIR) + label(x, 556, hour, MUTE)
    b += line(X0 + 3, 492, X1 - 3, 492, MUTE, HAIR)
    b += label(X0, 456, "held still", R, anchor="start", size=28)
    b += chair(XS[0] - 22, bottom, W, False) + fig(XS[0] - 22, bottom, "sit", H, G)
    for x, pose in zip(XS[1:], ("stand", "walk", "stretch")):
        b += fig(x, bottom, pose, H, G)
    b += label(X0, 846, "kept moving", G, anchor="start", size=28)
    return b
