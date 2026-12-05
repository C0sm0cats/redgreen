"""A backup that has never been restored is a hope, not a backup."""
import math

from redgreen.draw import *

TITLE = "A backup is a restore"
CAPTION = "An unrestored backup is a hope with a file name."
THEME = "engineering"
ALT = ("Left: a sealed box drawn in dashed red, labelled backup and never restored, a dotted question mark inside. "
       "Right: a server and a backup box in a loop: a white arrow down into the box, a solid "
       "green arrow back up into the running server, and a green tick.")


def server(x, y, w=230, units=3, uh=62):
    """A rack of `units` stacked units, each with a status light."""
    s = ""
    for i in range(units):
        top = y + i * (uh + 14)
        s += rect(x, top, w, uh, W, MID, r=8)
        s += dot(x + w - 34, top + uh / 2, 10, W)
        s += line(x + 26, top + uh / 2, x + 96, top + uh / 2, W, MID)
    return s


def question(cx, cy, s=1.0):
    """A question mark built from dots."""
    pts = [(cx + 52 * s * math.sin(math.radians(a)), cy - 60 * s - 52 * s * math.cos(math.radians(a)))
           for a in range(-80, 181, 26)]
    pts += [(cx, cy + 22 * s)]
    return "".join(dot(x, y, 11, R) for x, y in pts) + dot(cx, cy + 86 * s, 14, R)


def draw():
    # The trap: written every night, never opened.
    bx, by, bw, bh = 110, 380, 280, 300
    b = rect(bx, by, bw, bh, R, BOLD, dash=True, r=10)
    b += question(bx + bw / 2, by + bh / 2 - 20, 0.75)
    b += label(bx + bw / 2, by - 30, "backup", R)
    b += label(bx + bw / 2, 800, "never restored", R)
    # What works: out and back in, on a schedule.
    sx, sy = 620, 250
    b += server(sx, sy)
    kx, ky, kw, kh = 645, 620, 180, 110
    b += rect(kx, ky, kw, kh, W, MID, r=10)
    b += label(kx + kw / 2, ky + kh / 2 + 11, "backup", W, bg=False)
    b += arrow(sx - 10, sy + 150, kx - 16, ky + 40, W, MID, bend=50)
    b += arrow(kx + kw + 16, ky + 40, sx + 240, sy + 150, G, BOLD, bend=50)
    b += check(930, 330, 90, G, BOLD)
    b += label(kx + kw / 2, 800, "restored weekly", G)
    return b
