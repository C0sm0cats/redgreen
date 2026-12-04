"""Advice is a record of someone else's terrain; the same moves from a different start can hit a wall."""
from redgreen.draw import *

TITLE = "Advice is a map of them"
CAPTION = "It shows where they walked, not where you stand."
THEME = "life"
ALT = ("Two figures at different start points. From the upper one, a solid green route turns twice and reaches "
       "a flag. From the lower one, the same route shape in dashed red runs into a brick wall and stops at a cross.")

ROUTE = [(0, 0), (250, 0), (250, -170), (560, -170)]


def route(x, y, upto=None):
    pts = [(x + dx, y + dy) for dx, dy in ROUTE]
    if upto is not None:
        pts[-1] = (upto, pts[-1][1])
    return pts


def wall(x, top, bottom, width=56, row=32):
    b = ""
    for i, y in enumerate(range(top, bottom, row)):
        y2 = min(y + row, bottom)
        if y > top:
            b += line(x, y, x + width, y, W, HAIR)
        if i % 2 == 0:
            b += line(x + width / 2, y, x + width / 2, y2, W, HAIR)
    return b + rect(x, top, width, bottom - top, W, MID)


def draw():
    b = ""
    # Them: the route works on their ground.
    tx, ty = 200, 500
    b += poly(route(tx, ty), G, BOLD)
    b += flag(tx + 560, ty - 170, 120, G)
    b += fig(tx - 50, ty, "stand", 150, W)
    b += label(tx - 50, ty + 52, "them", MUTE)
    # You: the same moves from a different start.
    yx, yy = 330, 800
    wx = 830
    b += wall(wx, yy - 296, yy - 40)
    b += poly(route(yx, yy, upto=wx - 64), R, BOLD, dash=True)
    b += cross(wx - 34, yy - 170, 40, R, BOLD)
    b += fig(yx - 50, yy, "stand", 150, W)
    b += label(yx - 50, yy + 46, "you", MUTE)
    b += label(tx + 250 + 26, ty - 100, "their route", G, anchor="start")
    b += label(yx + 250 + 26, yy - 100, "same route", R, anchor="start")
    return b
