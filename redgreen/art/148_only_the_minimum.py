"""The minimum payment is designed to keep the balance alive."""
import math
from redgreen.draw import *

TITLE = "Only the minimum"
CAPTION = "At the minimum payment, a 3,000 card lasts decades."
THEME = "money"
ALT = ("A debt-over-time chart starting at 3,000. A solid green straight line drops to zero at year 3: 110 a month. "
       "A dashed red curve sags slowly and only reaches zero at year 25.")

OX, OY, TOP, RIGHT, YEARS = 205, 760, 270, 920, 25


def px(t, debt):
    return OX + t / YEARS * (RIGHT - OX), OY - debt / 3000 * (OY - TOP)


def draw():
    b = poly([(OX, TOP - 40), (OX, OY), (RIGHT + 20, OY)], MUTE, HAIR)
    b += label(OX - 16, TOP + 11, "3,000", MUTE, anchor="end")
    b += label(OX - 16, OY + 11, "0", MUTE, anchor="end")
    # The trap: the minimum, forever.
    k = 0.09
    end = math.exp(-k * YEARS)
    pts = [px(t / 4, 3000 * (math.exp(-k * t / 4) - end) / (1 - end)) for t in range(4 * YEARS + 1)]
    b += poly(pts, R, BOLD, True)
    b += label(px(YEARS, 0)[0], OY + 60, "year 25", R)
    b += label(px(10, 0)[0], px(0, 1500)[1], "minimum only", R, anchor="start")
    # What works: a fixed amount, paid off.
    b += line(*px(0, 3000), *px(3, 0), G, BOLD)
    b += label(px(3, 0)[0], OY + 60, "year 3", G)
    b += label(px(3, 0)[0] + 60, OY - 70, "110 a month", G, anchor="start")
    return b
