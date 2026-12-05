"""A short book read to the end teaches more than a long one abandoned early."""
from redgreen.draw import *

TITLE = "Finish the thin book"
CAPTION = "A short book finished beats a long one at page 40."
THEME = "learning"
ALT = ("Two books standing spine out on a shelf. A thick white book has a dashed red bookmark line just inside its "
       "front cover and a cross above, labelled p. 40 / 900. A thin book filled solid green has a tick above.")

SHELF = 740


def book(x0, x1, top, fill=None):
    """A closed book standing on the shelf, spine out, with two bands across the spine."""
    h = SHELF - 6 - top
    b = rect(x0, top, x1 - x0, h, W, MID, fill=fill)
    for y in (top + 34, SHELF - 40):
        b += line(x0 + 4, y, x1 - 4, y, BG if fill else W, HAIR)
    return b


def draw():
    b = line(100, SHELF, 1000, SHELF, W, BOLD)
    # The thick book, stalled near the front cover.
    x0, x1, top = 150, 500, 290
    b += book(x0, x1, top)
    mark = x0 + 16 + 350 * 40 / 900
    b += line(mark, top - 60, mark, SHELF - 14, R, BOLD, dash=True)
    b += cross((x0 + x1) / 2, top - 50, 60)
    b += label(x0, SHELF + 70, "p. 40 / 900", R, anchor="start")
    # The thin book, read to the back cover.
    x0, x1, top = 760, 840, 420
    b += book(x0, x1, top, fill=G)
    b += line(x1 - 14, top, x1 - 14, top - 60, G, BOLD)
    b += check((x0 + x1) / 2, top - 130, 90, G, BOLD)
    b += label(x1 + 10, SHELF + 70, "p. 120 / 120", G, anchor="end")
    return b
