"""Inverting the problem unsticks it: ways to ruin a thing are easy to list, and each one flips into a fix."""
from redgreen.draw import *

TITLE = "Make it worse on purpose"
CAPTION = "Ten ways to ruin it, reversed, are ten fixes."
THEME = "creativity"
ALT = ("Left: a blank page with a big dashed red question mark, labelled make it better. Middle: a page of ten "
       "written lines; an arrow leads to a page of the same ten lines each with a solid green tick.")

PW, PH, TOP = 230, 470, 280


def page(x):
    return rect(x, TOP, PW, PH, W, MID)


def lines(x, ticks=False):
    b = ""
    for i in range(10):
        y = TOP + 42 + i * 42
        w = (150, 120, 170, 135, 160, 110, 165, 140, 125, 155)[i]
        if ticks:
            b += check(x + 34, y, 26, G, MID)
            b += line(x + 64, y, x + 64 + w * 0.85, y, W, MID)
        else:
            b += cross(x + 34, y, 18, MUTE, HAIR)
            b += line(x + 64, y, x + 64 + w * 0.85, y, W, MID)
    return b


def draw():
    # Left: asked to improve it, nothing comes.
    b = rect(125, TOP, 220, PH, W, MID)
    b += path("M185 420 C185 360 285 360 285 420 C285 470 235 470 235 530 L235 560", R, BOLD, dash=True)
    b += dot(235, 620, 10, R)
    b += label(235, 800, "make it", R)
    b += label(235, 842, "better?", R)
    # Right: list how to ruin it, then flip every line.
    b += line(372, 250, 372, 820, DIM, HAIR)
    b += page(425)
    b += lines(425)
    b += label(540, 810, "ways to ruin it", MUTE)
    b += arrow(670, 515, 712, 515, W, MID)
    b += page(725)
    b += lines(725, ticks=True)
    b += label(840, 810, "10 fixes", G)
    return b
