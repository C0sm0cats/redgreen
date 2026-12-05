"""The few who complain are loud; the many who are content say nothing."""
from redgreen.draw import *

TITLE = "The loud three"
CAPTION = "Three angry reviews. A thousand silent buyers."
THEME = "thinking"
ALT = ("Three large dashed red speech bubbles, each rated 1/5, stand in front of a dense grid of small "
       "solid green dots that fills the stage, labelled 1,000 kept it.")


def bubble(x, y, w, h):
    r = 24
    d = (f"M{x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} "
         f"H{x + 100} L{x + 40} {y + h + 55} L{x + 55} {y + h} H{x + r} Q{x} {y + h} {x} {y + h - r} V{y + r} "
         f"Q{x} {y} {x + r} {y} Z")
    return path(d, R, BOLD, dash=True, fill=BG)


def draw():
    b = ""
    for i in range(40):
        for j in range(25):
            b += dot(104 + 22.5 * i, 222 + 22.5 * j, 6, G)
    spots = ((140, 300, 250, 150), (420, 420, 250, 150), (700, 300, 250, 150))
    for x, y, w, h in spots:
        b += bubble(x, y, w, h)
        b += label(x + w / 2, y + h / 2 + 11, "1/5", R, size=44)
    b += label(CX, 835, "1,000 kept it", G)
    return b
