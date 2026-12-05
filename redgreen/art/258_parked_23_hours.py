"""A car costs by the month but works by the hour; most of the bill is for standing still."""
from redgreen.draw import *

TITLE = "Parked 23 hours"
CAPTION = "The car is a monthly bill that moves one hour a day."
THEME = "money"
ALT = ("A 24-hour bar under a white car. The first hour is solid green, labelled driving, 1 h. "
       "The other 23 hours are one long dashed red block, labelled parked 23 h, paying.")


def car(x, y, w=300):
    """Car of width w, wheels on y, left edge x."""
    h = w * 0.36
    body = poly([(x, y - 22), (x, y - h * 0.55), (x + w * 0.22, y - h * 0.6), (x + w * 0.34, y - h),
                 (x + w * 0.7, y - h), (x + w * 0.82, y - h * 0.6), (x + w, y - h * 0.5), (x + w, y - 22)],
                W, MID, close=True)
    return body + circle(x + w * 0.22, y - 14, 26, W, MID, fill=BG) + circle(x + w * 0.78, y - 14, 26, W, MID, fill=BG)


def draw():
    left, right, top, h = 110, 970, 520, 170
    hour = (right - left) / 24
    cw = 440
    b = car(CX - cw / 2, top - 22, cw)
    b += rect(left, top, hour, h, G, MID, fill=G)
    b += rect(left + hour + 12, top, right - left - hour - 12, h, R, BOLD, dash=True)
    for i in range(1, 24):
        b += line(left + i * hour, top + h + 14, left + i * hour, top + h + 30, MUTE, HAIR)
    b += label(left, top + h + 80, "driving · 1 h", G, anchor="start")
    b += label(right, top + h + 80, "parked 23 h, paying", R, anchor="end")
    return b
