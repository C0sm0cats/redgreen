"""A new hire with no named person to ask keeps the questions to themselves."""
from redgreen.draw import *

TITLE = "Give them a buddy"
CAPTION = "New hires ask when they know exactly whom to ask."
THEME = "teams"
ALT = ("Two 30-day timelines for a new hire. Top: the hire stands alone while red question marks pile up "
       "higher each week, unasked. Bottom: the hire stands beside a green buddy and a green tick sits on day one.")

LEFT, RIGHT = 290, 980


def qmark(x, y, s=46):
    """A question mark standing on (x, y), s px tall."""
    return arc(x, y - 0.72 * s, 0.2 * s, -90, 180, R, 6) + line(x, y - 0.52 * s, x, y - 0.3 * s, R, 6) + dot(x, y - 0.06 * s, 4.5, R)


def timeline(y):
    b = line(LEFT, y, RIGHT, y, W, MID)
    return b + "".join(line(LEFT + i * (RIGHT - LEFT) / 30, y, LEFT + i * (RIGHT - LEFT) / 30, y + 14, MUTE, HAIR)
                       for i in (0, 7, 14, 21, 28))


def draw():
    # the trap: alone, the questions pile up unasked
    top = 470
    b = fig(150, top, "stand", 190) + timeline(top)
    for col, count in enumerate((1, 2, 3, 4, 5)):
        x = LEFT + 60 + col * 140
        b += "".join(qmark(x, top - 16 - k * 46, 40) for k in range(count))
    b += label(LEFT, top + 62, "alone · 15 unasked", R, anchor="start")
    # what works: a named person, first question on day one
    bot = 790
    b += fig(110, bot, "stand", 190) + fig(200, bot, "stand", 190, G, flip=True)
    b += timeline(bot)
    b += check(LEFT + 40, bot - 60, 64, G)
    b += label(LEFT + 90, bot - 80, "buddy · asked day 1", G, anchor="start")
    b += label(LEFT, bot + 48, "day 1", MUTE, anchor="start")
    b += label(RIGHT, bot + 48, "day 30", MUTE, anchor="end")
    return b
