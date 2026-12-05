"""An unpinned dependency changes under a build that nobody touched."""
import math

from redgreen.draw import *

TITLE = "Pin the versions"
CAPTION = "It built on Friday. Monday, a library moved."
THEME = "engineering"
ALT = ("Two stacks of four blocks. Left: the bottom block, labelled latest, is dashed red and has slid sideways, "
       "and the stack above it tilts. Right: the bottom block, labelled 2.4.1, is solid green and bolted down, "
       "and the stack stands straight.")

BW, BH = 250, 108


def turned(x, y, w, h, px, py, deg):
    a = math.radians(deg)
    rot = lambda u, v: (px + (u - px) * math.cos(a) - (v - py) * math.sin(a), py + (u - px) * math.sin(a) + (v - py) * math.cos(a))
    return [rot(x, y), rot(x + w, y), rot(x + w, y + h), rot(x, y + h)]


def draw():
    ground = 830
    b = line(100, ground, 980, ground, W, MID)
    # the trap: the bottom block is whatever 'latest' is today
    lx = 160
    b += rect(lx + 90, ground - BH, BW, BH, R, BOLD, dash=True)
    b += label(lx + 90 + BW / 2, ground - BH / 2 + 11, "latest", R)
    for k in range(3):
        y = ground - BH * (k + 2) - 4 * (k + 1)
        b += poly(turned(lx, y, BW, BH, lx + 90, ground - BH, -9), W, MID, close=True)
    # what works: the version is written down and bolted
    rx = 640
    b += rect(rx, ground - BH, BW, BH, G, BOLD)
    b += label(rx + BW / 2, ground - BH / 2 + 11, "2.4.1", G)
    for bx in (rx - 22, rx + BW + 22):
        b += line(bx, ground - 46, bx, ground, G, MID) + line(bx - 12, ground - 46, bx + 12, ground - 46, G, MID)
    for k in range(3):
        y = ground - BH * (k + 2) - 4 * (k + 1)
        b += rect(rx, y, BW, BH, W, MID)
    b += check(rx + BW / 2, 300, 70, G)
    return b
