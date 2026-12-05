"""What a thing costs is its price divided by the times you use it."""
from redgreen.draw import *

TITLE = "Price per use"
CAPTION = "Worn twice, the 30 shirt costs 15 a wear. The 120 one, 6."
THEME = "money"
ALT = ("Two shirts. The 30 shirt, outlined in dashed red, carries two dashed lines, one per wear: 15 per wear. "
       "The 120 shirt, outlined in solid green, carries twenty thin lines, one per wear: 6 per wear.")

Y0 = 320


def shirt(cx):
    y = Y0
    return [(cx - 50, y), (cx - 135, y + 18), (cx - 215, y + 110), (cx - 165, y + 160), (cx - 125, y + 125),
            (cx - 125, y + 430), (cx + 125, y + 430), (cx + 125, y + 125), (cx + 165, y + 160), (cx + 215, y + 110),
            (cx + 135, y + 18), (cx + 50, y), (cx, y + 45)]


def draw():
    # 30, worn twice.
    cx = 300
    b = poly(shirt(cx), R, BOLD, dash=True, close=True)
    for dx in (-40, 40):
        b += line(cx + dx, Y0 + 80, cx + dx, Y0 + 400, R, MID, dash=True)
    b += label(cx, Y0 - 50, "30 · 2 wears", MUTE)
    b += label(cx, Y0 + 500, "15 per wear", R)
    # 120, worn twenty times.
    cx = 760
    for i in range(1, 21):
        x = cx - 125 + i * 250 / 21
        b += line(x, Y0 + 80, x, Y0 + 410, G, HAIR)
    b += poly(shirt(cx), G, BOLD, close=True)
    b += label(cx, Y0 - 50, "120 · 20 wears", MUTE)
    b += label(cx, Y0 + 500, "6 per wear", G)
    return b
