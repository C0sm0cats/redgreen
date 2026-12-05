"""A reply-all costs one click to send and one interruption per recipient."""
from redgreen.draw import *

TITLE = "Reply to one"
CAPTION = "One reply-all to forty people is forty interruptions."
THEME = "work"
ALT = ("Two grids of forty small heads. Left, reply all: a red bell rings above every head. "
       "Right, reply: one head has a green bell, the other thirty-nine are quiet.")


def person(x, y):
    return dot(x, y, 11, W) + path(f"M{x - 17} {y + 34} C{x - 17} {y + 14} {x + 17} {y + 14} {x + 17} {y + 34}", W, HAIR)


def bell(x, y, color):
    s = 12
    return (path(f"M{x - s} {y} C{x - s * 0.6} {y - s * 0.3} {x - s * 0.8} {y - s * 1.5} {x} {y - s * 1.5} "
                 f"C{x + s * 0.8} {y - s * 1.5} {x + s * 0.6} {y - s * 0.3} {x + s} {y}Z", color, HAIR, fill=color)
            + dot(x, y + 5, 4, color))


def crowd(x0, ring):
    b = ""
    for i in range(40):
        x, y = x0 + (i % 8) * 50, 340 + (i // 8) * 88
        b += person(x, y)
        if ring(i):
            b += bell(x, y - 24, ring(i))
    return b


def draw():
    b = label(285, 250, "reply all", MUTE)
    b += crowd(110, lambda i: R)
    b += label(285, 790, "40 interrupted", R)
    b += line(CX, 230, CX, 820, DIM, HAIR)
    b += label(795, 250, "reply", MUTE)
    b += crowd(620, lambda i: G if i == 10 else None)
    b += label(795, 790, "1 interrupted", G)
    return b
