"""Decisions made the evening before cost a fraction of the same decisions made in the morning rush."""
from redgreen.draw import *

TITLE = "Pack it the night before"
CAPTION = "The same three choices cost nothing at 21:00."
THEME = "life"
ALT = ("Two morning time bars from 7:00 to 7:45 with the 7:40 bus marked. Top: dashed red blocks for keys, bag and "
       "lunch fill the bar past the bus, ending in a cross. Bottom: a green bag packed at 21:00, the morning bar "
       "nearly empty and a tick at the bus.")

L, RT = 320, 960
BUS = L + (RT - L) * 40 / 45


def bag(x, y):
    """A packed bag standing on (x, y)."""
    return (rect(x - 60, y - 90, 120, 90, G, BOLD, r=12)
            + path(f"M{x - 28} {y - 90} L{x - 28} {y - 116} L{x + 28} {y - 116} L{x + 28} {y - 90}", G, MID))


def draw():
    b = line(BUS, 280, BUS, 690, MUTE, HAIR)
    b += label(L, 262, "7:00", MUTE, anchor="start") + label(BUS, 262, "bus 7:40", MUTE)
    # the trap: every choice made in the rush
    top = 300
    b += fig(170, 400, "run", 170)
    b += rect(L, top, RT - L, 90, W, HAIR)
    for x0, x1, name in ((L + 8, 490, "keys"), (502, 680, "bag"), (692, 952, "lunch")):
        b += rect(x0, top + 10, x1 - x0, 70, R, MID, dash=True)
        b += label((x0 + x1) / 2 - (20 if name == "lunch" else 0), top + 56, name, R)
    b += cross(BUS, top + 145, 52, R)
    # what works: decided the night before
    bot = 590
    b += bag(180, bot + 90) + check(180, bot - 70, 56, G)
    b += label(90, bot + 150, "packed 21:00", G, anchor="start")
    b += rect(L, bot, RT - L, 90, W, HAIR)
    b += check(BUS, bot + 145, 56, G)
    return b
