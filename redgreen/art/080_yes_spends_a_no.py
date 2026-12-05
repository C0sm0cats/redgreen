"""Opportunity cost: a full week has no free room, so every new yes pushes something else out."""
from redgreen.draw import *

TITLE = "Yes spends a no"
CAPTION = "The week was already full. Something just fell out."
THEME = "thinking"
ALT = ("A shelf holding five blocks, labelled 1 week, 5 slots. A green arrow pushes a new solid green block in at the "
       "left; at the right end, a dashed red block tumbles off along a dashed red curve.")

SHELF, BH, BW, GAP, LEFT = 640, 200, 104, 16, 208


def draw():
    top = SHELF - BH
    b = line(LEFT - 8, SHELF, LEFT + 5 * BW + 4 * GAP + 8, SHELF, W, MID)
    for i in range(5):
        x = LEFT + i * (BW + GAP)
        b += rect(x, top, BW, BH, G, MID, fill=G, r=6) if i == 0 else rect(x, top, BW, BH, W, MID, r=6)
    b += arrow(90, top + BH / 2, LEFT - 22, top + BH / 2, G, BOLD)
    b += label(LEFT + BW / 2, SHELF + 60, "yes", G)
    # The week, measured: no room was ever free.
    right = LEFT + 5 * BW + 4 * GAP
    b += dim(LEFT, top - 50, right, top - 50)
    b += label((LEFT + right) / 2, top - 82, "1 week · 5 slots", MUTE)
    # The one pushed off the end.
    fx, fy = 893, 690
    b += path(f"M{right + 14} {top + 30} Q{fx - 20} {top + 10} {fx - 4} {fy - 146}", R, MID, dash=True)
    b += group(rect(-BW / 2, -BH / 2, BW, BH, R, MID, dash=True, r=6), fx, fy, 28)
    b += label(fx, 846, "the no", R)
    return b
