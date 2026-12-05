"""A call without a timeout turns one slow server into a stuck client."""
from redgreen.draw import *

TITLE = "Every wait needs a limit"
CAPTION = "A call with no timeout waits forever, politely."
THEME = "engineering"
ALT = ("A client box on the left and a server box on the right. A dashed red call runs to the server under "
       "three hourglasses. A solid green call stops at a bar after 5 s and loops back to the client as a retry, with a tick.")


def hourglass(x, y):
    return (poly([(x - 30, y - 44), (x + 30, y - 44), (x - 30, y + 44), (x + 30, y + 44)], W, MID, close=True))


def draw():
    b = rect(100, 300, 170, 400, W, MID)
    b += label(185, 510, "client", MUTE)
    b += rect(830, 300, 150, 400, W, MID)
    b += label(905, 510, "server", MUTE)
    # Red: no timeout, the client waits on a server that never answers.
    y = 380
    b += line(270, y, 830, y, R, BOLD, dash=True)
    for x in (420, 550, 680):
        b += hourglass(x, y - 76)
    b += label(550, 236, "no timeout", R)
    # Green: give up at five seconds, then retry.
    y = 620
    stop = 600
    b += line(270, y, stop, y, G, BOLD)
    b += line(stop, y - 40, stop, y + 40, G, BOLD)
    b += arrow(stop, y + 40, 300, y + 40, G, MID, bend=-60)
    b += label(450, 790, "5 s, then retry", G)
    b += check(660, 778, 50, G, BOLD)
    return b
