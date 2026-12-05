"""Praise from people who love you is kind but carries no information about the work."""
import math

from redgreen.draw import *

TITLE = "Friends say it is lovely"
CAPTION = "Six friends who love you are one opinion, six times."
THEME = "creativity"
ALT = ("Left: six identical dashed red speech bubbles, each holding the same small red heart. Centre: a framed picture. "
       "Right: one stranger points; a single solid green line from them circles one exact spot on the picture.")


def bubble(x, y, w, h, color, dash=False, left_tail=False):
    tx = x + w * 0.25 if not left_tail else x + w * 0.75
    d = (f"M{n(x)} {n(y)} H{n(x + w)} V{n(y + h)} H{n(tx + 14)} L{n(tx)} {n(y + h + 22)} L{n(tx - 2)} {n(y + h)} "
         f"H{n(x)} Z")
    return path(d, color, MID, dash)


def heart(x, y, s=22, color=R):
    """A small solid heart centred near (x, y), 2 s wide."""
    return (dot(x - s / 2, y - s * 0.2, s / 2, color) + dot(x + s / 2, y - s * 0.2, s / 2, color)
            + poly([(x - s * 0.95, y), (x + s * 0.95, y), (x, y + s * 0.85)], color, HAIR, close=True, fill=color))


def draw():
    b = ""
    # Six friends, one opinion.
    for i in range(6):
        col, row = i % 2, i // 2
        x, y = 90 + col * 170, 330 + row * 150
        b += bubble(x, y, 150, 90, R, True)
        b += heart(x + 75, y + 42)
    b += label(250, 838, "6 friends", R)
    # The work.
    wx, wy, ww, wh = 450, 330, 320, 400
    b += rect(wx, wy, ww, wh, W, MID)
    b += poly([(wx + 30, wy + 330), (wx + 130, wy + 200), (wx + 190, wy + 270), (wx + 240, wy + 220),
               (wx + 290, wy + 330)], W, MID)
    b += circle(wx + 230, wy + 100, 34, W, MID)
    # One stranger, one exact spot.
    spot = (wx + 190, wy + 270)
    b += circle(*spot, 38, G, BOLD)
    b += fig(920, 760, "point", 220, W, flip=True)
    hx, hy = joints(920, 760, "point", 220, flip=True)["hand_front"]
    hx -= 20
    d = math.hypot(spot[0] - hx, spot[1] - hy)
    k = 1 - (38 + BOLD / 2 + 10) / d
    b += line(hx, hy, hx + (spot[0] - hx) * k, hy + (spot[1] - hy) * k, G, MID)
    b += label(880, 838, "1 stranger", G)
    return b
