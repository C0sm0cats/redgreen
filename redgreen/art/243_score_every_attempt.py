"""Practice without feedback is repetition; each scored attempt corrects the next."""
from redgreen.draw import *

TITLE = "Score every attempt"
CAPTION = "Ten scored throws teach more than a hundred blind."
THEME = "learning"
ALT = ("Left: a figure throws dashed red arcs that vanish behind a grey curtain, no result. "
       "Right: a figure throws solid green arcs that land in the open; ten landing dots close in on a white target line.")

GROUND = 770


def draw():
    b = line(CX, 230, CX, 830, DIM, HAIR)
    b += line(100, GROUND, 480, GROUND, W, MID) + line(600, GROUND, 990, GROUND, W, MID)
    # Red: thrown behind a curtain.
    b += fig(140, GROUND, "reach", 170)
    hx, hy = joints(140, GROUND, "reach", 170)["hand_front"]
    for i, y in enumerate((420, 480, 540, 600, 660)):
        b += path(f"M{hx:.0f} {hy:.0f} Q{300 + i * 8} {300 + i * 10} 380 {y}", R, MID, dash=True)
    b += rect(380, 300, 90, GROUND - 300, W, MID, fill=DIM)
    b += label(270, 260, "no result", R)
    b += label(285, 822, "100 throws", MUTE)
    # Green: ten scored throws, each closer.
    b += fig(620, GROUND, "reach", 170)
    hx, hy = joints(620, GROUND, "reach", 170)["hand_front"]
    target = 880
    offsets = (-120, 95, -72, 55, -38, 26, -15, 9, -4, 0)
    b += line(target, GROUND - 75, target, GROUND + 30, W, MID)
    for k, o in enumerate(offsets):
        x = target + o
        if k in (0, 1, 4, 9):
            b += path(f"M{hx:.0f} {hy:.0f} Q{(hx + x) / 2 + 20:.0f} 300 {x} {GROUND - 14}", G, MID)
        b += dot(x, GROUND - 14, 14 if k == 9 else 9, G)
    b += label(980, 260, "10 throws, scored", G, anchor="end")
    b += label(target, 822, "target", MUTE)
    return b
