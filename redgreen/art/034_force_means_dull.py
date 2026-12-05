"""When a cut needs strength, the blade is the thing to fix, not the arm."""
from redgreen.draw import *

TITLE = "Force means dull"
CAPTION = "If it takes muscle, the edge is the problem."
THEME = "craft"
ALT = ("Two wedges driven into two blocks. Left: a blunt dashed red wedge under a huge red arrow leaves barely "
       "a dent. Right: a thin solid green wedge under a small green arrow has split its block in two.")

FLOOR = 820
TOP = 560


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    # The trap: a blunt edge and all the force in the world.
    lx = 290
    b += poly([(lx - 160, FLOOR), (lx - 160, TOP), (lx - 34, TOP), (lx - 26, TOP + 14), (lx + 26, TOP + 14), (lx + 34, TOP),
               (lx + 160, TOP), (lx + 160, FLOOR)], W, MID)
    b += poly([(lx - 95, 400), (lx + 95, 400), (lx + 26, TOP + 2), (lx - 26, TOP + 2)], R, BOLD, dash=True, close=True)
    b += arrow(lx, 214, lx, 372, R, 16, dash=True)
    b += label(lx + 50, 270, "dull", R, anchor="start")
    b += label(lx + 50, 322, "80 kg", MUTE, anchor="start")
    # What works: a keen edge and a light tap.
    rx, lean, gap = 760, 20, 17
    for s in (-1, 1):
        b += poly([(rx + s * 4, FLOOR), (rx + s * 160, FLOOR), (rx + s * (160 + lean), TOP),
                   (rx + s * gap, TOP)], W, MID, close=True)
    b += poly([(rx - 28, 400), (rx + 28, 400), (rx, 720)], G, MID, close=True, fill=G)
    b += arrow(rx, 290, rx, 372, G, MID)
    b += label(rx + 50, 318, "sharp", G, anchor="start")
    b += label(rx + 50, 370, "5 kg", MUTE, anchor="start")
    return b
