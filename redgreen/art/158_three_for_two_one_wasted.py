"""A multibuy is only a discount on what you actually use."""
from redgreen.draw import *

TITLE = "Three for two, one wasted"
CAPTION = "A discount on food you bin is a price rise."
THEME = "money"
ALT = ("Left: a shelf marked 3 for 2 with one white yoghurt pot ticked as eaten and two faint ghost pots; a dashed "
       "red arc carries them into a bin holding two dashed red pots. Right: a single solid green pot with a tick.")

BASE = 560


def pot(x, y, color, dash=False, fill=None, w=MID):
    """A yoghurt pot standing on y, centred on x."""
    return (poly([(x - 44, y - 110), (x - 34, y), (x + 34, y), (x + 44, y - 110)], color, w, dash, close=True, fill=fill)
            + line(x - 52, y - 110, x + 52, y - 110, color, w, dash))


def draw():
    # The trap: wanted one, took the deal, binned two.
    b = label(295, 305, "3 for 2", MUTE)
    b += line(95, BASE, 495, BASE, W, MID)
    b += pot(170, BASE, W) + check(170, BASE + 70, 44, W, MID)
    for x in (295, 420):
        b += pot(x, BASE, DIM, w=HAIR)
    b += path(f"M357 {BASE - 140} C460 {BASE - 300} 640 {BASE - 230} 660 {BASE + 30}", R, MID, True)
    b += rect(580, BASE + 50, 160, 160, W, MID) + line(565, BASE + 50, 755, BASE + 50, W, MID)
    b += group(pot(0, 0, R, True), 628, BASE + 90, rotate=155, scale=0.75)
    b += group(pot(0, 0, R, True), 695, BASE + 100, rotate=205, scale=0.75)
    b += label(420, 822, "paid 2 · ate 1", R)
    # What works: buy the one you will eat.
    x = 870
    b += pot(x, BASE, G, fill=G)
    b += check(x, BASE + 70, 50)
    b += label(990, 822, "paid 1 · ate 1", G, anchor="end")
    return b
