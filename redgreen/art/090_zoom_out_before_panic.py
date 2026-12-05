"""A drop that fills the screen is often a notch in the long run."""
from redgreen.draw import *

TITLE = "Zoom out before panic"
CAPTION = "Today’s cliff is a notch on the ten-year chart."
THEME = "thinking"
ALT = ("Left: a framed close-up of a steep dashed red plunge, labelled today. Right: a long solid green line "
       "rising across the stage with one tiny notch, inside a small box joined by thin lines to the close-up frame.")

# The drop, in a unit box (x right, y down): drawn huge on the left, tiny on the right.
NOTCH = [(0, .30), (.14, .22), (.26, .30), (.38, .16), (.5, .24), (.58, .86), (.72, .76), (.84, .82), (1, .72)]


def draw():
    b = ""
    # The ten-year line, rising with small wiggles; the notch sits in a small box.
    bx, by, bs = 620, 448, 56
    notch = [(bx + x * bs, by + y * bs) for x, y in NOTCH]
    long_ = [(90, 830), (180, 790), (240, 795), (320, 730), (400, 690), (460, 650), (540, 560), (600, 470)]
    long_ += notch + [(720, 470), (790, 420), (850, 400), (920, 320), (990, 236)]
    # Close-up frame and zoom guides.
    fx, fy, fw, fh = 90, 220, 380, 320
    b += line(fx + fw, fy, bx - 4, by - 4, DIM, HAIR)
    b += line(fx + fw, fy + fh, bx - 4, by + bs + 4, DIM, HAIR)
    b += rect(fx, fy, fw, fh, W, MID)
    close = [(fx + 26 + x * (fw - 52), fy + 10 + y * (fh - 20)) for x, y in NOTCH]
    b += poly(close, R, BOLD, dash=True)
    b += rect(bx - 4, by - 4, bs + 8, bs + 8, W, HAIR)
    b += poly(long_, G, BOLD)
    b += label(fx, fy + fh + 54, "today", R, anchor="start")
    b += label(990, 486, "10 years", G, anchor="end")
    return b
