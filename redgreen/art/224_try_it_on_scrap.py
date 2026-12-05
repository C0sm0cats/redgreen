"""Test a new cut on an offcut before the expensive board."""
import math

from redgreen.draw import *

TITLE = "Try it on scrap"
CAPTION = "Practice on the good wood is the costliest kind."
THEME = "craft"
ALT = ("Top: a long good board with a wavy dashed red cut across it and a red cross. Bottom: a small scrap "
       "offcut with the same wavy cut in white, an arrow, then the good board with a clean solid green cut and a green tick.")


def board(x, y, w, h):
    b = rect(x, y, w, h, W, MID)
    for i in (1, 2):  # grain
        b += line(x + 30, y + i * h / 3, x + w - 30, y + i * h / 3, DIM, HAIR)
    return b


def wobble(x, y, h):
    """A wavering hand-saw cut from the top edge of a board to the bottom."""
    return [(x + 18 * math.sin(i / 2.2) + i * 1.6, y + i * h / 15) for i in range(16)]


def draw():
    # Top: the first cut goes into the good board.
    y, h = 260, 130
    b = board(120, y, 860, h)
    b += poly(wobble(548, y, h), R, BOLD, dash=True)
    b += cross(660, y + h / 2, 56, R, BOLD)
    b += label(120, y - 26, "first cut, good board", R, anchor="start")
    # Bottom: the first cut goes into scrap.
    y = 600
    b += board(120, y, 200, h)
    b += poly(wobble(208, y, h), W, MID)
    b += arrow(360, y + h / 2, 440, y + h / 2, W, MID)
    b += board(480, y, 500, h)
    b += line(730, y - 20, 730, y + h + 20, G, BOLD)
    b += check(730, y + h + 70, 50, G, BOLD)
    b += label(120, y - 50, "first cut, scrap", MUTE, anchor="start")
    b += label(730, y - 50, "second cut", G)
    return b
