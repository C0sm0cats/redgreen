"""A bit one size too small turns a cross slot into a round hole in a few turns."""
from redgreen.draw import *

TITLE = "Use the right bit"
CAPTION = "The wrong bit strips a screw in four turns."
THEME = "craft"
ALT = ("Two large screw heads with cross slots. Left: the centre is chewed into a dashed red ring with a "
       "small bit in it, labelled PH1 bit. Right: the slot is filled exactly by a solid green bit, "
       "labelled PH2 bit.")


def slot(cx, cy, arm=120, half=22):
    pts = [(cx - half, cy - arm), (cx + half, cy - arm), (cx + half, cy - half), (cx + arm, cy - half),
           (cx + arm, cy + half), (cx + half, cy + half), (cx + half, cy + arm), (cx - half, cy + arm),
           (cx - half, cy + half), (cx - arm, cy + half), (cx - arm, cy - half), (cx - half, cy - half)]
    return pts


def draw():
    cy = 480
    # The trap: a bit too small spins and rounds the slot out.
    b = circle(310, cy, 210, W, MID)
    b += poly(slot(310, cy), W, MID, close=True)
    b += circle(310, cy, 64, R, BOLD, dash=True, fill=BG)
    b += poly(slot(310, cy, 34, 9), R, HAIR, close=True, fill=R)
    b += label(310, 760, "PH1 bit", R)
    b += label(310, 810, "4 turns", MUTE)
    # What works: the bit that fills the slot.
    b += circle(770, cy, 210, W, MID)
    b += poly(slot(770, cy), W, MID, close=True)
    b += poly(slot(770, cy, 108, 13), G, MID, close=True, fill=G)
    b += label(770, 760, "PH2 bit", G)
    return b
