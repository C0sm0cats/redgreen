"""Communication paths grow with the square of the team: n(n-1)/2."""
import math
from itertools import combinations

from redgreen.draw import *

TITLE = "Every hire adds lines"
CAPTION = "4 people, 6 conversations. 8 people, 28."
THEME = "teams"
ALT = ("Two networks of dots. Four people joined by 6 solid green lines; "
       "eight people tangled in 28 dashed red lines.")


def team(cx, cy, r, count, color, w, dash):
    turn = math.pi / count  # rotate so the bottom edge sits flat
    nodes = [(cx + r * math.sin(turn + 2 * math.pi * i / count), cy - r * math.cos(turn + 2 * math.pi * i / count))
             for i in range(count)]
    links = "".join(line(*a, *b, color, w, dash) for a, b in combinations(nodes, 2))
    return links + "".join(dot(x, y, 19, W) for x, y in nodes)


def draw():
    b = team(275, 500, 160, 4, G, MID, False)
    b += team(740, 485, 235, 8, R, 5, True)
    b += label(275, 800, "4 people · 6 lines", G)
    b += label(740, 800, "8 people · 28 lines", R)
    return b
