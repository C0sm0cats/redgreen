"""Advice from many is cheap; requiring everyone's approval stops the work."""
from redgreen.draw import *

TITLE = "One decider"
CAPTION = "Consulting five is fast. Needing five yeses is not."
THEME = "teams"
ALT = ("Top: a white document, a short dashed red arrow that stops before a row of five empty dashed red rings. "
       "Bottom: four small white figures and a grey arrow lead to one green figure, and a solid green arrow runs from "
       "the same document to a green tick.")


def doc(x, y):
    b = rect(x, y, 100, 130, W, MID)
    for k in range(3):
        b += line(x + 22, y + 34 + k * 30, x + 78, y + 34 + k * 30, W, HAIR)
    return b


def draw():
    # Red: five approvals, none given.
    yt = 360
    b = doc(110, yt - 65)
    b += arrow(240, yt, 330, yt, R, MID, dash=True)
    for k in range(5):
        b += circle(400 + k * 115, yt, 36, R, MID, dash=True)
    b += label(630, yt + 92, "needs 5 yeses", R)
    b += line(100, 500, 980, 500, DIM, HAIR)
    # Green: four consulted, one decides.
    yb = 740
    b += doc(110, yb - 65)
    b += arrow(240, yb, 860, yb, G, BOLD)
    b += check(925, yb, 64)
    feet = yb - 50
    gx = 720
    for x in (300, 370, 440, 510):
        b += fig(x, feet, "stand", 100)
    b += arrow(560, feet - 60, 670, feet - 60, MUTE, HAIR)
    b += fig(gx, feet, "stand", 150, G, flip=True)
    b += label(550, yb + 74, "4 asked · 1 decides", G)
    return b
