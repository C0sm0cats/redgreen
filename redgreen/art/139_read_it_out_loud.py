"""The ear catches the clumsy sentence that the eye forgives."""
from redgreen.draw import *

TITLE = "Read it out loud"
CAPTION = "The ear trips over the sentence the eye skated past."
THEME = "creativity"
ALT = ("A page of text lines, one of them a tangled scribble. On the left a dashed red arrow, labelled eye, runs "
       "straight down past the tangle. On the right a solid green voice wave snags exactly at the tangle, with a tick.")

PX0, PX1, PY0, PY1 = 330, 750, 220, 830
ROWS = [270 + i * 62 for i in range(9)]
KNOT = 4


def draw():
    b = rect(PX0, PY0, PX1 - PX0, PY1 - PY0, W, MID)
    for i, y in enumerate(ROWS):
        right = PX1 - 40 - (i % 3) * 50
        if i == KNOT:
            k = PX0 + 190
            b += path(f"M{PX0 + 40} {y} L{k - 40} {y} C{k + 80} {y - 50} {k - 80} {y - 50} {k + 40} {y} "
                      f"C{k + 110} {y + 40} {k + 60} {y - 50} {k + 130} {y - 10} L{right} {y}", W, MID)
        else:
            b += line(PX0 + 40, y, right, y, W, MID)
    # Red: the eye slides down and misses it.
    b += arrow(250, ROWS[0], 250, ROWS[-1], R, BOLD, dash=True)
    b += label(250, ROWS[0] - 30, "eye", R)
    # Green: the ear catches on it.
    x, d, y = 860, f"M860 {ROWS[0]}", ROWS[0]
    knot = ROWS[KNOT]
    while y < ROWS[-1]:
        amp = 70 if abs(y + 20 - knot) < 30 else 14
        d += f" Q{x + amp} {y + 10} {x} {y + 20} Q{x - amp} {y + 30} {x} {y + 40}"
        y += 40
    b += path(d, G, MID)
    b += check(x + 100, knot - 10, 50, G, BOLD)
    b += label(x, ROWS[0] - 30, "ear", G)
    return b
