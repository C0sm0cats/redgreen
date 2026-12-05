"""Understanding feels continuous until you try to say it in order to someone else."""
from redgreen.draw import *

TITLE = "Teach it to find the holes"
CAPTION = "Explaining out loud shows where the knowing stops."
THEME = "learning"
ALT = ("A thought bubble above a speaker holds one unbroken white line. The same line, spoken across to a listener, "
       "comes out as solid green stretches broken by three dashed red holes.")

H = 230
SEGS = [(270, 360, G), (360, 470, R), (470, 560, G), (560, 670, R), (670, 720, G), (720, 810, R), (810, 840, G)]


def draw():
    foot = 840
    b = fig(190, foot, "stand", H, W)
    b += fig(900, foot, "stand", H, W, flip=True)
    hy = joints(190, foot, "stand", H)["head"][1]
    # In the head: one whole line.
    b += rect(240, 225, 630, 150, W, MID, r=75)
    b += line(270, 300, 840, 300, W, BOLD)  # exactly above the spoken line
    b += dot(252, 440, 14, W) + dot(222, 500, 10, W) + dot(205, 553, 7, W)
    # Out loud: the same line, with holes.
    y = hy + 4
    for x1, x2, c in SEGS:
        if c == G:
            b += line(x1, y, x2, y, G, BOLD)
        else:
            b += line(x1 + 18, y, x2 - 18, y, R, BOLD, dash=True)
    b += label(555, 428, "in your head", MUTE)
    b += label(550, y + 70, "out loud", G)
    b += label(550, y - 46, "3 holes", R)
    return b
