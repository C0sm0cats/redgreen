"""Two seconds of preparation prevent the failure that costs the whole piece."""
from redgreen.draw import *

TITLE = "Drill the pilot hole"
CAPTION = "Two seconds with a drill bit, or a split board."
THEME = "craft"
ALT = ("Two close-ups of a board end with a large screw driven in. Left: a dashed red crack runs along the grain "
       "from the screw tip out through the board end. Right: the screw sits in a green pilot hole, with a tick.")

TOP, BOT, BW = 360, 680, 400


def board(x0):
    b = rect(x0, TOP, BW, BOT - TOP, W, MID)
    return b + "".join(line(x0 + 30 + k * 60, TOP + (BOT - TOP) * f, x0 + BW - 30 - k * 40, TOP + (BOT - TOP) * f,
                            DIM, HAIR) for k, f in enumerate((.3, .7)))


def screw(sx, depth=220):
    b = poly([(sx - 60, TOP - 32), (sx + 60, TOP - 32), (sx + 18, TOP), (sx - 18, TOP)], W, MID, close=True, fill=W)
    zig = [(sx + (16 if i % 2 else -16), TOP + i * 20) for i in range(depth // 20)]
    return b + poly(zig + [(sx, TOP + depth)], W, MID)


def draw():
    # the trap: screw driven straight in
    lx = 95
    sx = lx + BW / 3
    b = board(lx)
    c = TOP + 150
    b += path(f"M{lx} {c - 14} L{sx - 70} {c + 6} L{sx} {c - 4} L{sx + 100} {c + 12} L{sx + 200} {c}",
              R, BOLD, dash=True)
    b += screw(sx)
    b += label(295, 760, "no hole · split", R)
    # what works: a pilot hole first
    rx = 585
    sx = rx + BW / 3
    b += board(rx)
    b += rect(sx - 22, TOP, 44, 230, G, MID, fill=BG)
    b += screw(sx)
    b += check(900, 290, 60)
    b += label(785, 760, "pilot hole · 2 s", G)
    return b
