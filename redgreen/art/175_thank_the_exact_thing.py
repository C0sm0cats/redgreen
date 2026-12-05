"""Specific thanks tells people what to keep doing; generic praise tells them nothing."""
from redgreen.draw import *

TITLE = "Thank the exact thing"
CAPTION = "‘Great job’ fades by lunch. ‘The chart on slide 4’ lasts."
THEME = "teams"
ALT = ("A figure stands at a pinboard. A solid green card reading slide 4 chart stays pinned. "
       "A dashed red card reading great job has come loose and falls below the board.")


def draw():
    b = rect(330, 230, 650, 380, W, MID, r=8)
    # what works: specific, pinned
    b += rect(390, 300, 300, 120, G, BOLD, r=8) + dot(540, 300, 13, W)
    b += label(540, 374, "slide 4 chart", G)
    # the trap: generic, falling
    b += dot(850, 300, 13, W)
    b += group(rect(-130, -55, 260, 110, R, BOLD, dash=True, r=8), 820, 745, 8)
    b += label(820, 757, "great job", R)
    for dx in (-60, 0, 60):
        b += line(820 + dx, 622 + abs(dx) / 4, 820 + dx, 652 + abs(dx) / 4, MUTE, HAIR)
    b += fig(200, 840, "reach", 240)
    b += label(540, 475, "still up friday", MUTE)
    return b
