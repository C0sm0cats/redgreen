"""The last few boxes after a move are the ones that never get opened."""
from redgreen.draw import *

TITLE = "Unpack the last box"
CAPTION = "A box still taped after a month stays taped for years."
THEME = "life"
ALT = ("A chart of boxes left after a move, from moving day to year three. A solid green line drops to zero "
       "by week two. A dashed red line falls fast, then flattens at three boxes all the way to the right edge.")

LEFT, BASE, PER = 150, 780, 24  # px per box
TX = {"day 0": LEFT, "week 2": 330, "month 1": 440, "year 3": 980}


def y(boxes):
    return BASE - boxes * PER


def draw():
    b = poly([(LEFT, 240), (LEFT, BASE), (990, BASE)], MUTE, HAIR)
    b += label(LEFT + 20, 262, "boxes", MUTE, anchor="start", bg=False)
    for name in ("year 3",):
        b += line(TX[name], BASE, TX[name], BASE + 16, MUTE, HAIR)
        b += label(TX[name], BASE + 56, name, MUTE, anchor="end" if name == "year 3" else "middle", bg=False)
    # the trap: the last three boxes
    b += path(f"M{LEFT} {y(20)} C{LEFT + 150} {y(12)} {TX['month 1'] - 80} {y(3)} {TX['month 1']} {y(3)} "
              f"L{TX['year 3']} {y(3)}", R, BOLD, dash=True)
    b += label(TX["year 3"], y(3) - 50, "3 boxes, still taped", R, anchor="end")
    # what works: all of them, early
    b += path(f"M{LEFT} {y(20)} C{LEFT + 60} {y(10)} {TX['week 2'] - 60} {y(1)} {TX['week 2']} {BASE}", G, BOLD)
    b += dot(TX["week 2"], BASE, 16, G)
    b += label(TX["week 2"], BASE + 56, "empty by week 2", G)
    b += dot(LEFT, y(20), 16, W)
    return b
