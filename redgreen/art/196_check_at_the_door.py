"""Validate input where it enters; a bad value let in spreads to every room it reaches."""
from redgreen.draw import *

TITLE = "Check at the door"
CAPTION = "Caught at the door: one line. Inside: a week."
THEME = "engineering"
ALT = ("Two floor plans of four rooms. Left: a white dot, the bad value, enters by a dashed "
       "red path and leaves a red cross in three rooms, labelled 1 week. Right: the same dot is stopped "
       "outside by one solid green bar across the doorway, labelled 1 line.")

S, M = 360, 180


def plan(L, T):
    b = line(L, T, L + S, T) + line(L + S, T, L + S, T + S) + line(L, T + S, L + S, T + S)
    b += line(L, T, L, T + 51) + line(L, T + 129, L, T + S)
    b += line(L + M, T, L + M, T + 56) + line(L + M, T + 124, L + M, T + 236) + line(L + M, T + 304, L + M, T + S)
    b += line(L, T + M, L + 56, T + M) + line(L + 124, T + M, L + 236, T + M) + line(L + 304, T + M, L + S, T + M)
    return b


def draw():
    T = 300
    # The trap: let it in, find it later, in three places.
    L = 165
    b = plan(L, T)
    b += poly([(L - 40, T + 90), (L + 270, T + 90), (L + 270, T + 270)], R, MID, dash=True)
    for x, y in ((L + 90, T + 90), (L + 270, T + 90), (L + 270, T + 270)):
        b += cross(x, y, 50, R)
    b += dot(L - 55, T + 90, 18, W)
    b += label(L + M, T + S + 80, "1 week", R)
    # What works: stop it on the threshold.
    L = 615
    b += plan(L, T)
    b += line(L, T + 45, L, T + 135, G, BOLD + 4)
    b += dot(L - 45, T + 90, 18, W)
    b += label(L + M, T + S + 80, "1 line", G)
    b += label(110 - 18, T - 40, "bad value", MUTE, anchor="start")
    return b
