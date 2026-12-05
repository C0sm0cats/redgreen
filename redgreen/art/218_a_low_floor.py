"""The less you need each month, the more offers you can afford to turn down."""
from redgreen.draw import *

TITLE = "A low floor"
CAPTION = "Need 4,000 a month: one offer. Need 2,000: all five."
THEME = "money"
ALT = ("Two charts of the same five job offers as dots by pay. Left: a high dashed red floor line leaves one dot above it, "
       "circled in dashed red: must take it. Right: a low solid green floor leaves all five above it; a green circle picks one.")

OFFERS = [(0, 520), (1, 440), (2, 610), (3, 330), (4, 480)]


def chart(x0, floor_y, color, dash):
    b = poly([(x0, 270), (x0, 790), (x0 + 400, 790)], MUTE, HAIR)
    b += line(x0 + 10, floor_y, x0 + 400, floor_y, color, BOLD, dash)
    for i, y in OFFERS:
        b += dot(x0 + 70 + i * 75, y, 18, W if y < floor_y else DIM)
    return b


def draw():
    b = chart(100, 390, R, True)
    b += circle(395, 330, 34, R, BOLD, dash=True)
    b += label(395, 445, "must take it", R)
    b += label(300, 834, "need 4,000", R)
    b += chart(580, 680, G, False)
    b += circle(725, 440, 34, G, BOLD)
    b += label(780, 834, "need 2,000 · pick", G)
    b += label(100, 232, "job offers, by pay", MUTE, anchor="start")
    return b
