"""Guessing before seeing the answer, even wrongly, makes the answer stick."""
from redgreen.draw import *

TITLE = "Guess before you read"
CAPTION = "A wrong guess first makes the right answer stick."
THEME = "learning"
ALT = ("Two rows of cards. Top: a question card, an answer card, then a dashed red memory line that sinks "
       "to the floor, labelled forgotten. Bottom: a question card, a crossed-out guess, the answer card, "
       "then a solid green line that stays high, labelled kept.")


def card(x, y, text, w=110):
    return rect(x - w / 2, y - 55, w, 110, W, MID, r=10) + label(x, y + 11, text, W)


def draw():
    # The trap: read the answer straight away; it fades.
    top = 350
    b = card(150, top, "?") + arrow(215, top, 265, top, MUTE, HAIR) + card(330, top, "A")
    b += line(400, top + 120, 970, top + 120, MUTE, HAIR)
    b += path(f"M410 {top} C560 {top} 600 {top + 115} 960 {top + 115}", R, BOLD, dash=True)
    b += label(960, top - 30, "forgotten", R, anchor="end")
    # What works: guess first, even wrong, then read.
    low = 680
    b += card(150, low, "?") + arrow(215, low, 265, low, MUTE, HAIR)
    b += rect(275, low - 55, 150, 110, W, MID, r=10)
    b += line(300, low - 30, 400, low + 30, W, MID) + line(300, low + 30, 400, low - 30, W, MID)
    b += label(350, low + 95, "guess", MUTE)
    b += arrow(435, low, 485, low, MUTE, HAIR) + card(550, low, "A")
    b += line(620, low + 120, 970, low + 120, MUTE, HAIR)
    b += path(f"M630 {low} C760 {low} 800 {low + 20} 960 {low + 20}", G, BOLD)
    b += label(960, low - 40, "kept", G, anchor="end")
    return b
