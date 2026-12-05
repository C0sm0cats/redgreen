"""Second-order thinking: follow a decision past its first, obvious effect."""
from redgreen.draw import *

TITLE = "And then what?"
CAPTION = "The first effect is the one everybody already saw."
THEME = "thinking"
ALT = ("Three dominoes of growing size on a line. An arrow pushes the small white first one over. A dashed red line "
       "labelled thinking stops stands after it; the larger second and third dominoes beyond it are solid green.")

GROUND = 790


def domino(x, w, h, color, rotate=0):
    """A domino standing on the ground, its right foot at (x, GROUND); `rotate` tips it forward."""
    r = w * 0.14
    body = rect(-w, -h, w, h, color, MID, fill=color, r=10)
    body += line(-w + 0.18 * w, -h / 2, -0.18 * w, -h / 2, BG, HAIR)
    for dx, dy in ((-0.5, -0.75), (-0.5, -0.25)):
        body += dot(dx * w, dy * h, r, BG)
    return group(body, x, GROUND, rotate=rotate)


def draw():
    b = line(95, GROUND, 985, GROUND, W, MID)
    # The push and the first effect: what everybody sees.
    b += arrow(110, 600, 186, 626, W, MID)
    b += domino(270, 64, 160, W, rotate=24)
    b += label(230, 842, "1st", MUTE)
    # Where most people stop thinking.
    b += line(385, 330, 385, GROUND - 24, R, MID, dash=True)
    b += label(385, 290, "thinking stops", R)
    # What follows anyway.
    b += domino(560, 90, 240, G)
    b += domino(860, 130, 360, G)
    b += arrow(425, 585, 452, 528, G, MID, bend=-10)
    b += arrow(580, 520, 708, 420, G, MID, bend=-22)
    b += label(515, 842, "2nd", G)
    b += label(795, 842, "3rd", G)
    return b
