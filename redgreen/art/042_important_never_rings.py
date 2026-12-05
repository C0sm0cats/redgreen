"""Urgency announces itself; importance is big and silent, so it loses every contest for attention."""
from redgreen.draw import *

TITLE = "Important never rings"
CAPTION = "Three things rang today. The big one never will."
THEME = "work"
ALT = ("Left: three small dashed red circles stacked, each with ringing marks on both sides. A white figure runs "
       "towards them, its back to a large solid green circle on the right that holds one unopened white box.")

BELLS = [(180, 330), (180, 520), (180, 710)]


def ring(x, y, r):
    return arc(x, y, r + 22, 55, 125, R, MID) + arc(x, y, r + 22, 235, 305, R, MID)


def draw():
    b = ""
    # The trap: small things that ring, and the person running to answer them.
    for x, y in BELLS:
        b += circle(x, y, 38, R, MID, dash=True) + ring(x, y, 38)
    b += label(180, 820, "3 urgent", R)
    b += fig(430, 800, "run", 200, W, flip=True)
    # What works: the big thing, silent, still waiting.
    b += circle(770, 520, 200, G, BOLD)
    b += rect(714, 492, 112, 84, W, MID) + rect(700, 462, 140, 30, W, MID)  # an unopened box and its lid
    b += line(770, 462, 770, 576, W, MID)
    b += label(770, 285, "1 important", G)
    b += label(770, 780, "waiting since monday", MUTE)
    return b
