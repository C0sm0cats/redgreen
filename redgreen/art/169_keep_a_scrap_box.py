"""Starting is easier from collected fragments than from nothing."""
from redgreen.draw import *

TITLE = "Keep a scrap box"
CAPTION = "A blank Monday is easier with a box of scraps."
THEME = "creativity"
ALT = ("Left: an empty page with only a blinking cursor, outlined in dashed red. Right: an open green box "
       "of paper scraps, three arrows leading from it into the three green lines "
       "of a page.")


def draw():
    # the trap: the blank page
    b = rect(100, 250, 230, 460, R, BOLD, dash=True)
    b += line(140, 300, 140, 345, W, BOLD)
    b += label(215, 790, "blank page", R)
    # what works: a box of saved pieces feeding the page
    b += poly([(400, 560), (425, 720), (555, 720), (580, 560)], G, BOLD, close=True)
    for x, y, rot in ((415, 515, -14), (470, 500, 9), (520, 518, -5)):
        b += group(rect(0, 0, 54, 40, W, MID), x, y, rot)
    b += label(490, 790, "scrap box", G)
    b += rect(720, 250, 260, 460, W, MID)
    for i, ln in enumerate((180, 150, 190, 120, 170)):
        y = 300 + i * 44
        b += line(755, y, 755 + ln, y, G, MID) if y in (300, 388, 476) else line(755, y, 755 + ln, y, MUTE, HAIR)
    for k, y in enumerate((300, 388, 476)):
        b += arrow(605, 590 + k * 40, 700, y, G, MID, bend=-8)
    b += label(850, 790, "3 lines by 9:05", MUTE)
    return b
