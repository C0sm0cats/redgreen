"""A count without its denominator says nothing about the risk."""
from redgreen.draw import *

TITLE = "Twelve out of how many?"
CAPTION = "The headline kept the twelve and dropped the million."
THEME = "thinking"
ALT = ("Left: a huge number 12 drawn in dashed red, standing alone. Right: a solid green frame filled with a grid "
       "of grey dots, labelled 1,000,000 trips, with twelve white dots scattered among them.")


def draw():
    # the trap: the count alone
    b = poly([(140, 340), (200, 280), (200, 660)], R, BOLD + 4, dash=True)
    b += path("M270 360 C270 270 440 260 440 360 C440 450 300 540 270 660 L450 660", R, BOLD + 4, dash=True)
    b += label(290, 740, "12 accidents", R)
    # what works: the count inside its whole
    fx, fy, fw, fh = 540, 250, 440, 440
    b += rect(fx, fy, fw, fh, G, BOLD)
    step = 22
    hits = {(2, 3), (5, 14), (9, 7), (12, 17), (16, 2), (3, 11), (14, 10), (7, 18), (17, 15), (10, 1), (1, 16), (18, 6)}
    for i in range(19):
        for j in range(19):
            x, y = fx + 22 + i * step, fy + 22 + j * step
            b += dot(x, y, 7, W) if (i, j) in hits else dot(x, y, 3, DIM)
    b += label(fx + fw / 2, 740, "1,000,000 trips", G)
    return b
