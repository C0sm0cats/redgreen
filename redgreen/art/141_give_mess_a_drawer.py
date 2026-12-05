"""Clutter is not a character flaw; it is stuff with nowhere to go."""
from redgreen.draw import *

TITLE = "Give mess a drawer"
CAPTION = "A house stays tidy when the clutter has an address."
THEME = "life"
ALT = ("Two room plans seen from above, each with a counter, a table, a sofa and a door. Left: twelve small "
       "red items scattered over every surface. Right: every surface clear, a tick on the table, one solid green drawer by the door.")

W_, H_ = 400, 470
TOP = 240
# Item positions relative to the room's top-left corner: counter, table, sofa, floor.
ITEMS = [(65, 50), (190, 50), (315, 50),
         (100, 205), (165, 245), (325, 200), (325, 280), (245, 215),
         (50, 345), (140, 420), (235, 350), (60, 440)]


def room(ox):
    b = ""
    # Walls with a door gap on the bottom wall, right side.
    b += poly([(ox + 300, TOP + H_), (ox, TOP + H_), (ox, TOP), (ox + W_, TOP), (ox + W_, TOP + H_),
               (ox + 385, TOP + H_)], W, MID)
    b += line(ox + 300, TOP + H_, ox + 300, TOP + H_ - 85, W, HAIR)  # open door leaf
    b += arc(ox + 300, TOP + H_, 85, 0, 90, MUTE, HAIR)
    # Furniture.
    b += rect(ox + 20, TOP + 20, W_ - 40, 60, MUTE, HAIR)          # counter
    b += rect(ox + 55, TOP + 165, 150, 110, MUTE, HAIR)            # table
    b += rect(ox + 275, TOP + 150, 100, 175, MUTE, HAIR, r=14)     # sofa
    return b


def item(x, y, i, color):
    if i % 2:
        return circle(x, y, 18, color, MID)
    return rect(x - 22, y - 15, 44, 30, color, MID, r=4)


def draw():
    lx, rx = 95, 585
    b = room(lx) + room(rx)
    for i, (x, y) in enumerate(ITEMS):
        b += item(lx + x, TOP + y, i, R)
    # The answer: one drawer by the door, everything in it, every surface clear.
    b += rect(rx + 160, TOP + H_ - 110, 120, 90, G, MID, fill=G, r=6)
    b += line(rx + 195, TOP + H_ - 88, rx + 245, TOP + H_ - 88, BG, MID)
    b += check(rx + 130, TOP + 220, 60)
    b += label(lx + W_ / 2, 790, "12 things, no home", R)
    b += label(rx + W_ / 2, 790, "1 drawer by the door", G)
    return b
