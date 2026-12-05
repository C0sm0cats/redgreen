"""Composition problems are cheapest to solve small, before any detail goes in."""
from redgreen.draw import *

TITLE = "Thumbnails first"
CAPTION = "Composition is decided at the size of a stamp."
THEME = "creativity"
ALT = ("Left: one large dashed red canvas with a white circle and triangle crammed into its top-left corner and grey "
       "detail lines, labelled 1 big start. Right: six small frames, each placing the circle and triangle differently; "
       "one is outlined in green with a tick.")

FW, FH, FG = 110, 140, 30
LAYOUTS = (((0.3, 0.3), (0.65, 0.72)), ((0.72, 0.26), (0.32, 0.7)), ((0.5, 0.45), (0.5, 0.8)),
           ((0.26, 0.76), (0.7, 0.36)), ((0.68, 0.28), (0.34, 0.72)), ((0.76, 0.78), (0.3, 0.32)))


def subject(cx, cy, tx, ty, s):
    b = dot(cx, cy, 13 * s, W)
    return b + poly([(tx - 20 * s, ty + 16 * s), (tx + 20 * s, ty + 16 * s), (tx, ty - 18 * s)], W, HAIR,
                    close=True, fill=W)


def draw():
    b = line(CX, 250, CX, 800, DIM, HAIR)
    # Red: one big canvas, started straight away.
    b += rect(110, 270, 370, 460, R, MID, dash=True)
    b += subject(170, 330, 250, 335, 2.6)
    for k, (x1, x2) in enumerate(((140, 440), (140, 400), (330, 450), (330, 420), (140, 300))):
        y = 430 + k * 50
        b += line(x1, y, x2, y, DIM, HAIR)
    b += label(295, 790, "1 big start", R)
    # Green: six thumbnails, pick one.
    x0, y0 = 590, 340
    for i, ((u, v), (s, t)) in enumerate(LAYOUTS):
        col, row = i % 3, i // 3
        fx, fy = x0 + col * (FW + FG), y0 + row * (FH + FG)
        best = i == 4
        b += rect(fx, fy, FW, FH, G if best else W, BOLD if best else MID)
        b += subject(fx + u * FW, fy + v * FH, fx + s * FW, fy + t * FH, 1)
    bx = x0 + 1 * (FW + FG) + FW / 2
    b += check(bx, y0 + 2 * FH + FG + 50, 50)
    b += label(780, 790, "6 thumbnails", G)
    return b
