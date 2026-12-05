"""Colleagues who have eaten together read a blunt message as busy, not hostile."""
from redgreen.draw import *

TITLE = "Eat lunch together"
CAPTION = "People who have shared a table forgive a blunt email."
THEME = "teams"
ALT = ("Top: two seated figures at separate desks far apart, never met, pass an envelope along a dashed red "
       "jagged line, labelled read as rude. Bottom: the same two at one table, lunch on friday, pass "
       "the same envelope under a solid green arc, labelled read as busy.")


def seated(x, y, flip, h=190):
    """A figure on a chair at a desk edge; returns the figure, its chair and its desk."""
    s = -1 if flip else 1
    j = joints(x, y, "sit", h, flip)
    hip = j["hip"]
    b = fig(x, y, "sit", h, W, flip)
    b += line(hip[0] - s * 40, hip[1] + 8, hip[0] + s * 20, hip[1] + 8, W, MID)
    b += line(hip[0] - s * 40, hip[1] - 70, hip[0] - s * 40, y, W, MID)
    return b, j


def envelope(cx, cy, w=70, h=46):
    x, y = cx - w / 2, cy - h / 2
    return rect(x, y, w, h, W, MID, fill=BG) + poly([(x, y), (cx, cy + 4), (x + w, y)], W, MID)


def draw():
    # The trap: strangers at two desks, the message arrives jagged.
    y = 480
    b = ""
    for x, flip in ((130, False), (950, True)):
        f, j = seated(x, y, flip)
        s = -1 if flip else 1
        hand = j["hand_front"]
        b += f + line(hand[0] - s * 10, hand[1] + 4, hand[0] + s * 90, hand[1] + 4, W, MID)
        b += line(hand[0] + s * 70, hand[1] + 4, hand[0] + s * 70, y, W, MID)
        b += rect(min(hand[0] + s * 30, hand[0] + s * 85), hand[1] - 70, 55, 45, W, MID, r=4)
        b += line(hand[0] + s * 57, hand[1] - 25, hand[0] + s * 57, hand[1] + 4, W, MID)
    zig = [(300 + 40 * i, 340 + (28 if i % 2 else -28)) for i in range(13)]
    b += poly(zig, R, MID, dash=True)
    b += envelope(CX, 340)
    b += label(CX, 250, "read as rude", R)
    b += label(CX, 422, "never met", MUTE)
    # What works: the same two, one table, the same message.
    y = 780
    for x, flip in ((330, False), (750, True)):
        f, j = seated(x, y, flip)
        b += f
    b += line(400, 720, 680, 720, W, MID) + line(540, 720, 540, y, W, MID)
    b += line(445, 712, 505, 712, W, MID) + line(575, 712, 635, 712, W, MID)
    b += path("M400 605 Q540 505 680 605", G, BOLD)
    b += envelope(CX, 605)
    b += label(CX, 498, "read as busy", G)
    b += label(CX, 838, "lunch on friday", MUTE)
    return b
