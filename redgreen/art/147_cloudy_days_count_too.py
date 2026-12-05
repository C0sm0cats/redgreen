"""Sun protection follows the UV index, not the look of the sky."""
import math
from redgreen.draw import *

TITLE = "Cloudy days count too"
CAPTION = "Most of the UV still gets through a thin cloud."
THEME = "health"
ALT = ("A week of seven days: two suns and five clouds, a grey UV arrow under each. Below, a row of sunscreen tubes: white under "
       "the two suns, dashed red outlines under the clouds. A second row: a solid green tube under every day.")

DAYS = "SCSCCCC"  # sun or cloud, Monday to Sunday
STEP, LEFT = 128, 142


def sun(x, y):
    b = dot(x, y, 24, W)
    for k in range(8):
        a = math.radians(k * 45)
        b += line(x + 35 * math.cos(a), y + 35 * math.sin(a), x + 47 * math.cos(a), y + 47 * math.sin(a), W, MID)
    return b


def cloud(x, y):
    return group(_cloud(0, 0), x, y, scale=0.78)


def _cloud(x, y):
    return path(f"M{x - 52} {y + 24} C{x - 72} {y + 24} {x - 66} {y - 8} {x - 42} {y - 6} "
                f"C{x - 40} {y - 40} {x + 4} {y - 46} {x + 14} {y - 20} "
                f"C{x + 30} {y - 34} {x + 58} {y - 20} {x + 50} {y + 2} "
                f"C{x + 70} {y + 4} {x + 70} {y + 24} {x + 50} {y + 24} Z", W, MID)


def tube(x, y, color, dash=False, fill=None):
    """A sunscreen tube standing on its cap: body above, cap of 24 x 14 at the bottom (y is the cap's foot)."""
    return (rect(x - 30, y - 82, 60, 66, color, MID, dash, fill=fill, r=10)
            + rect(x - 12, y - 14, 24, 14, color, MID, fill=fill or BG, r=2))


def draw():
    b = ""
    for i, d in enumerate(DAYS):
        x = LEFT + i * STEP
        b += sun(x, 280) if d == "S" else cloud(x, 284)
        b += arrow(x, 345, x, 395, MUTE, HAIR)
        # The trap: cream only when it looks sunny.
        b += tube(x, 524, W, fill=W) if d == "S" else tube(x, 524, R, True)
        # What works: every day, whatever the sky.
        b += tube(x, 724, G, fill=G)
    b += label(985, 380, "uv", MUTE, anchor="end")
    b += label(LEFT - 34, 580, "sunscreen 2 of 7 days", R, anchor="start")
    b += label(LEFT - 34, 780, "sunscreen 7 of 7 days", G, anchor="start")
    return b
