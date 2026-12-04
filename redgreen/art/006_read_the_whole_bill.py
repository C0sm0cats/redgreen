"""Total cost of ownership: the purchase price is the smallest, most visible part."""
from redgreen.draw import *

TITLE = "Read the whole bill"
CAPTION = "The price is only the first instalment."
THEME = "money"
ALT = ("Two bars. Cheap to buy: a small white price block followed by eight dashed red upkeep blocks. "
       "Cheap to own: a larger white price block followed by two green upkeep blocks; shorter overall.")

LEFT, HEIGHT, STEP, BLOCK = 90, 120, 92, 68


def bar(y, price, upkeep, color, dash):
    b = rect(LEFT, y, price, HEIGHT, W, MID, fill=W)
    for i in range(upkeep):
        b += rect(LEFT + price + 20 + i * STEP, y, BLOCK, HEIGHT, color, MID, dash, None if dash else color)
    return b


def draw():
    b = label(LEFT, 262, "cheap to buy", R, anchor="start")
    b += bar(290, 150, 8, R, True)
    b += label(LEFT, 462, "price", MUTE, anchor="start")
    b += label(LEFT + 170, 462, "upkeep, year after year", MUTE, anchor="start")
    b += label(LEFT, 592, "cheap to own", G, anchor="start")
    b += bar(620, 400, 2, G, False)
    b += label(LEFT, 792, "price", MUTE, anchor="start")
    b += label(LEFT + 420, 792, "upkeep", MUTE, anchor="start")
    return b
