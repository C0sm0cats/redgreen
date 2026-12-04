"""Constraints give a creative problem edges to push against; an open field gives nothing."""
from redgreen.draw import *

TITLE = "Fences make the game"
CAPTION = "A blank page is harder than three rules and a deadline."
THEME = "creativity"
ALT = ("Left: a large empty field outlined in grey with one short aimless dashed red squiggle in it. Right: a "
       "small white square fence with posts, packed edge to edge with an intricate solid green path that fills every corner.")


def hilbert(order):
    """Points of a Hilbert curve on a 2^order grid, in grid units."""
    def d2xy(n, d):
        x = y = 0
        s, t = 1, d
        while s < n:
            rx = 1 & (t // 2)
            ry = 1 & (t ^ rx)
            if ry == 0:
                if rx == 1:
                    x, y = s - 1 - x, s - 1 - y
                x, y = y, x
            x, y = x + s * rx, y + s * ry
            t //= 4
            s *= 2
        return x, y
    n = 2 ** order
    return [d2xy(n, d) for d in range(n * n)]


def draw():
    # The trap: all the room in the world, and nowhere to start.
    fx, fy, fw, fh = 90, 240, 470, 520
    b = rect(fx, fy, fw, fh, MUTE, HAIR)
    b += path("M250 560 C270 520 320 540 300 500 C280 460 240 480 262 440 C280 410 330 430 345 400",
              R, BOLD, dash=True)
    b += label(fx + fw / 2, 820, "no rules", R)
    # What works: a small fence, and a path that uses every edge of it.
    side, x0, y0 = 300, 660, 350
    b += rect(x0, y0, side, side, W, MID)
    for i in range(3):
        for j in range(3):
            if (i, j) != (1, 1):
                b += dot(x0 + i * side / 2, y0 + j * side / 2, 12, W)
    cell = side / 8
    pts = [(x0 + cell / 2 + i * cell, y0 + side - cell / 2 - j * cell) for i, j in hilbert(3)]
    b += poly(pts, G, MID)
    b += label(x0 + side / 2, 820, "3 rules · 1 hour", G)
    return b
