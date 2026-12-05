"""Most dietary salt arrives in processed and restaurant food, not from the shaker."""
from redgreen.draw import *

TITLE = "The salt is in the packet"
CAPTION = "Most of the salt is in the food before the shaker."
THEME = "health"
ALT = ("A row of ten squares. Seven solid green squares under a white food packet, labelled bought food 7. Two white "
       "outline squares labelled natural 2. One dashed red square under a white salt shaker, labelled shaker 1.")

S, GAP, X0_, TOP = 80, 8, 110, 650


def sq(i):
    return X0_ + i * (S + GAP)


def draw():
    b = ""
    for i in range(10):
        if i < 7:
            b += rect(sq(i), TOP, S, S, G, MID, fill=G)
        elif i < 9:
            b += rect(sq(i), TOP, S, S, W, MID)
        else:
            b += rect(sq(i), TOP, S, S, R, MID, dash=True)
    green_mid = (sq(0) + sq(6) + S) / 2
    b += label(green_mid, TOP + S + 62, "bought food · 7", G)
    b += label((sq(7) + sq(8) + S) / 2, TOP + S + 62, "natural · 2", MUTE)
    # The packet above the green run.
    px, pw, bot, top = green_mid - 130, 260, TOP - 50, TOP - 300
    teeth = 8
    crimp = [(px + pw - k * pw / teeth, top + (0 if k % 2 else 18)) for k in range(teeth + 1)]
    b += poly([(px, bot), (px + pw, bot)] + crimp, W, MID, close=True)
    b += line(px, top + 70, px + pw, top + 70, W, HAIR)
    b += line(px, bot - 60, px + pw, bot - 60, W, HAIR)
    # The shaker above the last square.
    cx = sq(9) + S / 2
    b += rect(cx - 38, TOP - 190, 76, 140, W, MID, r=12)
    b += rect(cx - 28, TOP - 226, 56, 36, W, MID, r=8)
    for dx in (-12, 0, 12):
        b += dot(cx + dx, TOP - 208, 4, W)
    b += label(980, TOP - 266, "shaker · 1", R, anchor="end")
    return b
