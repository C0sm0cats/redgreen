"""A test that passes without ever having failed tells you nothing about the test."""
from redgreen.draw import *

TITLE = "See it fail first"
CAPTION = "A test that has never failed has never been tested."
THEME = "engineering"
ALT = ("Left: a tick drawn in dashed red, labelled never failed, proves nothing. "
       "Right: a small red cross, an arrow, then a solid green tick, labelled failed first, proves it can.")


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # The trap: a pass nobody has ever seen fail. The shape says yes, the stroke says no.
    b += check(300, 450, 270, R, 14, dash=True)
    b += label(300, 690, "never failed", R)
    b += label(300, 742, "proves nothing", MUTE)
    # What works: red first, then green.
    b += cross(640, 330, 64, R, BOLD)
    b += arrow(690, 345, 760, 420, W, MID, bend=-14)
    b += check(800, 470, 270, G, 14)
    b += label(780, 690, "failed first", G)
    b += label(780, 742, "proves it can", MUTE)
    return b
