"""Generalising from two examples draws a confident line through noise; the third case shows the real shape."""
from redgreen.draw import *

TITLE = "Three, then abstract"
CAPTION = "Two cases fit any rule you like. The third one picks."
THEME = "engineering"
ALT = ("Top: two white dots and a dashed red straight line drawn through them and far beyond, missing a grey hollow "
       "dot by a measured gap. Bottom: the same two dots plus a third, and a short solid green curve that all three sit on.")

A, B, C = (170, 0), (400, -80), (630, -10)  # three cases, relative to a row's baseline


def draw():
    top, low = 520, 800
    b = line(X0 + 10, 625, X1 - 10, 625, DIM, HAIR)
    # The trap: a rule drawn from two cases, aimed at a future it has not seen.
    (ax, ay), (bx, by) = A, B
    slope = (by - ay) / (bx - ax)
    b += line(ax - 50, top + ay - 50 * slope, 975, top + by + (975 - bx) * slope, R, BOLD, dash=True)
    b += circle(C[0], top + C[1], 17, MUTE, MID)
    miss = top + ay + (C[0] - ax) * slope
    b += dim(C[0], top + C[1] - 34, C[0], miss + 22)  # how far the rule misses it
    b += label(C[0] + 30, top + C[1] + 50, "case 3", MUTE, anchor="start")
    for x, y in (A, B):
        b += dot(x, top + y, 17, W)
    b += label(800, top - 160, "2 cases", R, anchor="start")
    # What works: wait for the third, then draw only what they show.
    ctrl = (2 * B[0] - (A[0] + C[0]) / 2, 2 * B[1] - (A[1] + C[1]) / 2)
    b += path(f"M{A[0]} {low + A[1]} Q{n(ctrl[0])} {n(low + ctrl[1])} {C[0]} {low + C[1]}", G, BOLD)
    for x, y in (A, B, C):
        b += dot(x, low + y, 17, W)
    b += label(C[0] + 50, low + C[1] + 11, "3 cases", G, anchor="start")
    return b
