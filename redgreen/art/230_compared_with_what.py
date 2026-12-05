"""A result means little until it is set against a baseline."""
from redgreen.draw import *

TITLE = "Compared with what?"
CAPTION = "Up 20% sounds good until the market rose 30%."
THEME = "thinking"
ALT = ("Left: one dashed red bar alone on a baseline, us +20%. Right: the same bar in white beside a taller white bar, "
       "market +30%, with a solid green dimension line marking the gap between their tops: 10 points behind.")

BASE, K = 770, 15  # px per percentage point


def draw():
    us, mk = BASE - 20 * K, BASE - 30 * K
    b = line(110, BASE, 430, BASE, MUTE, HAIR) + line(530, BASE, 990, BASE, MUTE, HAIR)
    # Alone.
    b += rect(190, us, 150, 20 * K, R, BOLD, dash=True)
    b += label(265, BASE + 50, "us +20%", R)
    # Against the market.
    b += rect(570, us, 150, 20 * K, W, MID, fill=W)
    b += rect(800, mk, 150, 30 * K, W, MID, fill=W)
    b += line(720, us, 800, us, MUTE, HAIR)
    b += dim(760, us - 6, 760, mk + 6, G, BOLD, tick=22)
    b += label(990, mk - 40, "10 points behind", G, anchor="end")
    b += label(645, BASE + 50, "us +20%", MUTE)
    b += label(875, BASE + 50, "market +30%", MUTE)
    return b
