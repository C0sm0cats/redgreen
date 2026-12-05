"""Procedures written during an incident are worse than procedures written before one."""
from redgreen.draw import *

TITLE = "Runbooks are written calm"
CAPTION = "Nobody writes clear steps with a pager going off."
THEME = "engineering"
ALT = ("Two clocks, each above a page. At 3:00: a page of scrawled dashed red lines. "
       "At 14:00: a tidy page of five numbered steps in solid green.")


def clock(cx, cy, hour):
    b = circle(cx, cy, 62, W, MID)
    a = math.radians(hour % 12 * 30)
    b += line(cx, cy, cx, cy - 46, W, MID) + line(cx, cy, cx + 32 * math.sin(a), cy - 32 * math.cos(a), W, BOLD)
    return b


def draw():
    # the trap: written at 3 a.m.
    b = clock(200, 300, 3) + label(290, 312, "3:00 · paged", R, anchor="start")
    b += rect(110, 410, 360, 420, W, MID, r=10)
    for i in range(6):
        y = 470 + i * 60
        b += path(f"M150 {y} Q190 {y - 22} 240 {y + 4} T{330 + (i % 3) * 30} {y - 4}", R, MID, dash=True)
    # what works: written at 2 p.m.
    b += clock(650, 300, 14) + label(740, 312, "14:00 · calm", G, anchor="start")
    b += rect(600, 410, 380, 420, W, MID, r=10)
    for i in range(5):
        y = 480 + i * 72
        b += label(650, y + 11, str(i + 1), G)
        b += line(700, y, 900 - (i % 2) * 50, y, G, BOLD)
    return b
