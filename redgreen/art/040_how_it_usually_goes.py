"""Base rates beat inside views: your plan is drawn from the same distribution as everyone's."""
from redgreen.draw import *

TITLE = "How it usually goes"
CAPTION = "Your plan is special. So was everyone else's."
THEME = "thinking"
ALT = ("Ten arrows launched from a start line towards a deadline line. Eight dashed red arrows fall short at "
       "different points, two solid green ones cross it. A short white eleventh arrow at the start is labelled yours.")

START, DEADLINE = 150, 790
ENDS = (540, 680, 900, 450, 620, 735, 500, 930, 590, 700)


def draw():
    b = line(START - 18, 250, START - 18, 830, MUTE, HAIR)
    b += line(DEADLINE, 250, DEADLINE, 740, W, MID)
    for i, end in enumerate(ENDS):
        y = 278 + i * 50
        ok = end > DEADLINE
        b += arrow(START, y, end, y, G if ok else R, MID, dash=not ok)
    b += label(DEADLINE - 24, 236, "8 late", R, anchor="end")
    b += label(DEADLINE + 24, 236, "2 on time", G, anchor="start")
    b += label(DEADLINE, 798, "deadline", MUTE)
    b += arrow(START, 800, 270, 800, W, BOLD)
    b += label(300, 812, "yours", W, anchor="start")
    return b
