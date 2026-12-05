"""Most decisions are two-way doors; save slow deliberation for the few that are not."""
from redgreen.draw import *

TITLE = "Doors that lock behind you"
CAPTION = "Decide slowly only where you cannot walk back out."
THEME = "thinking"
ALT = ("Plan view of a wall with two doors. Left door stands open: a solid green arrow goes in and another "
       "comes back out. Right door has shut behind the walker: a white arrow in, a dashed red path back that "
       "stops at a cross on the closed door.")

WALL = 520
L0, L1 = 215, 365   # left opening
R0, R1 = 665, 815   # right opening


def draw():
    # A wall seen from above, broken by two door openings.
    b = line(85, WALL, L0, WALL, W, 16) + line(L1, WALL, R0, WALL, W, 16) + line(R1, WALL, 995, WALL, W, 16)
    # What works: the door stays open, in and back out.
    b += arc(L0, WALL, 150, 0, 90, MUTE, HAIR) + line(L0, WALL, L0, WALL - 150, W, MID)
    b += arrow(265, 730, 265, 310, G, BOLD) + arrow(320, 310, 320, 730, G, BOLD)
    b += dot(265, 760, 18, W)
    b += label(290, 822, "opens both ways", G)
    b += label(290, 240, "try it", MUTE)
    # The trap: the door has swung shut behind the walker.
    b += arc(R0, WALL, 150, 0, 90, DIM, HAIR) + line(R0, WALL, R1, WALL, W, MID)
    b += line(715, 730, 715, WALL + 34, W, MID) + arrow(715, WALL - 34, 715, 330, W, MID)  # broken where it shut
    b += dot(715, 290, 18, W)
    b += line(770, 310, 770, 414, R, BOLD, dash=True) + cross(770, 478, 46, R, BOLD)
    b += label(740, 822, "locks behind you", R)
    b += label(740, 240, "think first", MUTE)
    return b
