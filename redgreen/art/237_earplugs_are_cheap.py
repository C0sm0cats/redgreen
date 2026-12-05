"""A small cut in decibels is a large cut in the energy reaching the ear."""
from redgreen.draw import *

TITLE = "Earplugs are cheap"
CAPTION = "Twenty decibels less is a hundredth of the energy."
THEME = "health"
ALT = ("Sound energy as dots. Left: a grey frame filled with a 10 by 10 grid of solid red dots, concert 100 dB. "
       "Right: the same frame holding one solid green dot, with plugs 80 dB. Between them: ÷ 100.")

STEP, RAD = 32, 11
TOP = 340
SIDE = 9 * STEP + 2 * RAD + 60  # frame around a 10 x 10 grid


def frame_at(x):
    return rect(x, TOP, SIDE, SIDE, DIM, HAIR, r=10)


def draw():
    lx, rx = 100, 980 - SIDE
    b = frame_at(lx) + frame_at(rx)
    x0, y0 = lx + 30 + RAD, TOP + 30 + RAD
    for i in range(100):
        b += dot(x0 + (i % 10) * STEP, y0 + (i // 10) * STEP, RAD, R)
    b += dot(rx + 30 + RAD, TOP + 30 + RAD, RAD, G)
    b += label((lx + SIDE + rx) / 2, TOP + SIDE / 2 + 11, "÷ 100", MUTE)
    b += label(lx + SIDE / 2, TOP + SIDE + 60, "concert 100 dB", R)
    b += label(rx + SIDE / 2, TOP + SIDE + 60, "with plugs 80 dB", G)
    return b
