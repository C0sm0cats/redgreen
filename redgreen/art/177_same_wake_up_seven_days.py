"""A weekend lie-in shifts the body clock as if you had flown east."""
from redgreen.draw import *

TITLE = "Same wake-up, seven days"
CAPTION = "Up at 11:00 on Sunday, wide awake at 1:00 on Monday."
THEME = "health"
ALT = ("Two week charts of wake-up times. Top: white dots at 7:00 from Monday to Friday, then a dashed red "
       "jump to 11:00 on Saturday and Sunday. Bottom: seven green dots on a flat solid green line at 7:00.")

LEFT, STEP = 230, 120


def x(d):
    return LEFT + d * STEP


def draw():
    # the trap: weekend lie-in
    seven, eleven = 470, 270
    b = line(x(0), eleven, x(6), eleven, DIM, HAIR) + line(x(0), seven, x(6), seven, DIM, HAIR)
    b += label(x(0) - 50, seven + 11, "7:00", MUTE, anchor="end")
    b += label(x(0) - 50, eleven + 11, "11:00", MUTE, anchor="end")
    b += line(x(0), seven, x(4), seven, W, MID)
    b += poly([(x(4), seven), (x(5), eleven), (x(6), eleven)], R, BOLD, dash=True)
    b += "".join(dot(x(d), seven, 15, W) for d in range(5)) + dot(x(5), eleven, 15, R) + dot(x(6), eleven, 15, R)
    b += label(x(5) - 40, seven - 70, "+4 h at weekends", R, anchor="end")
    # what works: one time, every day
    flat = 690
    b += line(x(0), flat, x(6), flat, G, BOLD)
    b += "".join(dot(x(d), flat, 17, G) for d in range(7))
    b += label(x(0) - 50, flat + 11, "7:00", MUTE, anchor="end")
    b += label(x(3), flat - 50, "7:00 every day", G)
    b += label(x(0), 800, "mon", MUTE, bg=False) + label(x(6), 800, "sun", MUTE, bg=False)
    return b
