"""Holding every option open keeps you in the corridor; living happens behind one shut door."""
from redgreen.draw import *

TITLE = "Shut one door"
CAPTION = "Keeping every door open means living in the corridor."
THEME = "life"
ALT = ("A floor plan. A long corridor with six doors swung open in dashed red, a white figure standing in the middle "
       "of it. At its end, one solid green door is shut on a room where a green figure sits working at a desk.")

TOP, BOT = 430, 620   # corridor walls
END = 650             # corridor meets the room
GAP = 92              # door width
H = 160


def wall(xs, y):
    """A wall along y from the corridor's closed end to END, with a door gap starting at each x in xs."""
    out, x = "", 100
    for gx in xs:
        out += line(x, y, gx, y, W, MID)
        x = gx + GAP
    return out + line(x, y, END, y, W, MID)


def open_door(gx, y, up):
    """Door hinged at gx, swung open 90 degrees away from the corridor."""
    s = -1 if up else 1
    leaf = line(gx, y, gx, y + s * GAP, R, MID, dash=True)
    a0, a1 = (0, 90) if up else (180, 90)
    return leaf + arc(gx, y, GAP, a0, a1, R, HAIR, dash=True)


def draw():
    tops, bots = (130, 300, 470), (215, 385, 545)
    b = wall(tops, TOP) + wall(bots, BOT) + line(100, TOP, 100, BOT, W, MID)
    for gx in tops:
        b += open_door(gx, TOP, True)
    for gx in bots:
        b += open_door(gx, BOT, False)
    # The trap: every door open, so the corridor is where you stay.
    b += fig(346, BOT - 10, "stand", H, W)
    # What works: one door shut, and a life behind it.
    y0, x1, y1 = 300, 990, 760
    b += poly([(END, TOP), (END, y0), (x1, y0), (x1, y1), (END, y1), (END, BOT)], W, MID)
    b += line(END, TOP, END, BOT, G, BOLD)
    fx, floor = 770, y1 - 10
    seat = floor - 0.29 * H + 7
    b += poly([(fx - 30, seat - 92), (fx - 30, floor)], W, MID) + poly([(fx - 30, seat), (fx + 26, seat), (fx + 26, floor)], W, MID)
    b += fig(fx, floor, "sit", H, G)
    desk = floor - 0.33 * H + 6
    b += poly([(fx + 50, desk), (x1 - 40, desk)], W, MID) + line(x1 - 62, desk, x1 - 62, floor, W, MID)
    b += rect(fx + 92, desk - 78, 74, 54, W, MID, r=4) + line(fx + 129, desk - 24, fx + 129, desk, W, MID)   # a screen
    b += label(100, 826, "6 doors open", R, anchor="start")
    b += label(990, 826, "1 door shut", G, anchor="end")
    return b
