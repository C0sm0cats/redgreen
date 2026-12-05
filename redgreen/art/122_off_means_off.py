"""A holiday with a daily inbox check is a remote week of work."""
from redgreen.draw import *

TITLE = "Off means off"
CAPTION = "Checking once a day turns the beach into an office."
THEME = "work"
ALT = ("Two holiday weeks of seven days each. In the top week every day holds a small sun above a red laptop. "
       "In the bottom week, outlined in green, every day holds only a large sun, with a tick at the end.")

CELL, LEFT, CH = 124, 86, 170


def laptop(x, y):
    """Open laptop centred on x, base at y."""
    return rect(x - 28, y - 42, 56, 36, R, MID) + line(x - 40, y, x + 40, y, R, MID)


def sun(x, y, r, ray, w):
    b = dot(x, y, r, W)
    for i in range(8):
        a = math.radians(i * 45)
        b += line(x + (r + 9) * math.cos(a), y + (r + 9) * math.sin(a),
                  x + (r + 9 + ray) * math.cos(a), y + (r + 9 + ray) * math.sin(a), W, w)
    return b


def draw():
    b = ""
    top = 220
    for i in range(7):
        x = LEFT + i * CELL
        b += rect(x, top, CELL, CH, W, MID)
        b += sun(x + CELL / 2, top + 50, 13, 8, HAIR)
        b += laptop(x + CELL / 2, top + 140)
    b += label(LEFT, top + CH + 56, "7 days · 7 log-ins", R, anchor="start")
    top = 540
    for i in range(7):
        x = LEFT + i * CELL
        b += rect(x, top, CELL, CH, G, MID)
        b += sun(x + CELL / 2, top + CH / 2, 24, 16, MID)
    b += label(LEFT, top + CH + 56, "7 days off", G, anchor="start")
    b += check(LEFT + 7 * CELL - 40, top + CH + 46, 60)
    return b
