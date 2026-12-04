"""Work aimed at a specific person reaches them; work aimed at everyone passes between people."""
from redgreen.draw import *

TITLE = "Make it for one person"
CAPTION = "Aimed at everyone, it lands on no one."
THEME = "creativity"
ALT = ("Top: five dashed red arrows arc from one point over a row of five figures and land in the gaps between "
       "them. Bottom: one solid green arrow goes straight from the same kind of point to one cheering figure.")


def lob(x0, y0, x1, y1, peak, color=R, w=MID):
    """A curved shot that drops vertically onto (x1, y1)."""
    b = path(f"M{x0} {y0} Q{x1} {peak} {x1} {y1}", color, w, dash=True)
    h = 2.8 * w + 6
    return b + poly([(x1 - h * 0.48, y1 - h * 0.88), (x1, y1), (x1 + h * 0.48, y1 - h * 0.88)], color, w)


def draw():
    b = ""
    # Everyone.
    ex, ey, ground = 130, 300, 500
    for x in (470, 600, 730, 860, 975):
        b += fig(x, ground, "stand", 100, W)
    for gx in (405, 535, 665, 795, 918):
        b += lob(ex + 26, ey, gx, ground - 4, 220)
    b += dot(ex, ey, 16, W)
    b += label(X0, ground + 4, "for everyone", R, anchor="start")
    # One.
    ey2, ground2 = 760, 830
    b += dot(ex, ey2, 16, W)
    b += arrow(ex + 30, ey2, 830, ey2, G, BOLD)
    b += fig(890, ground2, "cheer", 180, W)
    b += label(X0, ey2 + 60, "for one", G, anchor="start")
    return b
