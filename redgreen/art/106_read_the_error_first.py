"""A stack trace names the failure on one line; the noise is everything else."""
from redgreen.draw import *

TITLE = "Read the error first"
CAPTION = "One line in the 200 names the fault. Find it first."
THEME = "engineering"
ALT = ("A tall block of grey text lines, the first line white. A dashed red search path wanders through the middle "
       "of the block, labelled 40 min. A short solid green arrow points straight at the bright line, the error.")


def draw():
    left, right, top = 420, 990, 250
    b = line(left, top, right - 80, top, W, BOLD)
    widths = [420, 510, 380, 470, 540, 300, 450, 520, 360, 490]
    for i in range(1, 42):
        y = top + 14 + i * 14
        indent = 40 if i % 7 else 0
        b += line(left + indent, y, left + indent + widths[i % 10] - 120, y, DIM, HAIR)
    # the trap: hunting through the middle
    b += path("M370 560 C420 560 450 420 560 430 C680 440 600 560 720 580 C840 600 860 470 900 520 "
              "C950 590 760 660 640 680 C540 700 520 760 600 800", R, BOLD, dash=True)
    b += label(110, 572, "40 min", R, anchor="start")
    # what works: the first line
    b += arrow(305, top, 395, top, G, BOLD)
    b += label(110, top + 11, "the error", G, anchor="start")
    b += label(110, 820, "200 lines", MUTE, anchor="start")
    return b
