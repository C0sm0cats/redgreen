"""Strength training is about staying above the line where daily life gets hard."""
from redgreen.draw import *

TITLE = "Train for eighty"
CAPTION = "The goal is carrying your own shopping at eighty."
THEME = "health"
ALT = ("A strength-over-age chart from 30 to 100 with a grey line marked independent and a guide at 80. A dashed red "
       "curve falls through the line at 70 and is crossed out at 80. A solid green curve starts higher and is still "
       "above the line at 80, marked with a dot.")

AX, BASE, AGE0, AGE1, RIGHT = 130, 770, 30, 100, 980
LINE_Y = 560


def ax(age):
    return AX + (age - AGE0) / (AGE1 - AGE0) * (RIGHT - AX)


def curve(p):
    """Two joined cubic Béziers through 7 control points, as SVG path data."""
    return "M{} {} C{} {} {} {} {} {} C{} {} {} {} {} {}".format(*(n(v) for pt in p for v in pt))


def y_at(p, x):
    """Height of the curve `p` at canvas x, by sampling both segments."""
    best = None
    for seg in (p[0:4], p[3:7]):
        for i in range(401):
            t = i / 400
            pt = [sum(c * ((1 - t) ** (3 - k)) * (t ** k) * (1, 3, 3, 1)[k] for k, c in enumerate(v)) for v in zip(*seg)]
            if best is None or abs(pt[0] - x) < abs(best[0] - x):
                best = pt
    return best[1]


def draw():
    b = poly([(AX, 230), (AX, BASE), (990, BASE)], MUTE, HAIR)
    b += label(AX + 20, 252, "strength", MUTE, anchor="start", bg=False)
    b += label(990, 818, "age", MUTE, anchor="end", bg=False)
    b += line(AX, LINE_Y, RIGHT, LINE_Y, MUTE, HAIR)
    b += label(RIGHT, LINE_Y + 46, "independent", MUTE, anchor="end")
    x70, x80 = ax(70), ax(80)
    red = ((AX, 390), (ax(50), 400), (ax(62), 470), (x70, LINE_Y),
           (2 * x70 - ax(62), 2 * LINE_Y - 470), (ax(85), 730), (ax(95), 745))
    green = ((AX, 290), (ax(55), 300), (ax(80), 380), (ax(90), 450),
             (ax(90) + 45, 480), (ax(97), 494), (RIGHT, 498))
    b += line(x80, 250, x80, BASE, MUTE, HAIR)
    b += line(x80, BASE - 12, x80, BASE + 12, MUTE, HAIR)
    b += label(x80, 818, "80", MUTE)
    b += path(curve(red), R, BOLD, dash=True)
    b += path(curve(green), G, BOLD)
    b += cross(x80, y_at(red, x80), 44, R, BOLD)
    b += dot(x80, y_at(green, x80), 18, G)
    b += label(ax(62), 262, "trained", G)
    b += label(ax(40), 500, "untrained", R)
    return b
