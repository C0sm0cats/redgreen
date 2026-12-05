"""Anger decays fast; a reply sent at the peak is written by the peak."""
import math

from redgreen.draw import *

TITLE = "Reply tomorrow"
CAPTION = "Anger has a half-life of about one night."
THEME = "life"
ALT = ("An anger-over-time chart. A white curve spikes at 23:00 and decays towards zero overnight. A red cross "
       "and dashed red line mark a reply sent at the peak; a green tick marks one sent at 09:00, low on the tail.")

AX, BASE, PEAK = 130, 760, 290


def anger(x):
    """The curve: a sharp rise to the peak at x=250, then exponential decay."""
    if x <= PEAK:
        return BASE - 470 * ((x - AX) / (PEAK - AX)) ** 1.6
    return BASE - 30 - 440 * math.exp(-(x - PEAK) / 130)


def draw():
    b = poly([(AX, 230), (AX, BASE), (990, BASE)], MUTE, HAIR)
    b += label(AX + 20, 252, "anger", MUTE, anchor="start", bg=False)
    b += label(990, 808, "time", MUTE, anchor="end", bg=False)
    b += poly([(x, anger(x)) for x in range(AX, 975, 4)], W, BOLD)
    # The trap: send at the peak.
    py = anger(PEAK)
    b += line(PEAK, py + 46, PEAK, BASE - 4, R, MID, dash=True)
    b += cross(PEAK, py - 14, 46, R, BOLD)
    b += label(PEAK + 44, py + 4, "sent at 23:00", R, anchor="start")
    # What works: send the next morning, far down the tail.
    gx = 800
    gy = anger(gx)
    b += dot(gx, gy, 17, G)
    b += check(gx, gy - 80, 64, G, BOLD)
    b += label(gx, gy - 150, "sent at 09:00", G)
    return b
