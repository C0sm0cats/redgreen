"""Knowledge is a snapshot: the world it describes keeps changing after you learn it."""
import math

from redgreen.draw import *

TITLE = "The map has a date"
CAPTION = "What you know was true when you learned it."
THEME = "thinking"
ALT = ("Left: a map dated 2019, a river with a bridge on it, and a dashed red route straight across the bridge between two dots. "
       "Right: the same ground today; the old bridge is a grey ghost, the red route stops at a cross, and a green route goes round by a new bridge.")

ROUTE_Y = 565
MAP = (90, ROUTE_Y - 160, 380, 320)  # x, y, w, h
RIVER, RY0, RY1 = 770, 305, 770


def bank(dx, river=RIVER, y0=RY0, y1=RY1, amp=16, w=MID):
    pts = [(river + dx + amp * math.sin((y - y0) / 70), y) for y in range(y0, y1 + 1, 10)]
    return poly(pts, W, w)


def bridge(x, y, half, gap, color=W, w=MID):
    """Two rails across the water."""
    return line(x - half, y - gap, x + half, y - gap, color, w) + line(x - half, y + gap, x + half, y + gap, color, w)


def draw():
    x, y, w, h = MAP
    # The map: right in 2019.
    b = rect(x, y, w, h, W, MID)
    my = y + h / 2
    mx = x + w / 2
    # In 2019 the river was there too, and a bridge sat on the straight line.
    b += bank(-24, mx, y + 14, y + h - 14, 10, MID) + bank(24, mx, y + 14, y + h - 14, 10, MID)
    b += bridge(mx, my, 44, 24)
    b += line(x + 50, my, x + w - 50, my, R, BOLD, dash=True)
    b += dot(x + 50, my, 14, W) + dot(x + w - 50, my, 14, W)
    b += label(x, y - 30, "map · 2019", MUTE, anchor="start")
    b += label(x + w / 2, y + h + 60, "old bridge", R)
    # The ground today: a river through the old route.
    b += bank(-34) + bank(34)
    # The bridge: two rails across the water.
    by = 375
    b += bridge(RIVER, by, 70, 22)
    b += bridge(RIVER, ROUTE_Y, 62, 22, DIM, HAIR)  # the old bridge, gone
    a, z = (585, ROUTE_Y), (975, ROUTE_Y)
    b += line(a[0], ROUTE_Y, RIVER - 62, ROUTE_Y, R, BOLD, dash=True)
    b += cross(RIVER, ROUTE_Y, 46, R, BOLD)
    b += poly([a, (685, by), (865, by), z], G, BOLD)
    b += dot(*a, 14, W) + dot(*z, 14, W)
    b += label(RIVER, 262, "new bridge", G)
    b += label(RIVER, 826, "ground · today", MUTE)
    return b
