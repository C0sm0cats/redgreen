"""Notes that copy the source skip the step where learning happens: saying it again, shorter."""
from redgreen.draw import *

TITLE = "Notes in your own words"
CAPTION = "Copying the slide word for word skips the thinking."
THEME = "learning"
ALT = ("Left: a slide with eight lines of text. Middle: a notebook page with the same eight lines copied in "
       "dashed red. Right: a page with three short solid green lines joined by arrows.")

TOP, H, WID = 250, 430, 250


def lines(left, color, dash=False, w=MID):
    return "".join(line(left + 30, TOP + 70 + i * 46, left + WID - 30 - (i % 3) * 30, TOP + 70 + i * 46,
                        color, w, dash) for i in range(8))


def draw():
    # the source
    b = rect(100, TOP, WID, H, W, MID) + line(130, TOP + 34, 260, TOP + 34, W, BOLD)
    b += lines(100, MUTE, w=HAIR)
    b += label(225, TOP + H + 60, "slide", MUTE)
    # the trap: the same eight lines again
    b += rect(415, TOP, WID, H, W, MID, r=10)
    b += lines(415, R, dash=True)
    b += label(540, TOP + H + 60, "8 lines copied", R)
    # what works: three lines, linked
    b += rect(730, TOP, WID, H, W, MID, r=10)
    for i, (y, ln) in enumerate(((TOP + 80, 150), (TOP + 215, 110), (TOP + 350, 170))):
        b += line(770, y, 770 + ln, y, G, BOLD)
        if i < 2:
            b += arrow(800, y + 30, 800, y + 105, G, MID)
    b += label(855, TOP + H + 60, "3 in my words", G)
    return b
