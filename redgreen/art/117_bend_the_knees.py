"""Lift with the legs: a stooped back does all the work a squat shares with the legs."""
from redgreen.draw import *

TITLE = "Bend the knees"
CAPTION = "The box weighed four kilos. The back lifted it alone."
THEME = "health"
ALT = ("Two people lifting the same 4 kg box. Left: legs straight, the back curved over the box in a dashed red arc, "
       "labelled back lifts. Right: knees bent in a squat, the back a straight solid green line, labelled legs lift.")

WT = 14      # limb stroke
HEAD = 36    # head radius


def box(x):
    return rect(x, 740, 100, 90, W, MID) + label(x + 50, 796, "4 kg", MUTE)


def draw():
    b = line(100, 830, 980, 830, MUTE, HAIR)
    # the trap: straight legs, the back does the lifting
    hip, neck = (250, 560), (440, 610)
    b += poly([(232, 830), (242, 700), hip], W, WT) + poly([(268, 830), (258, 700), hip], W, WT)
    b += box(370)
    b += poly([(400, 536), (398, 645), (405, 740)], W, WT)
    b += path(f"M{hip[0]} {hip[1]} Q340 385 {neck[0]} {neck[1]}", R, BOLD + 2, dash=True)
    b += dot(458, 652, HEAD, W)
    b += label(330, 380, "back lifts", R)
    # what works: squat, back straight, the legs lift
    hip, neck = (670, 690), (780, 525)
    b += poly([hip, (790, 720), (700, 830)], W, WT) + poly([hip, (810, 712), (735, 830)], W, WT)
    b += box(840)
    b += poly([(772, 537), (800, 640), (850, 740)], W, WT)
    b += line(*hip, *neck, G, BOLD + 2)
    b += dot(805, 487, HEAD, W)
    b += label(780, 380, "legs lift", G)
    return b
