"""One large value drags the mean away from every real case; the median stays with the crowd."""
from redgreen.draw import *

TITLE = "Nobody is the average"
CAPTION = "Nine earn 30 and one earns 300. The average is 57."
THEME = "thinking"
ALT = ("Ten white bars on a baseline: nine short ones of equal height and one very tall one at the right. "
       "A dashed red line labelled average 57 runs just above the short bars, touching none of them. "
       "A solid green line on the short bars' tops is labelled typical 30.")

BASE = 790
K = 1.8          # px per unit
BW, GAP = 54, 30


def draw():
    xs = [130 + i * (BW + GAP) for i in range(10)]
    avg_y = BASE - 57 * K
    b = line(110, avg_y, 860, avg_y, R, BOLD, dash=True)
    b += line(100, BASE, 980, BASE, MUTE, HAIR)
    for i, x in enumerate(xs):
        h = (300 if i == 9 else 30) * K
        b += rect(x, BASE - h, BW, h, W, MID, fill=W)
    b += line(xs[0], BASE - 30 * K, xs[8] + BW, BASE - 30 * K, G, BOLD)
    b += label(xs[9] + BW / 2, BASE - 300 * K - 24, "300", MUTE)
    b += label(xs[0], avg_y - 36, "average 57", R, anchor="start")
    b += label(xs[0], BASE + 48, "typical 30", G, anchor="start")
    return b
