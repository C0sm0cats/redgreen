"""Training breaks you down; the gain only arrives during the recovery that follows."""
import math

from redgreen.draw import *

TITLE = "Rest is where it grows"
CAPTION = "Training is the request. Recovery is the delivery."
THEME = "health"
ALT = ("A fitness-over-time chart. A solid green line dips at each of four sessions, then recovers above where it "
       "started, climbing. A dashed red line, training twice as often with no rest, steps down eight times.")

LEFT, RIGHT, START = 150, 970, 490
STEP = (RIGHT - LEFT) / 4          # one green session every STEP px; red trains twice as often
DIP, GAIN, DROP = 45, 50, 28       # green dips then recovers higher; red only drops


def cycles():
    """A dip at each session, then an eased recovery to GAIN above the previous level."""
    pts, level, x0 = [(LEFT, START)], START, LEFT
    for _ in range(4):
        fall = STEP * 0.14
        low = level + DIP
        pts.append((x0 + fall, low))
        top = level - GAIN
        for i in range(1, 13):
            t = i / 12
            pts.append((x0 + fall + (STEP - fall) * t, low + (top - low) * (0.5 - 0.5 * math.cos(math.pi * t))))
        level, x0 = top, x0 + STEP
    return pts


def draw():
    b = poly([(130, 240), (130, 790), (990, 790)], MUTE, HAIR)
    b += label(150, 262, "fitness", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    # No rest: twice the sessions, each takes its toll and nothing gives it back.
    stairs = []
    for k in range(8):
        x = LEFT + k * STEP / 2
        stairs += [(x, START + k * DROP), (x, START + (k + 1) * DROP)]
    stairs.append((RIGHT, START + 8 * DROP))
    b += poly(stairs, R, BOLD, dash=True)
    b += poly(cycles(), G, BOLD)
    b += dot(LEFT, START, 14, W)
    b += label(RIGHT, 770, "8 sessions · no rest", R, anchor="end")
    b += label(170, 330, "4 sessions · rest", G, anchor="start")
    return b
