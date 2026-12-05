"""A transfer that runs on payday saves more than a resolution that runs on memory."""
from redgreen.draw import *

TITLE = "Saving on autopilot"
CAPTION = "Saving that needs remembering gets forgotten."
THEME = "money"
ALT = ("A payday box on the left and a jar on the right. Top: a person carries coins along a dashed red path "
       "that stops at month 3 with a cross. Bottom: a solid green pipe runs from payday into the jar, "
       "which is half full.")


def draw():
    b = rect(100, 250, 170, 560, W, MID)
    b += label(185, 540, "payday", MUTE)
    # The jar.
    jx0, jx1, top, bot = 790, 980, 580, 830
    b += poly([(jx0 + 30, top - 50), (jx0 + 30, top), (jx0, top + 40), (jx0, bot), (jx1, bot), (jx1, top + 40),
               (jx1 - 30, top), (jx1 - 30, top - 50)], W, MID)
    b += rect(jx0 + 14, 700, jx1 - jx0 - 28, bot - 700 - 14, G, MID, fill=G)
    # Red: carried by hand, until month three.
    y = 400
    b += line(270, y, 700, y, R, BOLD, dash=True)
    b += cross(740, y, 56, R, BOLD)
    b += fig(420, y - 10, "carry", 160)
    hx, hy = joints(420, y - 10, "carry", 160)["hand_front"]
    b += dot(hx + 16, hy - 12, 13, W) + dot(hx + 26, hy - 40, 13, W)
    b += label(300, y + 66, "by hand · month 3", R, anchor="start")
    # Green: a pipe from payday into the jar.
    b += poly([(270, 700), (730, 700), (730, 480), (885, 480), (885, 560)], G, BOLD)
    b += label(500, 660, "auto · every payday", G)
    return b
