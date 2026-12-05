"""Every line you remove is one that can no longer fail; every line you add is a new way to."""
from redgreen.draw import *

TITLE = "The safest line"
CAPTION = "Code you delete never breaks at three in the morning."
THEME = "engineering"
ALT = ("Two columns of code drawn as white bars. In the left one, three lines are grey ghosts, each marked "
       "with a green minus in the margin, and a green tick at 03:00. The right one is taller: four dashed red lines are added, one with a red cross.")

IND, BAR = 38, 14
# (indent level, length) for the original ten lines
CODE = [(0, 250), (1, 190), (1, 230), (2, 150), (2, 200), (1, 120), (1, 210), (2, 170), (1, 140), (0, 60)]


def draw():
    b = ""
    # Left: the same ten lines, three of them deleted.
    left, y0, step = 150, 312, 44
    for i, (lvl, length) in enumerate(CODE):
        x, y = left + lvl * IND, y0 + i * step
        if i in (2, 5, 6):
            b += line(x, y, x + length, y, DIM, BAR)
            b += line(left - 66, y, left - 26, y, G, BOLD)  # diff gutter: deleted
        else:
            b += line(x, y, x + length, y, W, BAR)
    b += label(left - 66, 835, "−3 lines", G, anchor="start")
    b += check(505, 532, 44, G, BOLD)
    b += label(505, 602, "03:00", MUTE)
    # Right: the same ten lines, four more added.
    right, y0, step = 590, 250, 40
    added = {3: (2, 189), 6: (2, 146), 7: (3, 146), 11: (2, 189)}  # whole dashes
    rows, it = [], iter(CODE)
    for i in range(14):
        rows.append((added[i], True) if i in added else (next(it), False))
    for i, ((lvl, length), new) in enumerate(rows):
        x, y = right + lvl * IND, y0 + i * step
        b += line(x, y, x + length, y, R if new else W, BAR if not new else BOLD, dash=new)
    b += cross(950, y0 + 7 * step, 40, R, BOLD)
    b += label(right, 835, "+4 lines", R, anchor="start")
    b += label(950, y0 + 7 * step + 70, "03:00", MUTE)
    return b
