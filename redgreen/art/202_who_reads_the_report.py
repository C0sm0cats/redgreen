"""A weekly report nobody reads is a recurring cost with no buyer."""
from redgreen.draw import *

TITLE = "Who reads the report?"
CAPTION = "An hour a week, unread, is 52 hours a year."
THEME = "work"
ALT = ("Left: a figure adds a sheet to a tall dashed red stack of pages in front of an empty chair. "
       "Right: a card holding one solid green line travels along an arrow to a figure reaching for it.")


def chair(x, y, h=200):
    """An empty chair seen from the side, facing left, feet on y."""
    seat = y - h * 0.45
    return (line(x + 70, y, x + 70, y - h, W, MID) + line(x, seat, x + 70, seat, W, MID)
            + line(x, seat, x, y, W, MID))


def draw():
    floor = 780
    b = line(90, floor, 540, floor, MUTE, HAIR)
    j = joints(150, floor, "carry", 230)
    b += fig(150, floor, "carry", 230)
    hx, hy = j["hand_front"]
    b += line(hx - 6, hy - 6, hx + 44, hy - 18, W, MID)
    # The stack: 52 weekly sheets, piling up.
    left, w = 260, 130
    sheet = 62
    top = floor - 7 * sheet
    for i in range(7):
        off = (-10, 6, -4, 10, -8, 4, 0)[i]
        b += rect(left + off, floor - (i + 1) * sheet + 4, w, sheet - 8, R, MID, dash=True)
    b += label(left + w / 2, top - 40, "52 h · 0 read", R)
    b += chair(440, floor)
    # The one line somebody waits for.
    b += rect(630, 470, 150, 100, W, MID)
    b += line(655, 520, 755, 520, G, BOLD)
    b += arrow(800, 520, 838, 548, G, MID)
    b += fig(910, floor, "reach", 230, flip=True)
    b += line(620, floor, 1000, floor, MUTE, HAIR)
    b += label(800, 420, "1 line · read", G)
    return b
