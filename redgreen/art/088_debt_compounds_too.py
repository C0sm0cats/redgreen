"""Compound interest is symmetric: the same curve that grows savings grows debt."""
from redgreen.draw import *

TITLE = "Debt compounds too"
CAPTION = "Same sum, same years. The debt side runs faster."
THEME = "money"
ALT = ("A chart with a horizontal zero line. Above it, a solid green curve rises gently, labelled saved at 7%. "
       "Below it, a dashed red curve from the same start bends down much faster and leaves the bottom of the chart, "
       "labelled owed at 20%.")

X_START, X_END, Y_ZERO, Y_FLOOR = 170, 960, 420, 838
SCALE = 17.5   # px per unit of growth: the same sum on both sides


def curve(sign, k, steps=60):
    """Compound growth exp(k t) − 1 from the same start, cut where it would leave the stage."""
    pts = []
    for i in range(steps + 1):
        t = i / steps
        y = Y_ZERO - sign * SCALE * (math.exp(k * t) - 1)
        if y > Y_FLOOR:   # interpolate the exit point on the floor
            (px, py), x = pts[-1], X_START + t * (X_END - X_START)
            pts.append((px + (x - px) * (Y_FLOOR - py) / (y - py), Y_FLOOR))
            break
        pts.append((X_START + t * (X_END - X_START), y))
    return pts


def draw():
    b = line(132, 225, 132, 825, MUTE, HAIR)
    b += line(132, Y_ZERO, 990, Y_ZERO, MUTE, HAIR)
    b += label(112, Y_ZERO + 11, "0", MUTE, anchor="end")
    red, green = curve(-1, 4.0), curve(1, 2.2)
    b += poly(red, R, BOLD, dash=True)
    b += poly(green, G, BOLD)
    b += dot(X_START, Y_ZERO, 14, W)
    b += label(990, Y_ZERO + 52, "years", MUTE, anchor="end")
    gx, gy = green[-1]
    b += label(gx, gy - 40, "saved at 7%", G, anchor="end")
    rx, ry = red[-1]
    b += label(rx - 50, ry - 8, "owed at 20%", R, anchor="end")
    return b
