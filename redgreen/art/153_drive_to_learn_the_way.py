"""Routes are learned by the person making the turns."""
from redgreen.draw import *

TITLE = "Drive to learn the way"
CAPTION = "Ten trips as a passenger, and still no idea of the route."
THEME = "learning"
ALT = ("Two copies of the same street map and route. Left: the route in dashed red with a red question mark at each "
       "turn, a seated passenger below. Right: the route in solid green with its three turns numbered, a driver "
       "holding a wheel below.")

TOP, MW, MH = 235, 390, 330
ROUTE = [(0, 330), (0, 220), (195, 220), (195, 110), (390, 110)]


def grid(ox):
    b = ""
    for i in range(5):
        b += line(ox + i * MW / 4 * 1.0, TOP, ox + i * MW / 4, TOP + MH, DIM, HAIR)
    for j in range(4):
        b += line(ox, TOP + j * 110, ox + MW, TOP + j * 110, DIM, HAIR)
    return b


def route(ox, color, dash):
    pts = [(ox + x, TOP + y) for x, y in ROUTE]
    return poly(pts, color, BOLD, dash) + dot(*pts[0], 16, W) + dot(*pts[-1], 16, W)


def seat(x, y):
    return poly([(x - 40, y - 150), (x - 30, y - 50), (x + 40, y - 50)], MUTE, MID)


def draw():
    lx, rx = 95, 595
    b = grid(lx) + grid(rx)
    # The trap: carried along the route.
    b += route(lx, R, True)
    for k, (x, y) in enumerate(ROUTE[1:4], 1):
        dx, dy = (40, -38) if k != 2 else (-40, 46)
        b += label(lx + x + dx, TOP + y + dy, "?", R)
    b += seat(150, 800) + fig(150, 800, "sit", 170, W)
    b += label(250, 772, "passenger ×10", R, anchor="start")
    # What works: making each turn yourself.
    b += route(rx, G, False)
    for k, (x, y) in enumerate(ROUTE[1:4], 1):
        dx, dy = (40, -38) if k != 2 else (-40, 46)
        b += label(rx + x + dx, TOP + y + dy, str(k), G)
    j = joints(650, 800, "sit", 170)
    b += seat(650, 800) + fig(650, 800, "sit", 170, W)
    b += circle(j["hand_front"][0] + 44, j["hand_front"][1] - 8, 32, W, MID)
    b += label(780, 772, "driver ×1", G, anchor="start")
    return b
