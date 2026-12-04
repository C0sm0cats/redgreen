"""Not choosing is a choice: the default carries you somewhere anyway."""
from redgreen.draw import *

TITLE = "Standing still moves you"
CAPTION = "The belt goes somewhere whether or not you choose."
THEME = "life"
ALT = ("A dashed red conveyor belt carries a still white figure towards a doorway labelled default. "
       "Earlier on the belt, a green figure has stepped off onto a solid green path that climbs to a flag.")

TOP, BOT = 650, 714  # belt surfaces
LEFT, RIGHT = 124, 800


def draw():
    r = (BOT - TOP) / 2
    # The belt: a dashed red loop over white rollers, running into the doorway.
    b = ""
    for x in range(LEFT + 32, RIGHT - 10, 92):
        b += circle(x, TOP + r, 18, W, HAIR)
    b += line(LEFT, TOP, RIGHT, TOP, R, BOLD, dash=True) + line(LEFT, BOT, RIGHT, BOT, R, MID, dash=True)
    b += arc(LEFT, TOP + r, r, 180, 360, R, MID, dash=True)
    # Direction of travel.
    for x in range(LEFT + 69, RIGHT - 60, 92):
        b += poly([(x, TOP + 18), (x + 18, TOP + r), (x, BOT - 18)], R, MID)
    # The exit nobody picked.
    b += poly([(820, 728), (820, 470), (960, 470), (960, 728)], R, MID, dash=True)
    b += label(890, 790, "default", R)
    # Standing still on the belt.
    b += fig(640, TOP - 6, "stand", 180, W)
    b += label(640, 790, "standing still", MUTE)
    # Stepping off: a solid green path climbing away from the belt.
    b += poly([(300, TOP - 6), (300, 560), (420, 560), (420, 470), (540, 470), (540, 380), (960, 380)], G, BOLD)
    b += fig(475, 470, "walk", 170, G)
    b += flag(900, 380, 120, G)
    b += label(700, 345, "chosen", G)
    return b
