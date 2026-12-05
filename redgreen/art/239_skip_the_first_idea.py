"""The obvious idea comes to everyone; the distinct one usually comes after it."""
from redgreen.draw import *

TITLE = "Skip the first idea"
CAPTION = "The first idea to arrive arrives for everyone else too."
THEME = "creativity"
ALT = ("A crowd of seven small figures, most reaching up at the same circle, drawn as a dashed red outline. "
       "Further off to the right, one figure stands alone beside a different shape, a solid green triangle.")


def draw():
    cx, cy = 345, 400
    b = circle(cx, cy, 90, R, BOLD, dash=True)
    b += label(cx, 270, "first idea", R)
    for i, x in enumerate((120, 195, 270, 345, 420, 495, 570)):
        pose = "stand" if x == 345 else "reach"
        b += fig(x, 790 - (i % 2) * 18, pose, 140 + (i % 3) * 8, W, flip=x > 345)
    b += label(cx, 842, "7 people", MUTE)
    # One person, elsewhere.
    tx, ty = 860, 420
    b += poly([(tx, ty - 95), (tx + 90, ty + 70), (tx - 90, ty + 70)], G, BOLD, close=True)
    b += label(tx, 270, "later idea", G)
    b += fig(800, 790, "reach", 200)
    b += label(860, 842, "1 person", MUTE)
    return b
