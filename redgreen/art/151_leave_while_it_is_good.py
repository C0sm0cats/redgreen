"""Memory keeps the ending; leaving at the peak keeps the peak."""
from redgreen.draw import *

TITLE = "Leave while it is good"
CAPTION = "The last hour of the evening is the one you remember."
THEME = "life"
ALT = ("A fun-over-time chart for an evening, from 19:00. A white curve climbs to a peak at 23:00, where a green "
       "figure walks off with a tick. A dashed red tail sags on to 02:00 and ends in a red cross.")

OX, OY, RIGHT = 130, 740, 960
HOUR = (RIGHT - OX) / 7


def x_at(h):
    return OX + h * HOUR


def draw():
    b = poly([(OX, 250), (OX, OY), (RIGHT + 10, OY)], MUTE, HAIR)
    b += label(OX + 20, 272, "fun", MUTE, anchor="start", bg=False)
    b += label(OX, OY + 50, "19:00", MUTE, anchor="start")
    px, py = x_at(4), 430
    # The evening so far.
    b += path(f"M{OX} 690 C{OX + 140} 690 {px - 200} {py} {px} {py}", W, BOLD)
    # The trap: staying on.
    ex, ey = x_at(7) - 20, 660
    b += path(f"M{px} {py} C{px + 120} {py} {ex - 180} {ey} {ex} {ey}", R, BOLD, True)
    b += cross(ex, ey - 62, 52)
    b += label(ex, OY + 50, "02:00", R)
    # What works: go at the top.
    b += line(px, py + 30, px, OY, G, HAIR)
    b += fig(px + 8, py - 12, "walk", 170, G)
    b += check(px - 80, py - 110, 56)
    b += label(px, OY + 50, "23:00", G)
    return b
