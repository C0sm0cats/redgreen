"""Memory drops a step under load; a checklist does not."""
from redgreen.draw import *

TITLE = "Lists beat memory"
CAPTION = "Experts forget steps too. They just write them down."
THEME = "craft"
ALT = ("Left: a person juggling five small blocks in an arc overhead; one has slipped out and falls along "
       "a dashed red path to a cross on the ground. Right: a clipboard with five lines, each with a green tick.")

GROUND = 740


def draw():
    # Memory: five things kept in the air, until one is not.
    px, h = 280, 230
    hands = joints(px, GROUND, "cheer", h)
    (ax, ay), (dx, dy) = hands["hand_back"], hands["hand_front"]
    ax, ay, dx, dy = ax, ay - 24, dx, dy - 24                    # the arc starts and ends just above the hands
    (bx, by), (cx, cy) = (ax - 190, ay - 300), (dx + 190, dy - 300)  # control points of the juggling arc

    def on(t):
        u = 1 - t
        return (u ** 3 * ax + 3 * u * u * t * bx + 3 * u * t * t * cx + t ** 3 * dx,
                u ** 3 * ay + 3 * u * u * t * by + 3 * u * t * t * cy + t ** 3 * dy)

    b = line(X0 + 5, GROUND, 570, GROUND, W, MID)
    b += path(f"M{n(ax)} {n(ay)} C{n(bx)} {n(by)} {n(cx)} {n(cy)} {n(dx)} {n(dy)}", MUTE, HAIR)
    b += fig(px, GROUND, "cheer", h, W)
    for t in (0.06, 0.28, 0.5, 0.72):
        x, y = on(t)
        b += rect(x - 17, y - 17, 34, 34, W, MID, fill=W, r=4)
    # The one that slipped.
    sx, sy = on(0.9)
    b += rect(sx - 17, sy - 17, 34, 34, MUTE, HAIR, r=4)
    b += path(f"M{n(sx + 24)} {n(sy + 6)} C{n(sx + 90)} {n(sy + 30)} 520 560 500 {GROUND - 70}", R, MID, dash=True)
    b += cross(500, GROUND - 34, 44, R, BOLD)
    b += label(px, 800, "4 of 5", R)
    # The list.
    lx, ly, lw, lh = 690, 270, 290, 470
    b += rect(lx, ly, lw, lh, W, MID, r=10)
    b += rect(lx + lw / 2 - 50, ly - 20, 100, 40, W, MID, fill=BG, r=8)
    for i in range(5):
        y = ly + 90 + i * 80
        b += check(lx + 60, y, 46, G, MID + 2)
        b += line(lx + 115, y, lx + lw - 40 - (i % 2) * 40, y, W, MID)
    b += label(lx + lw / 2, 800, "5 of 5", G)
    return b
