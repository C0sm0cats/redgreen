"""Ideas arrive away from the desk and leave just as fast unless they are written down."""
import math

from redgreen.draw import *

TITLE = "Notebook in the pocket"
CAPTION = "The idea on the bus is gone by the second stop."
THEME = "creativity"
ALT = ("Two bus routes with stops. Top: an idea, drawn as a spark, shrinks along a dashed red line and is gone "
       "by stop two, marked with a cross. Bottom: the same spark drops into a solid green notebook at stop one.")

STOPS = (150, 480, 820)


def spark(x, y, r, color=W, w=MID):
    b = ""
    for k in range(8):
        a = math.radians(k * 45)
        inner = r * 0.35
        b += line(x + inner * math.cos(a), y + inner * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), color, w)
    return b


def route(y):
    b = line(110, y, 970, y, W, MID)
    return b + "".join(circle(x, y, 14, W, MID, fill=BG) for x in STOPS)


def draw():
    # the trap: keep it in your head
    top = 470
    b = route(top) + spark(STOPS[0], 330, 52)
    b += path(f"M{STOPS[0] + 60} 330 C400 330 600 360 {STOPS[2] - 40} 390", R, MID, dash=True)
    b += spark(400, 337, 30, R, 6) + spark(620, 362, 16, R, 5)
    b += cross(STOPS[2], 380, 52, R)
    b += label(STOPS[2], 280, "gone", R)
    b += label(STOPS[1], top + 60, "stop 1", MUTE) + label(STOPS[2], top + 60, "stop 2", MUTE)
    # what works: write it down at the first stop
    bot = 800
    b += route(bot) + spark(STOPS[0], 660, 52)
    b += arrow(STOPS[0] + 70, 660, STOPS[1] - 70, 690, G, BOLD, bend=-14)
    nx, ny = STOPS[1] - 45, 630
    b += rect(nx, ny, 90, 120, G, BOLD, fill=BG) + "".join(line(nx + 20, ny + 32 + k * 26, nx + 70, ny + 32 + k * 26, G, HAIR) for k in range(3))
    b += label(STOPS[1] + 80, 700, "written", G, anchor="start")
    return b
