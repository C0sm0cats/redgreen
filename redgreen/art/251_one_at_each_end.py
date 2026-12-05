"""A duplicate of a cheap item you carry daily costs less than the day you forget it."""
from redgreen.draw import *

TITLE = "One at each end"
CAPTION = "The second charger is cheaper than the forgotten one."
THEME = "life"
ALT = ("Two rows, each a white house on the left and a white office block on the right. Top: one red charger rides a "
       "dashed red loop between them, crossed out on the way back. Bottom: a solid green charger sits in each "
       "building and a figure walks between them.")

HX, WX = 200, 880


def house(cx, base, color=W):
    return poly([(cx - 75, base), (cx - 75, base - 85), (cx, base - 150), (cx + 75, base - 85), (cx + 75, base)],
                color, MID, close=True)


def office(cx, base):
    b = rect(cx - 65, base - 150, 130, 150, W, MID)
    return b


def charger(cx, cy, color):
    b = line(cx - 10, cy - 18, cx - 10, cy - 34, color, MID) + line(cx + 10, cy - 18, cx + 10, cy - 34, color, MID)
    return b + rect(cx - 24, cy - 18, 48, 38, color, MID, fill=color, r=6)


def draw():
    # Top: one charger carried both ways.
    top = 460
    b = house(HX, top) + office(WX, top)
    b += path(f"M290 {top - 110} Q540 {top - 260} 790 {top - 110}", R, MID, dash=True)
    b += path(f"M790 {top - 20} Q540 {top + 110} 290 {top - 20}", R, MID, dash=True)
    b += charger(540, top - 180, R)
    b += cross(540, top + 45, 48, R, BOLD)
    b += label(540, top - 50, "1 charger, carried", R)
    # Bottom: one charger at each end.
    low = 780
    b += house(HX, low) + office(WX, low)
    b += charger(HX, low - 40, G) + charger(WX, low - 40, G)
    b += line(290, low, 790, low, W, MID)
    b += fig(540, low, "walk", 140)
    b += label(540, low + 50, "2 chargers, stay put", G)
    b += label(HX, low + 50, "home", MUTE)
    b += label(WX, low + 50, "work", MUTE)
    return b
