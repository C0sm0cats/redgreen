"""Knowledge is a snapshot: the world it describes keeps changing after you learn it."""
import math

from redgreen.draw import *

TITLE = "The map has a date"
CAPTION = "What you know was true when you learned it."
THEME = "thinking"
ALT = ("Left: a folded map dated 2019 with a dashed red route straight between two dots. Right: the same two dots "
       "on the ground today, with a river between them; the red route stops at a cross, and a green route goes round by a bridge.")

ROUTE_Y = 565
MAP = (100, ROUTE_Y - 145, 340, 290)  # x, y, w, h
RIVER, RY0, RY1 = 770, 285, 815


def bank(dx):
    pts = [(RIVER + dx + 16 * math.sin((y - RY0) / 70), y) for y in range(RY0, RY1 + 1, 10)]
    return poly(pts, W, MID)


def draw():
    x, y, w, h = MAP
    # The map: drawn in 2019, before the river moved.
    b = rect(x, y, w, h, W, MID)
    for i in (1, 2):
        b += line(x + w * i / 3, y + 8, x + w * i / 3, y + h - 8, DIM, HAIR)
    my = y + h / 2
    b += line(x + 50, my, x + w - 50, my, R, BOLD, dash=True)
    b += dot(x + 50, my, 14, W) + dot(x + w - 50, my, 14, W)
    b += label(x, y - 30, "map · 2019", MUTE, anchor="start")
    b += label(x + w / 2, y + h + 60, "straight across", R)
    # The ground today: a river through the old route.
    b += bank(-34) + bank(34)
    # The bridge: two rails across the water.
    by = 375
    b += line(RIVER - 70, by - 22, RIVER + 70, by - 22, W, MID) + line(RIVER - 70, by + 22, RIVER + 70, by + 22, W, MID)
    a, z = (565, ROUTE_Y), (975, ROUTE_Y)
    b += line(a[0], ROUTE_Y, RIVER - 62, ROUTE_Y, R, BOLD, dash=True)
    b += cross(RIVER, ROUTE_Y, 46, R, BOLD)
    b += poly([a, (675, by), (865, by), z], G, BOLD)
    b += dot(*a, 14, W) + dot(*z, 14, W)
    b += label(RIVER, 262, "by the bridge", G)
    b += label(990, y + h + 60, "today", MUTE, anchor="end")
    return b
