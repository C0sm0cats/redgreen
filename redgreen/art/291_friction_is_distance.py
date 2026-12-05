"""The habit you keep is the one with the shortest path: distance is friction."""
from redgreen.draw import *

TITLE = "Friction is distance"
CAPTION = "A gym 20 minutes away loses to a mat 2 m away."
THEME = "life"
ALT = ("A house in cross-section beside a street. A dashed red route leaves the door for a gym 20 minutes away. "
       "Inside, next to the sofa, a person stretches on a solid green mat 2 m away, under a tick; the red route has a cross.")

GROUND = 780


def draw():
    b = line(90, GROUND, 990, GROUND, W, MID)
    # The house, door open on the right.
    b += poly([(100, GROUND), (100, 450), (300, 340), (500, 450), (500, 620)], W, MID)
    # Sofa.
    b += rect(125, 700, 130, 80, W, MID)
    b += rect(125, 620, 34, 80, W, MID)
    # The mat, two metres from the sofa.
    b += rect(330, 768, 170, 12, G, MID, fill=G)
    b += fig(415, 768, "stretch", 180)
    b += check(415, 500, 56, G)
    b += dim(259, 745, 326, 745, MUTE, HAIR)
    b += label(292, 712, "2 m", MUTE)
    b += label(415, 838, "mat", G)
    # The gym, down the street.
    b += rect(820, 520, 160, 260, W, MID)
    b += label(900, 580, "gym", MUTE)
    for x in (850, 920):
        b += rect(x, 640, 30, 40, W, HAIR)
    b += arrow(530, 745, 800, 745, R, MID, dash=True)
    b += cross(665, 650, 48)
    b += label(665, 715, "20 min", R)
    return b
