"""Practising fast with errors trains the errors; slow and clean builds the right motion."""
import math

from redgreen.draw import *

TITLE = "Half speed, no mistakes"
CAPTION = "Every mistake played at full tempo gets practised too."
THEME = "learning"
ALT = ("Two metronomes over the same row of eight notes. Top: 120 bpm, three of the notes crossed out in red. "
       "Bottom: 60 bpm, every note with a green tick above it.")

LEFT, RIGHT, GAP = 290, 980, 20
STEPS = (2, 4, 3, 5, 6, 4, 2, 3)


def metronome(x, y, swing):
    """A metronome standing on (x, y), pendulum leaning `swing` degrees."""
    b = poly([(x - 60, y), (x - 28, y - 190), (x + 28, y - 190), (x + 60, y)], W, MID, close=True)
    a = math.radians(swing)
    tx, ty = x + 170 * math.sin(a), y - 30 - 170 * math.cos(a)
    b += line(x, y - 30, tx, ty, W, MID)
    wx, wy = x + 115 * math.sin(a), y - 30 - 115 * math.cos(a)
    return b + rect(wx - 14, wy - 11, 28, 22, W, HAIR, fill=W)


def staff(top):
    b = "".join(line(LEFT, top + i * GAP, RIGHT, top + i * GAP, MUTE, HAIR) for i in range(5))
    xs = [LEFT + 50 + i * (RIGHT - LEFT - 80) / 7 for i in range(8)]
    for x, s in zip(xs, STEPS):
        y = top + 4 * GAP - s * GAP / 2
        b += dot(x, y, 11, W) + line(x + 10, y, x + 10, y - 58, W, HAIR)
    return b, xs


def draw():
    # the trap: full tempo, mistakes and all
    top = 330
    b = metronome(160, 470, 26)
    s, xs = staff(top)
    b += s + "".join(cross(xs[i], top - 70, 40, R, MID + 2) for i in (1, 4, 6))
    b += label(160, 525, "120 bpm", R)
    # what works: half the tempo, every note clean
    bot = 650
    b += metronome(160, 790, 12)
    s, xs = staff(bot)
    b += s + "".join(check(x, bot - 72, 36, G, MID) for x in xs)
    b += label(160, 845 - 4, "60 bpm", G)
    return b
