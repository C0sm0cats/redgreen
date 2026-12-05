"""A pre-mortem: pretend the project already failed and ask why."""
from redgreen.draw import *

TITLE = "Imagine it already failed"
CAPTION = "Ask why it failed, before it has."
THEME = "thinking"
ALT = ("A timeline from today to launch. A dashed red arrow arcs forward from today and ends in a red cross at "
       "launch. A solid green arrow arcs back from that cross to today, and three green flags stand on the timeline.")

L, RX, Y = 230, 850, 540


def draw():
    b = line(L, Y, RX, Y, W, MID)
    b += dot(L, Y, 16, W) + dot(RX, Y, 16, W)
    b += label(L - 34, Y + 11, "today", MUTE, anchor="end")
    b += label(RX + 34, Y + 11, "launch", MUTE, anchor="start")
    b += arrow(L + 20, Y - 40, RX - 46, Y - 84, R, BOLD, dash=True, bend=-140)
    b += cross(RX, Y - 80, 50, R, BOLD)
    b += label((L + RX) / 2, Y - 220, "plan: 0 risks listed", R)
    b += arrow(RX - 20, Y + 40, L + 20, Y + 40, G, BOLD, bend=-140)
    for x in (390, 540, 690):
        b += flag(x, Y - 4, 70, G)
    b += label((L + RX) / 2, Y + 240, "3 reasons found", G)
    return b
