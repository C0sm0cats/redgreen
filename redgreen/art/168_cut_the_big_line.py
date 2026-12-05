"""Small savings feel virtuous; the big fixed cost decides the budget."""
from redgreen.draw import *

TITLE = "Cut the big line"
CAPTION = "Coffee saves 3 a day. The rent decides the year."
THEME = "money"
ALT = ("A monthly budget bar: a wide white rent segment, three medium ones and a thin dashed red coffee sliver. "
       "Dashed red scissors hover over the coffee; solid green scissors cut off the last tenth of the rent, in green.")

TOP, H = 520, 170


def scissors(cx, tip, color, dash):
    """Scissors pointing down, blade tips at (cx, tip), 1.4 x."""
    py = -75
    b = line(-26, py - 45, 16, 0, color, MID, dash) + line(26, py - 45, -16, 0, color, MID, dash)
    b += circle(-38, py - 70, 24, color, MID, dash) + circle(38, py - 70, 24, color, MID, dash)
    return group(b, cx, tip, scale=1.4)


def draw():
    segs = [("rent", 400), ("", 150), ("", 120), ("", 98), ("coffee", 30)]
    x, b, at = 100, "", {}
    for name, w in segs:
        if name == "coffee":
            b += rect(x, TOP, w, H, R, MID, dash=True)
        else:
            b += rect(x, TOP, w, H, W, MID, fill=W if name == "rent" else None)
        at[name] = (x, w)
        x += w + 6
    # the trap: cut the whole small line
    cx, cw = at["coffee"]
    b += scissors(cx + cw / 2, TOP - 25, R, True)
    b += label(X1 - 10, TOP + H + 70, "all the coffee · −90", R, anchor="end")
    # what works: a tenth of the big one is more
    rx, rw = at["rent"]
    b += rect(rx + rw - 40, TOP, 40, H, G, MID, fill=G)
    b += scissors(rx + rw - 40, TOP - 25, G, False)
    b += label(rx, TOP + H + 70, "10% of the rent · −120", G, anchor="start")
    return b
