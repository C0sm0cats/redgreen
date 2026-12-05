"""Much of what makes a new field hard is vocabulary: learn the terms and the texts open up."""
from redgreen.draw import *

TITLE = "Learn the nouns first"
CAPTION = "Half the difficulty of a new field is two hundred words."
THEME = "learning"
ALT = ("Left: a page of text in which nine words are dashed red boxes, marked 9 stops. Middle: a solid green "
       "glossary card of 200 words. Right: the same page with those nine words solid green, read straight through.")

ROWS = [(60, 90, 40, 70), (80, 50, 100, 30), (40, 70, 60, 90), (100, 40, 80, 40), (50, 90, 50, 70),
        (70, 60, 90, 40), (90, 40, 60, 70), (40, 80, 70, 50), (60, 50, 100, 50)]
UNKNOWN = {(0, 1), (1, 2), (2, 3), (3, 0), (4, 1), (5, 2), (6, 0), (7, 3), (8, 2)}
PW, TOP = 290, 270


def page(x, known):
    b = rect(x, TOP, PW, 470, W, MID)
    for r, words in enumerate(ROWS):
        y = TOP + 40 + r * 46
        wx = x + 26
        for c, w in enumerate(words):
            w = w * 0.78
            if (r, c) in UNKNOWN:
                b += (rect(wx, y - 4, w, 22, G, HAIR, fill=G) if known
                      else rect(wx, y - 6, w, 26, R, HAIR, dash=True))
            else:
                b += rect(wx, y, w, 14, W, HAIR, fill=W)
            wx += w + 12
    return b


def draw():
    b = page(100, False)
    b += label(245, 805, "9 stops", R)
    # The glossary card.
    cx, cy = 455, 370
    b += rect(cx, cy, 160, 230, G, MID)
    for i in range(6):
        y = cy + 34 + i * 33
        b += rect(cx + 20, y, 40, 14, G, HAIR, fill=G) + line(cx + 72, y + 7, cx + 140, y + 7, W, HAIR)
    b += label(535, 660, "200 words", G)
    b += arrow(630, 485, 680, 485, W, MID)
    b += page(700, True)
    b += label(845, 805, "0 stops", G)
    return b
