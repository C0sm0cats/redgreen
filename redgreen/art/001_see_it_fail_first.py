"""A test that passes without ever having failed tells you nothing about the test."""
from redgreen.draw import *

TITLE = "See it fail first"
CAPTION = "A test that has never failed has never been tested."
THEME = "engineering"
ALT = ("Left: a tick drawn in dashed red, labelled never failed, 0 failures seen. "
       "Right: a red cross, an arrow, then a solid green tick, labelled failed first, 1 failure seen.")


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # The trap: a pass nobody has ever seen fail. The shape says yes, the stroke says no.
    b += check(300, 450, 270, R, 14, dash=True)
    b += label(300, 690, "never failed", R)
    b += label(300, 742, "0 failures seen", MUTE)
    # What works: red first, then green.
    b += cross(645, 320, 110, R, BOLD)
    b += arrow(705, 355, 775, 435, W, BOLD, bend=-14)
    b += check(830, 480, 250, G, 14)
    b += label(780, 690, "failed first", G)
    b += label(780, 742, "1 failure seen", MUTE)
    return b
