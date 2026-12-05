"""Practise the passage that breaks, not the piece that already plays."""
from redgreen.draw import *

TITLE = "Loop the hard bar"
CAPTION = "Playing the whole piece rehearses the easy parts most."
THEME = "learning"
ALT = ("A music staff of eight bars, bar six crowded with notes. Above, a long dashed red loop spans all eight bars, "
       "labelled whole piece x10. Below, a tight solid green loop circles bar six alone, labelled bar 6 x10.")

LEFT, RIGHT, TOP, GAP = 110, 970, 480, 22
BAR = (RIGHT - LEFT) / 8


def note(x, step):
    """A filled note head on the staff; step 0 = bottom line, each step half a gap."""
    y = TOP + 4 * GAP - step * GAP / 2
    return dot(x, y, 10, W) + line(x + 9, y, x + 9, y - 58, W, HAIR)


def draw():
    b = "".join(line(LEFT, TOP + i * GAP, RIGHT, TOP + i * GAP, MUTE, HAIR) for i in range(5))
    b += "".join(line(LEFT + i * BAR, TOP, LEFT + i * BAR, TOP + 4 * GAP, W, HAIR) for i in range(9))
    melody = [(2, 4), (3, 5), (4, 3), (5, 4), (2, 6), (4, 2), (3, 5), (5, 3)]
    for i, (a, c) in enumerate(melody):
        x = LEFT + i * BAR
        if i == 5:  # the hard bar: a run of fast notes
            b += "".join(note(x + 16 + k * 13, 1 + (k * 3) % 7) for k in range(7))
        else:
            b += note(x + BAR * 0.32, a) + note(x + BAR * 0.68, c)
    # the trap: replay everything
    b += path(f"M{LEFT + 20} 410 C{LEFT + 20} 250 {RIGHT - 20} 250 {RIGHT - 20} 372", R, BOLD, dash=True)
    b += arrow(RIGHT - 20, 376, RIGHT - 20, 420, R, BOLD)
    b += label(CX, 245, "whole piece ×10", R)
    # what works: loop the one bar that breaks
    bx = LEFT + 5.5 * BAR
    b += path(f"M{bx - 70} 600 C{bx - 70} 720 {bx + 70} 720 {bx + 70} 600", G, BOLD)
    b += arrow(bx + 70, 620, bx + 70, 590, G, BOLD)
    b += label(bx, 756, "bar 6 ×10", G)
    return b
