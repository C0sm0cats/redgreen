"""Openings are hard because nothing exists yet to introduce; write the body first and the opening last."""
from redgreen.draw import *

TITLE = "Start in the middle"
CAPTION = "The first line is easiest to write last."
THEME = "creativity"
ALT = ("Two pages. On the left only the first line exists, dashed red behind a waiting cursor, and the rest is "
       "blank. The right one is full: writing began at a dot on the fourth line, and an arrow loops from the last "
       "line back up to the first, which is solid green.")

TOP, PAGE_W, PAGE_H, ROWS, PITCH = 225, 340, 530, 9, 52
WIDTHS = (250, 260, 190, 260, 230, 260, 250, 260, 150)  # line lengths; the short ones end paragraphs


def page(x):
    return rect(x, TOP, PAGE_W, PAGE_H, W, MID, r=8)


def row(i):
    return TOP + 57 + i * PITCH


def draw():
    # The trap: waiting for the perfect opening, with nothing yet to open.
    lx = 85
    b = page(lx)
    b += line(lx + 40, row(0) - 20, lx + 40, row(0) + 20, W, MID)  # the cursor
    b += line(lx + 66, row(0), lx + 40 + WIDTHS[0], row(0), R, BOLD, dash=True)
    for i in range(1, ROWS):
        b += line(lx + 40, row(i), lx + 40 + WIDTHS[i], row(i), DIM, HAIR)
    b += label(lx + PAGE_W / 2, 820, "line 1 · 2 hours", R)
    # What works: begin where it is easy, come back for the opening.
    rx = 590
    b += page(rx)
    for i in range(1, ROWS):
        b += line(rx + 40, row(i), rx + 40 + WIDTHS[i], row(i), W, MID)
    b += dot(rx + 40, row(3), 15, W)
    b += label(rx - 26, row(3) + 11, "start", MUTE, anchor="end")
    b += line(rx + 40, row(0), rx + 40 + WIDTHS[0], row(0), G, BOLD)
    b += arrow(rx + PAGE_W + 26, row(ROWS - 1), rx + PAGE_W + 26, row(0), G, MID, bend=34)
    b += label(rx + PAGE_W / 2, 820, "line 1 · written last", G)
    return b
