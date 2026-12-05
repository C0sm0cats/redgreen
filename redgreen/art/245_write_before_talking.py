"""Spoken ideas anchor on the first speaker; ideas written alone first stay independent."""
from redgreen.draw import *

TITLE = "Write before talking"
CAPTION = "Ideas spoken aloud drift toward whoever spoke first."
THEME = "teams"
ALT = ("Top: five people in a row. The first has a white speech bubble with a triangle; the other four have dashed red "
       "bubbles with the same triangle. Bottom: five cards on a table, each with a different solid green shape.")

XS = (160, 330, 500, 670, 840)


def tri(cx, cy, s, color, dash=False, fill=None):
    return poly([(cx, cy - s), (cx + s, cy + s * 0.8), (cx - s, cy + s * 0.8)], color, MID, dash, close=True, fill=fill)


def bubble(cx, cy, color, dash, tail=True):
    b = rect(cx - 62, cy - 42, 124, 84, color, MID, dash, r=20)
    if tail:
        b += poly([(cx - 20, cy + 42), (cx - 30, cy + 66), (cx + 2, cy + 42)], color, MID)
    return b


def draw():
    b = ""
    feet = 495
    for i, x in enumerate(XS):
        b += fig(x, feet, "stand", 140)
        red = i > 0
        b += bubble(x + 20, 262, R if red else W, red, tail=not red)
        b += tri(x + 20, 258, 22, R if red else W, fill=R if red else W)
    b += label(500, 548, "1 idea, 5 voices", R)
    # Green: written alone, five shapes.
    table, cy = 790, 690
    b += line(100, table, 980, table, W, MID)
    for x in XS:
        b += rect(x - 68, cy - 80, 136, 160, W, MID)
    s = 34
    b += tri(XS[0], cy - 4, s, G, fill=G)
    b += circle(XS[1], cy, s, G, MID, fill=G)
    b += rect(XS[2] - s, cy - s, 2 * s, 2 * s, G, MID, fill=G)
    b += poly([(XS[3], cy - s - 6), (XS[3] + s + 6, cy), (XS[3], cy + s + 6), (XS[3] - s - 6, cy)], G, MID, close=True, fill=G)
    b += poly([(XS[4] - s, cy - 10), (XS[4] + s, cy - 10), (XS[4] + s, cy + 10), (XS[4] - s, cy + 10)], G, MID, close=True, fill=G)
    b += rect(XS[4] - 10, cy - s, 20, 2 * s, G, MID, fill=G)
    b += label(500, 838, "5 ideas, written", G)
    return b
