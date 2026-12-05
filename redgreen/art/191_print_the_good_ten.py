"""Photos kept by the thousand on a phone are never looked at; ten printed ones are seen every day."""
from redgreen.draw import *

TITLE = "Print the good ten"
CAPTION = "Forty thousand photos, and not one of them on a wall."
THEME = "life"
ALT = ("Left: a phone outline packed with a dense grid of tiny red squares, labelled 40,000. Right: a wall "
       "above a sofa with ten solid green picture frames in two rows, labelled 10 on the wall.")


def draw():
    # The trap: everything kept, nothing seen.
    b = rect(110, 215, 300, 620, W, MID, r=36)
    for i in range(11):
        for j in range(24):
            if 11 <= j <= 13:  # a clean band for the count
                continue
            b += rect(140 + 22 * i, 255 + 22 * j, 14, 14, R, HAIR, fill=R)
    b += label(260, 535, "40,000", R, size=44)
    # What works: ten, framed, on the wall above the sofa.
    w, h, gap, left = 76, 96, 21, 505
    for i in range(10):
        x, y = left + (i % 5) * (w + gap), 240 + (i // 5) * (h + 30)
        b += rect(x, y, w, h, G, MID)
        b += poly([(x + 14, y + h - 16), (x + 34, y + 50), (x + 48, y + 66), (x + 62, y + h - 16)], G, HAIR)
    b += rect(545, 570, 380, 80, W, MID, r=16)
    b += rect(545, 650, 380, 70, W, MID, r=10)
    b += rect(497, 610, 48, 110, W, MID, r=16) + rect(925, 610, 48, 110, W, MID, r=16)
    b += line(530, 720, 530, 750, W, MID) + line(940, 720, 940, 750, W, MID)
    b += line(490, 760, 980, 760, MUTE, HAIR)
    b += label(735, 820, "10 on the wall", G)
    return b
