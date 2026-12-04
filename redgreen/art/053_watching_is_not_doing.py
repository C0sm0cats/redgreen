"""Watching someone else build gives the feeling of learning without the friction that causes it."""
from redgreen.draw import *

TITLE = "Watching is not doing"
CAPTION = "Ten tutorials in, you have learned to watch tutorials."
THEME = "learning"
ALT = ("Left: a seated figure faces a cascade of ten dashed red video windows. Right: a standing figure rests "
       "a hand on a small, slightly crooked solid green shed they built.")

GROUND = 790


def screens():
    b = ""
    for i in range(10):
        x, y = 205 + i * 18, 330 + i * 24
        b += rect(x, y, 140, 100, R, MID, dash=True, fill=BG)
    x, y = 205 + 162, 330 + 216
    b += poly([(x + 54, y + 30), (x + 54, y + 70), (x + 88, y + 50)], R, MID, close=True, fill=R)
    return b


def shed():
    # A small shed, built by hand: walls a little out of square, the roof set down off-centre.
    walls = [(760, GROUND), (948, GROUND), (942, 600), (764, 588)]
    roof = [(738, 594), (852, 470), (968, 606)]
    door = [(818, GROUND), (870, GROUND), (868, 690), (819, 687)]
    return (poly(walls, G, MID, close=True, fill=G) + poly(roof, G, MID, close=True, fill=G)
            + line(748, 596, 960, 604, BG, MID) + poly(door, BG, MID, close=True, fill=BG))


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # Watching
    b += line(95, GROUND, 470, GROUND, W, MID)
    b += poly([(110, GROUND - 160), (110, GROUND)], W, MID) + poly([(110, GROUND - 52), (170, GROUND - 52),
                                                                    (170, GROUND)], W, MID)
    b += fig(144, GROUND, "sit", 190, W)
    b += screens()
    b += label(95, 842, "10 watched", R, anchor="start")
    # Doing
    b += line(610, GROUND, 985, GROUND, W, MID)
    b += shed()
    b += fig(696, GROUND, "point", 200, W)
    b += label(610, 842, "1 built", G, anchor="start")
    return b
