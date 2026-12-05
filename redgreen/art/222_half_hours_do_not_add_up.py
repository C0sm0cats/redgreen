"""Free time scattered between meetings cannot hold deep work; the same time in one block can."""
from redgreen.draw import *

TITLE = "Half-hours do not add up"
CAPTION = "Three hours in six pieces holds no three-hour task."
THEME = "work"
ALT = ("Two working-day bars from 9:00 to 17:00. Top: white meetings scattered across the day, leaving six "
       "dashed red half-hour gaps. Bottom: the same meetings packed into the morning, leaving one solid green three-hour block.")

LEFT, PX = 120, 100  # px per hour
H = 120


def draw():
    b = ""
    # Top day: meetings scattered, six half-hour gaps.
    y = 280
    x = LEFT
    for i, m in enumerate((70, 80, 70, 60, 90, 80, 50)):
        b += rect(x, y, m, H, W, MID, fill=W)
        x += m
        if i < 6:
            b += rect(x + 9, y + 9, 50 - 18, H - 18, R, MID, dash=True)
            x += 50
    b += label(LEFT, y - 34, "6 × 30 min", R, anchor="start")
    # Bottom day: meetings packed, one block.
    y = 560
    b += rect(LEFT, y, 500, H, W, MID, fill=W)
    b += rect(LEFT + 500 + 9, y + 9, 300 - 18, H - 18, G, MID, fill=G)
    b += label(LEFT + 650, y - 34, "1 × 3 h", G)
    # Time axis.
    b += label(LEFT, 800, "9:00", MUTE, anchor="start", bg=False)
    b += label(LEFT + 800, 800, "17:00", MUTE, anchor="end", bg=False)
    b += line(LEFT, 760, LEFT + 800, 760, MUTE, HAIR)
    return b
