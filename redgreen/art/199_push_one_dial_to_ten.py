"""Small changes everywhere average out; one bold change is what people notice."""
from redgreen.draw import *

TITLE = "Push one dial to ten"
CAPTION = "Change everything a little and nothing looks new."
THEME = "creativity"
ALT = ("Two mixing desks of five sliders. Left: all five red knobs nudged from 5 to 6, grey ghosts showing "
       "where they were, labelled all to 6. Right: four white knobs at 5 and one solid green knob pushed "
       "to the top at 10, labelled one to 10.")


def desk(x0, values, colors, ghosts=False):
    y = lambda v: 700 - 42 * v
    b = rect(x0, 230, 380, 520, W, MID, r=12)
    for i, (v, c) in enumerate(zip(values, colors)):
        x = x0 + 60 + 65 * i
        b += line(x, y(10), x, y(0), MUTE, HAIR)
        if ghosts:
            b += rect(x - 24, y(5) - 13, 48, 26, DIM, HAIR, r=4)
        b += rect(x - 24, y(v) - 13, 48, 26, c, MID, fill=c, r=4)
    return b


def draw():
    b = desk(110, [6] * 5, [R] * 5, ghosts=True)
    b += label(300, 805, "all to 6", R)
    b += desk(590, [5, 5, 10, 5, 5], [W, W, G, W, W])
    b += label(780, 805, "one to 10", G)
    return b
