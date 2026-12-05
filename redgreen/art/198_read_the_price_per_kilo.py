"""The bigger pack is not always the cheaper one: the unit price says which is."""
from redgreen.draw import *

TITLE = "Read the price per kilo"
CAPTION = "The family pack was 12% more per kilo."
THEME = "money"
ALT = ("A shelf with two boxes. A big dashed red box marked family, 2 kg, with a red shelf tag of 4.70 / kg. "
       "A small solid green box marked regular, 500 g, with a green shelf tag of 4.20 / kg.")


def draw():
    shelf = 720
    b = line(110, shelf, 970, shelf, W, BOLD)
    b += line(140, shelf, 140, 840, W, MID) + line(940, shelf, 940, 840, W, MID)
    # The trap: the big box looks like the deal.
    b += rect(150, 250, 360, shelf - 250 - 14, R, BOLD, dash=True, r=6)
    b += label(330, 470, "family · 2 kg", MUTE)
    b += label(330, 790, "4.70 / kg", R, size=40)
    # What works: the small one is cheaper by the kilo.
    b += rect(600, 470, 340, shelf - 470 - 14, G, BOLD, r=6)
    b += label(770, 600, "regular · 500 g", MUTE)
    b += label(770, 790, "4.20 / kg", G, size=40)
    return b
