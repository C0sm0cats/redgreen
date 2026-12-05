"""Switching to a better technique makes you worse before it makes you better."""
from redgreen.draw import *

TITLE = "Worse, then better"
CAPTION = "A new technique costs you before it pays you."
THEME = "learning"
ALT = ("A skill-over-time chart. A dashed red line stays flat: the old habit. "
       "A solid green curve dips below it after the switch, then climbs far above.")


def draw():
    base = 540
    b = poly([(130, 240), (130, 790), (990, 790)], MUTE, HAIR)
    b += label(150, 262, "skill", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    b += line(130, base, 350, base, W, BOLD)
    b += line(350, base, 970, base, R, BOLD, dash=True)
    b += path(f"M350 {base} C420 {base} 440 690 520 690 C650 690 760 300 970 262", G, BOLD)
    b += dot(350, base, 17, W)
    b += label(350, base - 40, "switch", MUTE)
    b += label(520, 748, "6 weeks worse", MUTE)
    b += label(970, base + 62, "old habit", R, anchor="end")
    b += label(770, 330, "new technique", G, anchor="end")
    return b
