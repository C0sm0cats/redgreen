"""Muscles tear when asked for full effort cold; a short ramp costs almost nothing."""
from redgreen.draw import *

TITLE = "Five minutes of warm-up"
CAPTION = "The pulled muscle comes at minute two, cold."
THEME = "health"
ALT = ("A pace-over-time chart of the first twelve minutes of a run. A dashed red line jumps straight to full "
       "pace and stops at a red cross at minute two. A solid green line ramps up for five minutes, then holds.")

LEFT, BASE, FULL, MIN = 170, 770, 380, 65


def x(m):
    return LEFT + m * MIN


def draw():
    b = poly([(LEFT - 40, 250), (LEFT - 40, BASE + 20), (x(12.4), BASE + 20)], MUTE, HAIR)
    b += label(LEFT - 20, 272, "pace", MUTE, anchor="start", bg=False)
    b += label(x(12.4), BASE + 70, "minutes", MUTE, anchor="end", bg=False)
    for m in (0, 5):
        b += label(x(m), BASE + 70, str(m), MUTE, bg=False)
    # the trap: full speed from a cold start
    b += poly([(LEFT, BASE), (LEFT, FULL), (x(2), FULL)], R, BOLD, dash=True)
    b += cross(x(2) + 6, FULL, 56, R)
    b += label(195, 450, "cold start", R, anchor="start")
    b += label(x(2), BASE + 70, "2", R, bg=False)
    # what works: a ramp, then the run
    b += poly([(LEFT, BASE), (x(5), FULL), (x(12), FULL)], G, BOLD)
    b += label(x(3.4) + 30, 600, "5 min ramp", G, anchor="start")
    return b
