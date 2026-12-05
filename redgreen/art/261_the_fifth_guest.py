"""A phone on the table, even face down, takes a seat in the conversation."""
import math

from redgreen.draw import *

TITLE = "The fifth guest"
CAPTION = "Face down, the phone still joins the conversation."
THEME = "life"
ALT = ("Two round tables seen from above, four people at each. Left: a face-down phone in dashed red sits at the "
       "fifth place and every person's dashed red line runs to it. Right: solid green lines join the four people; "
       "the fifth place is empty.")


def seat(cx, cy, a, r=180):
    return cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a))


def person(cx, cy, a):
    """A person seen from above: shoulders as a thick bar, head on top, facing the table centre."""
    hx, hy = seat(cx, cy, a)
    ox, oy = math.sin(math.radians(a)), -math.cos(math.radians(a))
    sx, sy = hx + ox * 14, hy + oy * 14
    px, py = -oy * 60, ox * 60
    return line(sx - px, sy - py, sx + px, sy + py, W, 34) + circle(hx, hy, 30, BG, 8, fill=W)


def table(cx, cy):
    return circle(cx, cy, 105, W, MID)


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    people = (72, 144, 216, 288)
    # The trap: everyone's attention leaks to the phone at the fifth place.
    lx, ly = 300, 490
    b += table(lx, ly)
    px, py = seat(lx, ly, 0, 175)
    for a in people:
        hx, hy = seat(lx, ly, a, 150)
        b += line(hx, hy, px, py + 52, R, MID, dash=True)
    b += rect(px - 32, py - 52, 64, 104, R, MID, dash=True, r=10)
    for a in people:
        b += person(lx, ly, a)
    b += label(lx, 770, "phone at the table", R)
    # What works: the four talk to each other; the phone is in a drawer.
    rx, ry = 780, 490
    b += table(rx, ry)
    pts = [seat(rx, ry, a, 150) for a in people]
    for i in range(4):
        for j in range(i + 1, 4):
            b += line(*pts[i], *pts[j], G, MID)
    for a in people:
        b += person(rx, ry, a)
    b += label(rx, 770, "phone in a drawer", G)
    return b
