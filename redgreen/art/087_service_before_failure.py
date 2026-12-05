"""Bodies get less scheduled maintenance than cars, and fail the expensive way instead."""
from redgreen.draw import *

TITLE = "Service before failure"
CAPTION = "You maintain the car on schedule. You are older than it."
THEME = "health"
ALT = ("Two rows of equal timelines. Top: a small white car, then a line with seven green ticks above seven "
       "check-ups, labelled 8 years, 7 check-ups. Bottom: a white standing figure, then a bare line ending in "
       "a large dashed red burst, labelled 40 years, 0 check-ups.")


def burst(cx, cy, r1, r2, k=7):
    pts = []
    for i in range(2 * k):
        a = math.pi * i / k - math.pi / 2
        r = r1 if i % 2 == 0 else r2
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    return poly(pts, R, MID, dash=True, close=True)


def car(x, y):
    """A small side-view car, body bottom-left at (x, y), 160 px long."""
    b = poly([(x + 32, y - 50), (x + 54, y - 90), (x + 112, y - 90), (x + 136, y - 50)], W, MID)
    b += rect(x, y - 50, 160, 50, W, MID, r=10)
    for wx in (x + 38, x + 122):
        b += circle(wx, y + 4, 22, W, MID, fill=BG)
    return b


def draw():
    x0, x1 = 320, 960
    ya, yb = 330, 640
    # The car: serviced on a schedule.
    b = car(100, ya + 10)
    b += line(x0, ya, x1, ya, W, MID)
    for i in range(7):
        x = x0 + 50 + i * 90
        b += line(x, ya, x, ya - 22, W, MID)
        b += check(x, ya - 62, 40, G, MID)
    b += label(x0, ya + 60, "8 years · 7 check-ups", G, anchor="start")
    # You: never serviced, until it breaks.
    b += fig(180, yb + 90, "stand", 180, W)
    b += line(x0, yb, 840, yb, W, MID)
    b += burst(895, yb, 95, 48)
    b += label(x0, yb + 60, "40 years · 0 check-ups", R, anchor="start")
    b += label(895, yb + 150, "breakdown", R)
    return b
