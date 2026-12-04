"""Strength training is about staying above the line where daily life gets hard."""
from redgreen.draw import *

TITLE = "Train for eighty"
CAPTION = "The goal is carrying your own shopping at eighty."
THEME = "health"
ALT = ("A strength-over-age chart from 30 to 100 with a grey line marked independent. A dashed red curve falls "
       "through it at 70. A solid green curve starts higher, declines slowly and is still above the line past 90.")

AX, BASE, AGE0, AGE1, RIGHT = 130, 770, 30, 100, 980
LINE_Y = 560


def ax(age):
    return AX + (age - AGE0) / (AGE1 - AGE0) * (RIGHT - AX)


def draw():
    b = poly([(AX, 230), (AX, BASE), (990, BASE)], MUTE, HAIR)
    b += label(AX + 20, 252, "strength", MUTE, anchor="start", bg=False)
    b += label(990, 818, "age", MUTE, anchor="end", bg=False)
    b += line(AX, LINE_Y, RIGHT, LINE_Y, MUTE, HAIR)
    b += label(AX + 20, LINE_Y + 44, "independent", MUTE, anchor="start")
    x70, x90 = ax(70), ax(90)
    b += path(f"M{AX} 390 C{ax(50)} 400 {ax(62)} 470 {x70} {LINE_Y} S{ax(85)} 730 {ax(95)} 745", R, BOLD, dash=True)
    b += path(f"M{AX} 290 C{ax(55)} 300 {ax(80)} 380 {x90} 450 C{x90 + 45} 480 {ax(97)} 494 {RIGHT} 498", G, BOLD)
    b += cross(x70, LINE_Y, 40, R, BOLD)
    b += label(x70, 818, "70", MUTE)
    b += line(x70, BASE - 12, x70, BASE + 12, MUTE, HAIR)
    b += label(x90, 818, "90", MUTE)
    b += line(x90, BASE - 12, x90, BASE + 12, MUTE, HAIR)
    b += dot(x90, 450, 16, G)
    b += label(ax(78), 330, "trained", G)
    b += label(ax(46), 515, "untrained", R)
    return b
