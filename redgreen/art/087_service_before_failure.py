"""Bodies get less scheduled maintenance than cars, and fail the expensive way instead."""
from redgreen.draw import *

TITLE = "Service before failure"
CAPTION = "You maintain the car on schedule. You are older than it."
THEME = "health"
ALT = ("Two timelines. The upper one, labelled car, carries small green ticks at regular intervals. "
       "The lower one, labelled you, is empty for most of its length, then ends in a large dashed red burst.")


def burst(cx, cy, r1, r2, k=7):
    pts = []
    for i in range(2 * k):
        a = math.pi * i / k - math.pi / 2
        r = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly(pts, R, MID, dash=True, close=True)


def draw():
    b = ""
    x0, x1 = 210, 980
    ya, yb = 370, 650
    b += label(X0, ya + 11, "car", MUTE, anchor="start")
    b += label(X0, yb + 11, "you", MUTE, anchor="start")
    b += line(x0, ya, x1, ya, W, MID)
    for i in range(7):
        x = x0 + 50 + i * 115
        b += line(x, ya, x, ya - 22, W, MID)
        b += check(x, ya - 62, 40, G, MID)
    b += label(x0 + 50, ya + 60, "check-up", G, anchor="start")
    b += line(x0, yb, 768, yb, W, MID)
    b += burst(870, yb, 120, 58)
    b += label(870, yb + 170, "breakdown", R)
    return b
