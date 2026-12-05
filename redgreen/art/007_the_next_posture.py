"""No sitting position is healthy for hours; the fix is changing position, not finding the perfect one."""
from redgreen.draw import *

TITLE = "The next posture"
CAPTION = "No chair fixes eight hours of holding still."
THEME = "health"
ALT = ("Two rows across one working day. Red: the same seated figure at 9, 11, 14 and 16 o'clock, on a white "
       "chair. Green: a figure that sits, then stands, then walks, then stretches.")

XS = (185, 420, 655, 890)
HOURS = ("9:00", "11:00", "14:00", "16:00")
H = 170


def chair(x, y, color, dash, h=H):
    seat = y - 0.29 * h + 8
    return poly([(x - 34, seat - 105), (x - 34, y)], color, MID, dash) + poly([(x - 34, seat), (x + 30, seat), (x + 30, y)], color, MID, dash)


def draw():
    top, bottom, hb = 372, 780, 175
    b = ""
    for x, hour in zip(XS, HOURS):
        b += chair(x - 22, top, W, False) + fig(x - 22, top, "sit", H, R)
        b += line(x, 470, x, 490, MUTE, HAIR) + label(x, 532, hour, MUTE)
    b += line(X0 + 3, 470, X1 - 3, 470, MUTE, HAIR)
    b += label(X0, 424, "held still", R, anchor="start")
    b += chair(XS[0] - 22, bottom, W, False, hb) + fig(XS[0] - 22, bottom, "sit", hb, G)
    for x, pose in zip(XS[1:], ("stand", "walk", "stretch")):
        b += fig(x, bottom, pose, hb, G)
    b += label(X0, 832, "kept moving", G, anchor="start")
    return b
