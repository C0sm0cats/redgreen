"""Early reviews redirect work cheaply; late reviews can only send it back."""
from redgreen.draw import *

TITLE = "Show it at ten percent"
CAPTION = "At 10% a review steers. At 100% it argues."
THEME = "teams"
ALT = ("Two paths leave the same start. A solid green path gets a review dot at 10% and bends gently up to a flag. "
       "A dashed red path runs straight to 100%, meets its review there and makes a huge U-turn back towards the start.")


def draw():
    sx, sy = 130, 560
    b = ""
    # Red: straight to 100%, review, back to the start.
    b += line(214, sy, 880, sy, R, BOLD, dash=True)
    b += path(f"M880 {sy} C990 {sy} 990 770 880 770 L230 770", R, BOLD, dash=True)
    b += arrow(260, 770, 214, 770, R, BOLD)
    b += dot(880, sy, 20, W)
    b += label(880, sy - 44, "review at 100%", R, anchor="end")
    # Green: review at 10%, small turn, straight to the flag.
    b += line(sx, sy, 210, sy, W, BOLD)
    b += path(f"M210 {sy} C300 {sy} 330 330 440 330 L840 330", G, BOLD)
    b += flag(870, 330, 110, G)
    b += dot(210, sy, 20, W)
    b += label(360, 330, "review at 10%", G, anchor="end")
    b += dot(sx, sy, 14, W)
    b += label(sx, sy + 70, "start", MUTE, anchor="start")
    return b
