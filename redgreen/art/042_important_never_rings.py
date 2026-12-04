"""Urgency announces itself; importance is big and silent, so it loses every contest for attention."""
from redgreen.draw import *

TITLE = "Important never rings"
CAPTION = "The urgent thing rings. The important thing waits."
THEME = "work"
ALT = ("Five small dashed red circles, each with short ringing marks on both sides, crowd the left. "
       "To the right sits one large silent solid green circle, four times their size.")

BELLS = [(170, 290), (330, 390), (170, 500), (330, 610), (170, 720)]


def ring(x, y, r):
    b = ""
    for k in (1, 2):
        b += arc(x, y, r + 20 * k, 55, 125, R, HAIR + 1) + arc(x, y, r + 20 * k, 235, 305, R, HAIR + 1)
    return b


def draw():
    b = ""
    for x, y in BELLS:
        b += circle(x, y, 38, R, MID, dash=True) + ring(x, y, 38)
    b += label(250, 820, "5 urgent", R)
    b += circle(720, 520, 250, G, BOLD)
    b += label(720, 515, "1 important", G)
    b += label(720, 565, "silent", MUTE)
    return b
