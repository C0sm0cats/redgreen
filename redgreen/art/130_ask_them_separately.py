"""Opinions gathered after a discussion are one opinion repeated."""
from redgreen.draw import *

TITLE = "Ask them separately"
CAPTION = "Three opinions that talked first count as one."
THEME = "thinking"
ALT = ("Top: three people in a row pass a dashed red arrow from one to the next, and a single mark reaches the "
       "board. Bottom: three people each send their own solid green arrow straight to the board, which shows three marks.")


def board(x, y, marks, color):
    b = rect(x, y - 90, 150, 180, W, MID)
    for i in range(marks):
        b += line(x + 30, y - 50 + i * 50, x + 120, y - 50 + i * 50, color, BOLD)
    return b


def draw():
    # Top: they talk first, one answer arrives.
    y = 430
    for i in range(3):
        b = (b if i else "") + fig(140 + i * 170, y, "stand", 160)
    for i in range(2):
        b += arrow(175 + i * 170, y - 120, 270 + i * 170, y - 120, R, MID, dash=True)
    b += arrow(515, y - 120, 760, y - 120, R, MID, dash=True)
    b += board(820, y - 100, 1, R)
    b += label(895, y + 60, "1 answer", R)
    # Bottom: each answers alone.
    y = 800
    for i in range(3):
        b += fig(140 + i * 170, y, "stand", 160)
        b += arrow(140 + i * 170, y - 172, 800, y - 170 + i * 50, G, MID, bend=(-44, -34, -12)[i])
    b += board(820, y - 120, 3, G)
    b += label(895, y + 20, "3 answers", G)
    return b
