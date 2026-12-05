"""A small yearly fee compounds against you just as returns compound for you."""
from redgreen.draw import *

TITLE = "One percent is a third"
CAPTION = "A 1% yearly fee quietly eats a third of forty years."
THEME = "money"
ALT = ("Two growth curves from one origin over 40 years. The top one, at 7% a year, is solid green; the lower one, "
       "at 6%, is white. The widening gap between them is hatched in dashed red and measured at 31%.")

OX, OY, EX = 140, 790, 790  # origin and the x of year 40
TOPV = 14.97                # 1.07 ** 40


def pt(t, rate):
    return OX + (EX - OX) * t / 40, OY - (rate ** t - 1) / (TOPV - 1) * 540


def curve(rate):
    return [pt(t / 2, rate) for t in range(81)]


def draw():
    b = poly([(OX, 230), (OX, OY), (EX + 10, OY)], MUTE, HAIR)
    # The trap: the fee, drawn as the area it removes.
    for k in range(60):
        t = 40 - k * 1.25
        (x, y1), (_, y2) = pt(t, 1.07), pt(t, 1.06)
        if y2 - y1 < 44:
            break
        b += line(x, y1 + 16, x, y2 - 16, R, MID, dash=True)
    b += poly(curve(1.06), W, BOLD)
    b += poly(curve(1.07), G, BOLD)
    g, w = pt(40, 1.07)[1], pt(40, 1.06)[1]
    b += dim(EX + 28, g, EX + 28, w)
    b += label(EX + 52, g + 11, "no fee", G, anchor="start")
    b += label(EX + 52, (g + w) / 2 - 8, "the fee", R, anchor="start")
    b += label(EX + 52, (g + w) / 2 + 36, "31% gone", R, anchor="start")
    b += label(EX + 52, w + 11, "1% fee", W, anchor="start")
    b += label(OX + 24, 252, "savings", MUTE, anchor="start")
    b += label(EX + 10, OY + 48, "40 years", MUTE, anchor="end", bg=False)
    return b
