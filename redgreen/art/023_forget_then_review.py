"""Spaced repetition: each review, timed just before forgetting, makes the next forgetting slower."""
import math

from redgreen.draw import *

TITLE = "Forget, then review"
CAPTION = "Reviewing just before you forget is the whole trick."
THEME = "learning"
ALT = ("A memory-over-time chart. A dashed red curve starts high and decays to almost nothing. A solid green "
       "sawtooth decays the same way at first, then jumps back to the top four times, each fall slower than the last.")

LEFT, RIGHT, BASE, SCALE = 150, 975, 790, 470
FLOOR = 0.06


def y(r):
    return BASE - 10 - SCALE * (FLOOR + (1 - FLOOR) * r)


def draw():
    b = poly([(130, 240), (130, BASE), (990, BASE)], MUTE, HAIR)
    b += label(150, 262, "memory", MUTE, anchor="start", bg=False)
    b += label(990, 838, "time", MUTE, anchor="end", bg=False)
    # Cram once: one fall, all the way down.
    red = [(x, y(math.exp(-(x - LEFT) / 70))) for x in range(LEFT, RIGHT + 1, 5)]
    b += poly(red, R, BOLD, dash=True)
    # Review each time memory halves; every review slows the next fall.
    green, start, reviews = [], LEFT, []
    for s in (70, 130, 240, 450, 1100):
        end = min(RIGHT, start + round(s * math.log(2)))
        green += [(x, y(math.exp(-(x - start) / s))) for x in range(start, end, 4)] + [(end, y(math.exp(-(end - start) / s)))]
        if end < RIGHT:
            reviews.append(end)
            green.append((end, y(1)))
        start = end
    b += poly(green, G, BOLD)
    for x in reviews:
        b += dot(x, y(1), 13, G)
    b += label(reviews[-1], y(1) - 34, "4th review", MUTE)
    b += label(975, y(0) - 30, "crammed once", R, anchor="end")
    b += label(975, 420, "reviewed", G, anchor="end")
    return b
