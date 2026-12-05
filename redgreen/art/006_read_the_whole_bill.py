"""Total cost of ownership: the purchase price is the smallest, most visible part."""
from redgreen.draw import *

TITLE = "Read the whole bill"
CAPTION = "The price is only the first instalment."
THEME = "money"
ALT = ("Two bars. Cheap to buy: a small white price block followed by eight dashed red upkeep blocks. "
       "Cheap to own: a larger white price block followed by eight thin green upkeep blocks; shorter overall.")

LEFT, HEIGHT, STEP, BLOCK = 90, 120, 92, 68


def bar(y, price, upkeep, color, dash, block=BLOCK, step=STEP):
    b = rect(LEFT, y, price, HEIGHT, W, MID, fill=W)
    for i in range(upkeep):
        b += rect(LEFT + price + 20 + i * step, y, block, HEIGHT, color, MID, dash, None if dash else color)
    return b


def draw():
    b = label(LEFT, 262, "cheap to buy", R, anchor="start")
    b += bar(290, 150, 8, R, True)
    b += label(LEFT, 462, "price", MUTE, anchor="start")
    b += label(LEFT + 170, 462, "upkeep, year after year", MUTE, anchor="start")
    b += label(LEFT, 592, "cheap to own", G, anchor="start")
    b += bar(620, 400, 8, G, False, 18, 32)
    b += dim(772, 680, 972, 680, G, MID)
    b += label(872, 792, "saved", G)
    return b
