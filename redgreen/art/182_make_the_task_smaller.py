"""A vague task waits forever; its smallest next step gets done today."""
from redgreen.draw import *

TITLE = "Make the task smaller"
CAPTION = "‘Fix the car’ waits months. ‘Ring the garage’ won’t."
THEME = "work"
ALT = ("A board with two columns, to do and done. In to do, a large dashed red card reads fix the car, "
       "added 3 months ago. In done, a small solid green card reads ring garage, with a green tick.")


def draw():
    b = line(580, 230, 580, 830, MUTE, HAIR)
    b += label(325, 250, "to do", MUTE) + label(790, 250, "done", MUTE)
    # The trap: one big vague card that never moves.
    b += rect(110, 300, 430, 470, R, BOLD, dash=True, r=10)
    b += label(325, 520, "fix the car", R)
    b += label(325, 575, "3 months old", MUTE)
    # What works: the first small step, already done.
    b += rect(640, 300, 300, 110, G, BOLD, r=10)
    b += label(790, 366, "ring garage", G)
    b += check(790, 560, 150, G)
    b += label(790, 720, "today", MUTE)
    return b
