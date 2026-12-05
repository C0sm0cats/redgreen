"""Adjectives hide the size of a change; a number shows it."""
from redgreen.draw import *

TITLE = "How much is much?"
CAPTION = "‘Much faster’ turned out to mean 4%."
THEME = "thinking"
ALT = ("A dashed red speech bubble saying much faster hangs above two white load-time bars of almost equal "
       "height, before and after. A small solid green dimension line between their tops reads 4%, with a tick.")

BASE = 780


def draw():
    # The trap: the adjective, big and loud.
    b = rect(210, 212, 620, 110, R, MID, True, r=24)
    b += poly([(600, 322), (640, 368), (665, 322)], R, MID, True)
    b += label(520, 289, "much faster", R, size=60, bg=False)
    # The bars it describes.
    before, after = 380, 365
    b += line(110, BASE, 960, BASE, MUTE, HAIR)
    b += label(960, BASE - 24, "load time", MUTE, anchor="end")
    b += rect(290, BASE - before, 200, before, W, MID, fill=W)
    b += rect(550, BASE - after, 200, after, W, MID, fill=W)
    # What works: measure the gap.
    b += line(500, BASE - before, 850, BASE - before, MUTE, HAIR)
    b += line(760, BASE - after, 850, BASE - after, MUTE, HAIR)
    b += dim(850, BASE - before, 850, BASE - after, G, MID, tick=24)
    b += label(880, BASE - before + 30, "4%", G, size=60, anchor="start")
    b += check(970, BASE - before + 80, 44)
    b += label(390, BASE + 46, "before", MUTE)
    b += label(650, BASE + 46, "after", MUTE)
    return b
