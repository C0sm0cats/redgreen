"""Among loud designs, the calm one is the one that stands out."""
from redgreen.draw import *

TITLE = "Quiet in a loud room"
CAPTION = "When every poster shouts, the plain one gets read."
THEME = "creativity"
ALT = ("A wall of nine posters. Eight are filled with dashed red zigzags. One plain poster holds a single "
       "solid green line, and a figure standing on the right faces it.")


def draw():
    w, h, gx, gy, left, top = 150, 170, 30, 30, 100, 215
    b = ""
    for i in range(9):
        col, row = i % 3, i // 3
        x, y = left + col * (w + gx), top + row * (h + gy)
        b += rect(x, y, w, h, W, MID)
        if (col, row) == (1, 1):
            b += line(x + 30, y + h / 2, x + w - 30, y + h / 2, G, BOLD)
            continue
        for k in range(2):
            zy = y + 55 + 60 * k
            pts = [(x + 22 + 21.5 * j, zy + (-18 if j % 2 else 18)) for j in range(6)]
            b += poly(pts, R, MID, dash=True)
    # The one people stop at.
    fx = 760
    b += fig(fx, 780, "stand", 250, W, flip=True)
    hx, hy = joints(fx, 780, "stand", 250, flip=True)["head"]
    b += arrow(hx - 40, hy, 100 + 2 * w + gx + 25, top + h + gy + h / 2, MUTE, HAIR)
    b += label(370, 835, "8 shouting", R)
    b += label(fx, 835, "1 read", G)
    return b
