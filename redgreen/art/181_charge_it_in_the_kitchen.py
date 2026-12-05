"""A phone that charges beside the bed is the last thing you see at night and the first in the morning."""
from redgreen.draw import *

TITLE = "Charge it in the kitchen"
CAPTION = "A phone by the bed is the last and first thing you see."
THEME = "life"
ALT = ("Floor plan of a bedroom and a kitchen. On the nightstand by the pillow, a dashed red phone outline "
       "with a dashed red line to the pillow, labelled 0:40 in bed. A green arrow moves the phone "
       "to a solid green phone on the kitchen counter.")


def phone(x, y, color, dash=False, fill=None):
    return rect(x - 30, y - 50, 60, 100, color, MID, dash=dash, fill=fill, r=12)


def draw():
    # Walls: bedroom on the left, kitchen on the right, a doorway between them.
    b = rect(100, 230, 880, 590, W, MID)
    b += line(560, 230, 560, 470, W, MID) + line(560, 590, 560, 820, W, MID)
    b += label(330, 790, "bedroom", MUTE) + label(700, 790, "kitchen", MUTE)
    # Bed with its pillow, nightstand beside the pillow.
    b += rect(130, 270, 280, 420, W, MID, r=10)
    b += rect(160, 295, 220, 75, W, MID, r=14)
    b += rect(430, 270, 100, 110, W, MID)
    # The trap: the phone on the nightstand, facing the pillow.
    b += phone(480, 325, R, dash=True)
    b += line(440, 333, 392, 333, R, MID, dash=True)
    b += label(270, 450, "0:40 in bed", R)
    # What works: it charges on the counter in the next room.
    b += rect(850, 260, 110, 520, W, MID)
    b += phone(905, 530, G, fill=G)
    b += arrow(480, 410, 840, 530, G, MID, bend=-40)
    b += label(700, 640, "charging", G)
    return b
