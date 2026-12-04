"""An objection only changes the plan if it is raised where the plan is decided."""
from redgreen.draw import *

TITLE = "Argue in the room"
CAPTION = "The objection saved for the corridor ships anyway."
THEME = "teams"
ALT = ("A meeting room with a plan on the wall and a table. Inside, a figure points at the plan, a solid green speech "
       "bubble aimed at it. Outside the door, two figures in the corridor share a dashed red speech bubble.")

FLOOR = 790
WALL_L, WALL_R, CEIL, DOOR_TOP = 95, 610, 250, 560


def bubble(x, y, w, h, a, tip, color, dash):
    """A rounded speech bubble with its tail leaving the bottom edge at x + a and ending at `tip`."""
    r, tw = 26, 34
    px, py = tip
    d = (f"M{x + r} {y} H{x + w - r} Q{x + w} {y} {x + w} {y + r} V{y + h - r} Q{x + w} {y + h} {x + w - r} {y + h} "
         f"H{x + a + tw} L{px} {py} L{x + a} {y + h} H{x + r} Q{x} {y + h} {x} {y + h - r} V{y + r} "
         f"Q{x} {y} {x + r} {y} Z")
    b = path(d, color, MID, dash)
    for i, k in enumerate((0.72, 0.5)):
        b += line(x + 28, y + 30 + i * 28, x + 28 + (w - 56) * k, y + 30 + i * 28, color, MID)
    return b


def draw():
    b = line(X0 + 10, FLOOR, X1 - 10, FLOOR, W, MID)
    b += poly([(WALL_L, FLOOR), (WALL_L, CEIL), (WALL_R, CEIL), (WALL_R, DOOR_TOP)], W, MID)
    # the plan on the wall
    px, py, pw, ph = 140, 470, 170, 210
    b += rect(px, py, pw, ph, W, MID, r=4)
    for i, k in enumerate((0.7, 0.5, 0.8, 0.4)):
        b += line(px + 28, py + 48 + i * 42, px + 28 + (pw - 56) * k, py + 48 + i * 42, W, MID)
    # a colleague at the table, and the person who objects where it counts
    cx, ch = 520, 180
    seat = FLOOR - 0.29 * ch + 6
    b += poly([(cx + 34, seat - 100), (cx + 34, FLOOR)], W, MID) + poly([(cx + 34, seat), (cx - 30, seat), (cx - 30, FLOOR)], W, MID)
    b += fig(cx, FLOOR, "sit", ch, W, flip=True)
    sx = 400
    b += fig(sx, FLOOR, "point", 210, W, flip=True)
    hx, hy = joints(sx, FLOOR, "point", 210, flip=True)["head"]
    b += bubble(200, 300, 200, 100, 120, (hx - 10, hy - 36), G, False)
    # the corridor
    a, c = 735, 905
    b += fig(a, FLOOR, "stand", 200, W)
    b += fig(c, FLOOR, "stand", 200, W, flip=True)
    ax, ay = joints(a, FLOOR, "stand", 200)["head"]
    b += bubble(725, 300, 200, 100, 40, (ax + 6, ay - 36), R, True)
    b += label(WALL_L + 252, 836, "in the room", G)
    b += label((a + c) / 2, 836, "in the corridor", R)
    return b
