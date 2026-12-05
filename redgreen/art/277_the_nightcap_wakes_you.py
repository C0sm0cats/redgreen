"""Alcohol before bed speeds sleep onset but fragments the second half of the night."""
from redgreen.draw import *

TITLE = "The nightcap wakes you"
CAPTION = "A nightcap brings sleep sooner and wakes you at three."
THEME = "health"
ALT = ("Two sleep-depth charts from 23:00 to 07:00. Top: a dashed red line drops fast into deep sleep, then turns "
       "shallow and broken, reaching awake at 03:00. Bottom: a solid green line rolls through even sleep cycles "
       "until 07:00.")

L, RT = 225, 980
PH = (RT - L) / 8  # px per hour


def x(hour):
    """Hours after 23:00."""
    return L + hour * PH


def axis(top, bottom):
    return line(L, top, L, bottom, MUTE, HAIR) + line(L, bottom, RT, bottom, MUTE, HAIR)


def draw():
    # The trap: out like a light, then up at three.
    t1, b1 = 250, 480
    b = axis(t1, b1)
    pts = [(0.12, 0), (0.25, 1), (1.6, 1), (2.2, 0.55), (2.8, 0.7), (3.4, 0.35), (3.7, 0.5), (4, 0),
           (4.4, 0.4), (5.2, 0.3), (5.8, 0.45), (6.4, 0.2), (7, 0.35), (8, 0.05)]
    b += poly([(x(h), t1 + 20 + d * (b1 - t1 - 40)) for h, d in pts], R, BOLD, dash=True)
    b += dot(x(4), t1 + 20, 12, R)
    b += label(x(4), t1 - 12, "03:00", R)
    b += label(RT, t1 - 12, "nightcap", R, anchor="end")
    b += label(L - 20, t1 + 30, "awake", MUTE, anchor="end")
    b += label(L - 20, b1 - 6, "deep", MUTE, anchor="end")
    # What works: regular cycles to morning.
    t2, b2 = 560, 790
    b += axis(t2, b2)
    b += label(L - 20, t2 + 30, "awake", MUTE, anchor="end")
    b += label(RT, t2 + 10, "no drink", G, anchor="end")
    d = f"M{x(0)} {t2 + 20}"
    for i in range(5):
        h0 = i * 1.6
        depth = 1 - i * 0.14
        y = t2 + 20 + depth * (b2 - t2 - 40)
        d += f" C{x(h0 + 0.3)} {y} {x(h0 + 0.5)} {y} {x(h0 + 0.8)} {y} S{x(h0 + 1.4)} {t2 + 50} {x(h0 + 1.6)} {t2 + (70 if i == 4 else 50)}"
    b += path(d, G, BOLD)
    b += label(L, b2 + 50, "23:00", MUTE, anchor="start")
    b += label(RT, b2 + 50, "07:00", MUTE, anchor="end")
    return b
