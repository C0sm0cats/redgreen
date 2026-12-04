"""People adapt to a crooked situation until it looks straight; newcomers still see the tilt."""
from redgreen.draw import *

TITLE = "Ask the new person"
CAPTION = "After three months, nobody sees the mess any more."
THEME = "teams"
ALT = ("A room drawn tilted ten degrees in dashed red, with three white figures inside leaning with it. "
       "In the doorway on the right, one green figure stands perfectly upright next to a vertical guide.")

TILT = 10


def rot(x, y, ox, oy, deg=TILT):
    t = math.radians(deg)
    dx, dy = x - ox, y - oy
    return ox + dx * math.cos(t) - dy * math.sin(t), oy + dx * math.sin(t) + dy * math.cos(t)


def draw():
    b = ""
    ox, oy = 130, 660  # pivot: bottom-left corner of the room
    w, h = 640, 400
    r = lambda x, y: rot(ox + x, oy + y, ox, oy)
    door_top = -190
    # Room outline with a door gap in the right wall.
    b += poly([r(w, door_top), r(w, -h), r(0, -h), r(0, 0), r(w, 0)], R, BOLD, dash=True)
    # Figures inside, leaning with the floor.
    for x in (150, 300, 450):
        fx, fy = r(x, 0)
        b += group(fig(0, 0, "stand", 170, W), fx, fy, TILT)
    # The newcomer, upright, at the threshold.
    nx, ny = r(w, 0)
    b += line(nx - 10, ny, nx + 150, ny, W, MID)
    b += fig(nx + 40, ny, "stand", 170, G)
    # Plumb line against the room's corner.
    cx, cy = r(0, -h)
    b += line(cx, cy, cx, oy, MUTE, HAIR)
    b += arc(cx, cy, 200, 180 - TILT, 180, MUTE, HAIR)
    b += label(cx + 30, cy + 250, "10°", MUTE, anchor="start")
    b += label(330, 250, "day 90", R)
    b += label(nx + 40, ny + 52, "day 1", G)
    return b
