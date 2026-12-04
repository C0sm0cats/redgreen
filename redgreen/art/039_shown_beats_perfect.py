"""Work that is seen, flaws and all, does more than flawless work kept back."""
from redgreen.draw import *

TITLE = "Shown beats perfect"
CAPTION = "The drawer is full of masterpieces nobody has seen."
THEME = "creativity"
ALT = ("Left: the open drawer of a chest holds four immaculate dashed red picture frames in a neat row. Right: one slightly crooked solid "
       "green framed picture hangs on a wall, with three figures standing below looking at it.")

FLOOR = 820


def frame_shape(x, y, w, h, color, dash):
    return (rect(x, y, w, h, color, MID, dash=dash, fill=BG)
            + rect(x + 24, y + 24, w - 48, h - 48, color, HAIR, dash=dash))


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    # The trap: finished, flawless, filed neatly in a drawer that is pulled open for nobody.
    for i in range(4):
        b += frame_shape(112 + i * 58, 392, 128, 190, R, True)
    b += rect(120, 640, 290, FLOOR - 640, W, MID, fill=BG)                       # the chest
    b += line(225, 735, 305, 735, W, MID)
    b += rect(92, 548, 346, 104, W, MID, fill=BG) + line(215, 600, 315, 600, W, MID)   # its open top drawer
    b += label(265, 270, "4 perfect", R)
    b += label(265, 322, "0 seen", MUTE)
    # What works: one rough piece, on the wall, with people in front of it.
    pic = (rect(-130, -95, 260, 190, G, BOLD)
           + poly([(-100, 60), (-40, -10), (0, 30), (50, -30), (100, 60)], G, MID)
           + dot(55, -50, 16, G))
    b += group(pic, 770, 470, 4)
    for x, pose, flip in ((630, "stand", False), (760, "think", False), (900, "stand", True)):
        b += fig(x, FLOOR, pose, 190, W, flip)
    b += label(770, 270, "1 crooked", G)
    b += label(770, 322, "3 seen", MUTE)
    return b
