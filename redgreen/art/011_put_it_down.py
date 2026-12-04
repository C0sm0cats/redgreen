"""A small weight becomes heavy through the time it is held, not through what it weighs."""
import math

from redgreen.draw import *

TITLE = "Put it down"
CAPTION = "The grudge is light. You have just held it for years."
THEME = "life"
ALT = ("Top: three red figures hold the same small white box at arm's length, on day 1, in year 3 and in year 12; "
       "each one is bent lower than the last. Bottom: the box sits on the ground and a green figure walks away from it.")

H = 220
BOX = 52


def box(x, y):
    """The weight: a small box, (x, y) the middle of its top edge."""
    return rect(x - BOX / 2, y, BOX, BOX, W, MID, fill=W)


def holder(x, y, lean, droop):
    """A red figure with feet on (x, y), bent `lean` degrees forward, its straight arm `droop` degrees below level,
    and the box hanging from its hand."""
    w, s, c = H / 20, math.sin(math.radians(lean)), math.cos(math.radians(lean))
    at = lambda k: (x - 0.16 * H * s + k * H * s, y - 0.40 * H - k * H * c)   # a point k up the spine
    hip, shoulder, neck, head = at(0), at(0.315), at(0.35), at(0.485)
    a = math.radians(droop)
    hand = (shoulder[0] + 0.31 * H * math.cos(a), shoulder[1] + 0.31 * H * math.sin(a))
    b = poly([hip, neck], R, w) + poly([shoulder, hand], R, w)
    for k in (-1, 1):
        b += poly([hip, (x + k * 0.04 * H, y - 0.20 * H), (x + k * 0.08 * H, y)], R, w)
    b += dot(*head, 0.105 * H, R)
    return b + line(hand[0], hand[1], hand[0], hand[1] + 16, W, MID) + box(hand[0], hand[1] + 16)


def draw():
    top, bottom = 478, 796
    # The trap: the same kilo, held longer and longer.
    b = line(X0 + 3, top, X1 - 3, top, MUTE, HAIR)
    for x, lean, droop, when in ((170, 0, 0, "day 1"), (480, 15, 32, "year 3"), (790, 36, 70, "year 12")):
        b += holder(x, top, lean, droop)
        b += label(x - 40, top + 48, when, R, anchor="start")
    b += label(292, top - 96, "1 kg", MUTE, anchor="start")
    # What works: the same box on the ground, the figure already gone.
    b += line(X0 + 3, bottom, X1 - 3, bottom, MUTE, HAIR)
    b += box(240, bottom - BOX - 6)
    b += arrow(330, bottom - 70, 700, bottom - 70, G, BOLD)
    b += fig(830, bottom, "walk", H, G)
    b += label(130, bottom + 48, "put down", G, anchor="start")
    return b
