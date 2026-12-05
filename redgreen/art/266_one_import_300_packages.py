"""One dependency line can pull in hundreds of packages written by strangers."""
from redgreen.draw import *

TITLE = "One import, 300 packages"
CAPTION = "One added line, three hundred strangers trusted."
THEME = "engineering"
ALT = ("Left: one white box labelled one line fans out through dashed red branches into rows of many small red "
       "squares, labelled 300 packages. Right: the same white box with one solid green arrow to a single green box, "
       "the standard library.")


def draw():
    b = ""
    # The trap: one line, a whole tree behind it.
    root = (345, 290)
    b += rect(root[0] - 90, root[1] - 40, 180, 80, W, MID)
    b += label(root[0], root[1] + 11, "1 line", W)
    left, right = 100, 590
    rows = [(430, 4), (580, 12), (730, 24)]
    prev = [root]
    prev_y = root[1] + 40
    for y, count in rows:
        step = (right - left) / (count - 1)
        pts = [(left + i * step, y) for i in range(count)]
        for i, (x, yy) in enumerate(pts):
            px, py = prev[i * len(prev) // count]
            b += line(px, prev_y, x, yy - 12, R, HAIR, dash=True)
        size = 26 if count < 20 else 16
        for x, yy in pts:
            b += rect(x - size / 2, yy - size / 2, size, size, R, HAIR, fill=R)
        prev, prev_y = pts, y + size / 2
    b += label(345, 815, "300 packages", R)
    # What works: the same line, served by the standard library.
    sx = 830
    b += rect(sx - 90, 250, 180, 80, W, MID)
    b += label(sx, 301, "1 line", W)
    b += arrow(sx, 345, sx, 500, G, BOLD)
    b += rect(sx - 70, 530, 140, 140, G, MID, fill=G)
    b += check(sx, 600, 70, BG, BOLD)
    b += label(sx, 730, "standard library", G)
    b += label(sx, 780, "0 strangers", MUTE)
    return b
