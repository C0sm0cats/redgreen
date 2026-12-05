"""Once the work is done, the price is a bill; before it starts, it is a choice."""
from redgreen.draw import *

TITLE = "Ask the price first"
CAPTION = "A price heard after the work cannot be refused."
THEME = "money"
ALT = ("Two rows along a time arrow, each with a spanner for the repair. Top: the repair, then a dashed red "
       "invoice for 840 arriving after it. Bottom: a solid green quote for 400, signed with a tick, "
       "before the repair.")


def spanner(cx, cy):
    """A spanner lying at 30 degrees, open jaw at the top right."""
    b = line(cx - 70, cy + 45, cx + 35, cy - 20, W, BOLD + 4)
    b += arc(cx + 58, cy - 34, 30, 120, 400, W, BOLD)
    return b


def paper(x, y, color, dash):
    b = rect(x, y, 200, 240, color, MID, dash=dash, r=6)
    for i in range(3):
        b += line(x + 30, y + 40 + 32 * i, x + 170, y + 40 + 32 * i, MUTE, HAIR)
    return b


def draw():
    b = arrow(110, 820, 980, 820, MUTE, HAIR)
    b += label(980, 795, "time", MUTE, anchor="end")
    # The trap: repair first, the number afterwards.
    b += spanner(270, 360)
    b += label(270, 470, "repair", MUTE)
    b += paper(700, 210, R, True)
    b += label(800, 410, "840", R, size=48)
    b += arrow(390, 330, 660, 330, MUTE, MID)
    # What works: the number first, agreed, then the repair.
    b += paper(170, 520, G, False)
    b += label(240, 700, "400", G, size=48)
    b += check(325, 685, 56, G, MID)
    b += arrow(400, 640, 680, 640, MUTE, MID)
    b += spanner(800, 640)
    b += label(800, 750, "repair", MUTE)
    return b
