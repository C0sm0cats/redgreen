"""Volume beats planning: quality shows up somewhere in the pile, rarely at the first attempt."""
from redgreen.draw import *

TITLE = "Make twenty"
CAPTION = "The good one is usually number seventeen."
THEME = "creativity"
ALT = ("Left: one large empty frame in dashed red, still being planned. Right: a grid of twenty small frames, "
       "nineteen white and the seventeenth solid green.")


def draw():
    b = rect(95, 325, 330, 330, R, BOLD, dash=True)
    b += label(260, 745, "one, still planned", R)
    size, gap, left, top = 82, 22, 492, 287
    for i in range(20):
        x, y = left + (i % 5) * (size + gap), top + (i // 5) * (size + gap)
        b += rect(x, y, size, size, G, MID, fill=G) if i == 16 else rect(x, y, size, size, W, MID)
    b += label(left + (5 * size + 4 * gap) / 2, 745, "twenty, made", G)
    return b
