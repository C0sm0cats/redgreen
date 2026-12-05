"""A trip timed to the minute has no room for the barrier that always comes down."""
from redgreen.draw import *

TITLE = "Ten minutes of slack"
CAPTION = "A twenty-minute trip assumes nothing goes wrong."
THEME = "life"
ALT = ("A timeline from 8:30 to 9:10 with an office door at 9:00. Both trips wait seven minutes at a closed barrier. "
       "A dashed red trip leaves at 8:40 and ends past the door at 9:07 with a cross. "
       "A solid green trip leaves at 8:30 and ends at 8:57 with a tick.")

PX = 21  # px per minute
T0 = 120  # 8:30


def at(minute):
    return T0 + (minute - 30) * PX


def barrier(x, y):
    """A closed barrier seen from above: the bar lowered across the road."""
    return line(x, y + 50, x, y - 62, W, BOLD)


def trip(start, y, color, dash):
    end = start + 27
    stop = at(start + 8)
    b = line(at(start), y, stop - 30, y, color, BOLD, dash)
    b += barrier(stop - 10, y)
    b += dim(stop + 20, y, at(start + 15) - 20, y)
    b += label((stop + at(start + 15)) / 2, y - 36, "+7 min", MUTE)
    b += line(at(start + 15), y, at(end), y, color, BOLD, dash)
    b += dot(at(start), y, 16, W)
    return b, end


def draw():
    door = at(60)
    b = line(door, 330, door, 425, MUTE, HAIR) + line(door, 475, door, 790, MUTE, HAIR)
    b += rect(door - 45, 210, 90, 120, W, MID)
    b += dot(door + 24, 275, 7, W)
    b += label(door, 836, "9:00", MUTE)
    r, end = trip(40, 450, R, True)
    b += r + cross(at(end) + 4, 450, 52, R, BOLD)
    b += label(at(40), 518, "leave 8:40", R, anchor="start")
    b += label(at(end) + 4, 518, "9:07", R)
    g, end = trip(30, 680, G, False)
    b += g + check(at(end) - 34, 618, 56, G, BOLD)
    b += label(at(30), 748, "leave 8:30", G, anchor="start")
    b += label(at(end) - 30, 748, "8:57", G)
    return b
