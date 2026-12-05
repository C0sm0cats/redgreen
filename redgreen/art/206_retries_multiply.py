"""Retries at every layer multiply into a storm against the one thing that is already struggling."""
from redgreen.draw import *

TITLE = "Retries multiply"
CAPTION = "Three retries at three layers is 27 calls."
THEME = "engineering"
ALT = ("Top: one request branches into 3, then 9 nodes, and 27 dashed red lines hammer a server box "
       "crossed out in red. Bottom: one layer sends three solid green arrows into the same server, which holds with a tick.")


def server(x, y, w=110, h=140):
    b = rect(x, y, w, h, W, MID)
    for i in range(1, 3):
        b += line(x + 20, y + i * h / 3, x + w - 20, y + i * h / 3, W, MID)
    return b


def draw():
    b = ""
    sx, sy = 820, 300
    # Three layers, three tries each.
    c = 390
    lv1 = [(120, c)]
    lv2 = [(300, c - 110 + 110 * i) for i in range(3)]
    lv3 = [(480, c - 160 + 40 * i) for i in range(9)]
    for (x0, y0) in lv2:
        b += line(lv1[0][0], lv1[0][1], x0, y0, MUTE, HAIR)
    for i, (x0, y0) in enumerate(lv3):
        px, py = lv2[i // 3]
        b += line(px, py, x0, y0, MUTE, HAIR)
    for i, (x0, y0) in enumerate(lv3):
        for k in range(3):
            b += line(x0, y0, sx - 6, sy + 22 + (i * 3 + k) * 3.6, R, HAIR, dash=True)
    for x0, y0 in lv1 + lv2 + lv3:
        b += dot(x0, y0, 12)
    b += server(sx, sy)
    b += cross(sx + 55, sy - 50, 60, R)
    b += label(680, 560, "27 calls", R)
    # One layer retries.
    y2 = 720
    b += dot(120, y2, 12)
    for bend in (-60, 0, 60):
        b += arrow(140, y2, sx - 12, y2, G, MID, bend=bend)
    b += server(sx, y2 - 70)
    b += check(sx + 55, y2 + 105, 60, G)
    b += label(480, y2 + 105, "3 calls", G)
    return b
