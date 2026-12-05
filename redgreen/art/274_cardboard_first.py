"""A crude full-size mock-up finds the problems a careful drawing hides."""
from redgreen.draw import *

TITLE = "Cardboard first"
CAPTION = "A cardboard chair finds in ten minutes what plans miss."
THEME = "craft"
ALT = ("Left: a plan sheet, an arrow down to the chair built from it in dashed red, so tall that the sitter's "
       "feet hang off the floor. Right: a crude cardboard chair in solid green, the sitter's feet flat on the "
       "floor, and a tick.")


def chair(x, seat, floor, color, dash):
    b = line(x - 66, seat, x + 56, seat, color, BOLD, dash)
    b += line(x - 66, seat, x - 66, floor, color, MID, dash) + line(x + 50, seat, x + 50, floor, color, MID, dash)
    return b + line(x - 66, seat, x - 72, seat - 0.6 * 250, color, MID, dash)


def draw():
    floor, h = 790, 250
    b = line(90, floor, 990, floor, W, MID)
    # The trap: built straight from the plan, measured by sitting only at the end.
    x1, lift = 290, 80
    seat1 = floor - lift - 0.29 * h + 20
    b += chair(x1, seat1, floor, R, True)
    b += fig(x1, floor - lift, "sit", h)
    foot = joints(x1, floor - lift, "sit", h)["foot_front"]
    b += dim(foot[0] + 40, foot[1], foot[0] + 40, floor - 8)
    b += label(foot[0] + 62, floor - lift / 2 + 11, "8 cm too high", MUTE, anchor="start")
    b += cross(430, 500, 60)
    # The plan it came from: a sheet with a neat little drawing.
    b += rect(130, 240, 200, 160, MUTE, MID)
    b += poly([(190, 270), (190, 370)], MUTE, MID) + poly([(190, 320), (270, 320), (270, 370)], MUTE, MID)
    b += arrow(230, 420, 230, 480, MUTE, HAIR)
    b += label(x1, floor + 52, "plan, 3 weeks", R)
    # What works: a box, a seat, ten minutes.
    x2 = 800
    seat2 = floor - 0.29 * h + 8
    b += poly([(x2 - 70, seat2 - 4), (x2 + 30, seat2 + 2), (x2 + 26, floor), (x2 - 64, floor)], G, BOLD, close=True)
    b += poly([(x2 - 70, seat2 - 4), (x2 - 82, seat2 - 150), (x2 - 64, seat2 - 156)], G, BOLD)
    b += fig(x2, floor, "sit", h)
    b += check(x2 + 130, seat2 - 170, 70, G)
    b += label(x2, floor + 52, "cardboard, 10 min", G)
    return b
