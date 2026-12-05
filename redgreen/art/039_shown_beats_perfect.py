"""Work that is seen, flaws and all, does more than flawless work kept back."""
from redgreen.draw import *

TITLE = "Shown beats perfect"
CAPTION = "The drawer is full of masterpieces nobody has seen."
THEME = "creativity"
ALT = ("Left: the open drawer of a chest holds four dashed red picture frames filed upright, only their tops showing. Right: one visibly crooked solid "
       "green framed picture hangs on a wall, with three figures standing below looking at it.")

FLOOR = 820


def frame_shape(x, y, w, h, color, dash):
    return rect(x, y, w, h, color, MID, dash=dash, fill=BG)


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    # The trap: finished, flawless, filed neatly in a drawer that is pulled open for nobody.
    for x, top, tilt in ((157, 396, -4), (229, 384, 3), (301, 404, -3), (373, 390, 4)):  # filed side by side, tops showing
        b += group(frame_shape(-28, 0, 56, 170, R, True), x, top, tilt)
    b += rect(120, 574, 290, FLOOR - 574, W, MID, fill=BG)                       # the chest
    b += line(120, 697, 410, 697, W, MID)                                       # two closed drawers
    b += line(215, 636, 315, 636, W, MID) + line(215, 760, 315, 760, W, MID)
    b += rect(92, 470, 346, 104, W, MID, fill=BG) + line(215, 522, 315, 522, W, MID)   # its open top drawer
    b += label(265, 270, "4 perfect", R)
    b += label(265, 322, "0 viewers", MUTE)
    # What works: one rough piece, on the wall, with people in front of it.
    pic = (rect(-130, -95, 260, 190, G, BOLD)
           + poly([(-100, 60), (-40, -10), (0, 30), (50, -30), (100, 60)], G, MID)
           + dot(55, -50, 16, G))
    b += group(pic, 770, 470, 8)
    for x, pose, flip in ((630, "stand", False), (760, "think", False), (900, "stand", True)):
        b += fig(x, FLOOR, pose, 190, W, flip)
    b += label(770, 270, "1 crooked", G)
    b += label(770, 322, "3 viewers", MUTE)
    return b
