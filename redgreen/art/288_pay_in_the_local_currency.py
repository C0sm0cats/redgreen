"""The card terminal abroad offers your home currency as a favour; the conversion is priced in."""
from redgreen.draw import *

TITLE = "Pay in the local currency"
CAPTION = "Paying in your home currency abroad adds about 5%."
THEME = "money"
ALT = ("A card terminal whose screen shows 100.00, with two buttons. The left one, dashed red, is labelled home: 105, "
       "with a cross. The right one, solid green, is labelled local: 100, with a tick. A small white keypad below.")


def draw():
    b = rect(360, 230, 360, 570, W, MID, r=20)
    b += rect(400, 270, 280, 150, W, HAIR)
    b += label(540, 356, "100.00", MUTE)
    # The trap: the friendly offer to charge you in your own currency.
    b += rect(400, 470, 125, 120, R, MID, dash=True, r=10)
    b += line(350, 530, 392, 530, R, HAIR, dash=True)
    b += label(340, 541, "home: 105", R, anchor="end")
    b += cross(255, 640, 48)
    # What works: pay what the till says, let the card convert.
    b += rect(555, 470, 125, 120, G, MID, fill=G, r=10)
    b += line(688, 530, 730, 530, G, HAIR)
    b += label(740, 541, "local: 100", G, anchor="start")
    b += check(835, 640, 56, G)
    for i in range(3):
        for j in range(2):
            b += rect(410 + i * 90, 640 + j * 70, 60, 44, W, HAIR, r=6)
    return b
