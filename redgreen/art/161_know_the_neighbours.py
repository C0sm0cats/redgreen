"""Neighbours are a safety net you have to tie before you fall."""
from redgreen.draw import *

TITLE = "Know the neighbours"
CAPTION = "Neighbours are cheapest met before the pipe bursts."
THEME = "life"
ALT = ("Two streets of four houses. Top: a wide dashed red puddle at one door and a slumped figure standing in it. "
       "Bottom: a green tick above every roof and a neighbour carrying a bucket to the same "
       "door, a faint puddle behind.")

XS = (150, 383, 617, 850)
HW = 104  # house width


def house(cx, ground):
    left = cx - HW / 2
    b = rect(left, ground - 100, HW, 100, W, MID)
    b += poly([(left - 12, ground - 100), (cx, ground - 158), (left + HW + 12, ground - 100)], W, MID)
    b += rect(cx - 17, ground - 56, 34, 56, W, MID)
    return b


def draw():
    top, bot = 390, 750
    b = line(X0 + 10, top, X1 - 10, top, MUTE, HAIR) + line(X0 + 10, bot, X1 - 10, bot, MUTE, HAIR)
    b += "".join(house(x, top) + house(x, bot) for x in XS)
    # the trap: a burst pipe on a street where nobody knows anybody
    px = XS[1] + 75
    b += path(f"M{px - 140} {top + 20} C{px - 140} {top + 44} {px + 140} {top + 44} {px + 140} {top + 20} "
              f"C{px + 140} {top - 4} {px - 140} {top - 4} {px - 140} {top + 20}", R, MID, dash=True)
    b += fig(px + 28, top, "slump", 130)
    b += label(XS[3] + HW / 2 + 12, top + 100, "burst pipe · 0 known", R, anchor="end")
    # what works: every door already known, help on the way
    for x in XS:
        b += check(x, bot - 196, 46)
    b += path(f"M{px - 140} {bot + 20} C{px - 140} {bot + 44} {px + 140} {bot + 44} {px + 140} {bot + 20} "
              f"C{px + 140} {bot - 4} {px - 140} {bot - 4} {px - 140} {bot + 20}", DIM, HAIR)
    fx = XS[1] + 118
    j = joints(fx, bot, "carry", 130, flip=True)
    hx, hy = j["hand_front"]
    b += fig(fx, bot, "carry", 130, flip=True)
    b += poly([(hx - 20, hy), (hx - 16, hy + 32), (hx + 16, hy + 32), (hx + 20, hy)], W, MID, close=True)
    b += label(XS[3] + HW / 2 + 12, bot + 72, "4 doors known", G, anchor="end")
    return b
