"""Palette, layout constants and drawing primitives. The rules live in STYLE.md.

Every primitive returns an SVG fragment (a string); concatenate fragments to build a drawing.
Coordinates are canvas pixels on the 1080 x 1080 canvas, y pointing down.
"""
import json
import math
import os
from xml.sax.saxutils import escape

# Palette -------------------------------------------------------------------------------
BG = "#000000"    # background, and knockout behind labels
G = "#3ef08a"     # green: what works. Light, so it stays distinct from red in greyscale.
R = "#ff4d3d"     # red: the trap. Darker and orange-leaning for colour-blind contrast.
W = "#ffffff"     # neutral: people, objects, ground, text
MUTE = "#9a9a9a"  # annotations: axes, guides, secondary labels
DIM = "#3d3d3d"   # ghosts and structure that should recede. Never text.
PALETTE = (BG, G, R, W, MUTE, DIM)

# Layout --------------------------------------------------------------------------------
SIZE = 1080
MARGIN = 80
X0, Y0, X1, Y1 = 80, 200, 1000, 850  # the stage: the only area a drawing may touch
CX, CY = (X0 + X1) // 2, (Y0 + Y1) // 2
STAGE_W, STAGE_H = X1 - X0, Y1 - Y0

# Stroke weights ------------------------------------------------------------------------
HAIR = 4   # guides, axes, dimension lines
MID = 7    # structure: ground, objects, secondary lines
BOLD = 11  # the subject: the one or two lines the image is about

# Type ----------------------------------------------------------------------------------
SANS = "Space Grotesk"   # title and caption
MONO = "JetBrains Mono"  # labels, signature
TITLE_SIZE, CAPTION_SIZE, LABEL_SIZE, LABEL_MIN, SIGN_SIZE = 72, 34, 30, 28, 24
TITLE_TRACK, LABEL_TRACK = -1.5, 1.2

THEMES = ("life", "work", "learning", "craft", "teams",
          "engineering", "health", "money", "creativity", "thinking")

_FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
with open(os.path.join(_FONTS, "metrics.json"), encoding="utf-8") as _f:
    _METRICS = json.load(_f)


def n(v):
    """Format a number for SVG: at most one decimal, no trailing zero."""
    return f"{v:.1f}".rstrip("0").rstrip(".")


def text_width(s, size, font=MONO, weight=700, track=0.0):
    """Advance width of `s` in px (kerning ignored). Raises ValueError on a glyph the face does not have."""
    table = _METRICS[f"{font}:{weight}"]
    missing = sorted({c for c in s if c not in table})
    if missing:
        raise ValueError("no glyph in {} {} for {}".format(
            font, weight, ", ".join(f"{c!r} (U+{ord(c):04X})" for c in missing)))
    return sum(table[c] for c in s) * size / 1000 + track * len(s)


# Strokes and shapes --------------------------------------------------------------------
def _stroke(color, w, dash):
    s = f'fill="none" stroke="{color}" stroke-width="{n(w)}" stroke-linecap="round" stroke-linejoin="round"'
    if dash:  # round caps add w to each dash: visible dash 2.6 w, visible gap 1.3 w
        s += f' stroke-dasharray="{n(1.6 * w)} {n(2.3 * w)}"'
    return s


def _paint(color, w, dash, fill):
    s = _stroke(color, w, dash)
    return s.replace('fill="none"', f'fill="{fill}"') if fill else s


def line(x1, y1, x2, y2, color=W, w=MID, dash=False):
    return f'<line x1="{n(x1)}" y1="{n(y1)}" x2="{n(x2)}" y2="{n(y2)}" {_stroke(color, w, dash)}/>'


def poly(points, color=W, w=MID, dash=False, close=False, fill=None):
    """Polyline through `points` [(x, y), ...]; `close=True` makes it a polygon."""
    pts = " ".join(f"{n(x)},{n(y)}" for x, y in points)
    return f'<{"polygon" if close else "polyline"} points="{pts}" {_paint(color, w, dash, fill)}/>'


def path(d, color=W, w=MID, dash=False, fill=None):
    """Raw SVG path data, for curves. Keep it inside the stage."""
    return f'<path d="{d}" {_paint(color, w, dash, fill)}/>'


def rect(x, y, width, height, color=W, w=MID, dash=False, fill=None, r=0):
    return (f'<rect x="{n(x)}" y="{n(y)}" width="{n(width)}" height="{n(height)}" rx="{n(r)}" '
            f'{_paint(color, w, dash, fill)}/>')


def circle(cx, cy, r, color=W, w=MID, dash=False, fill=None):
    return f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" {_paint(color, w, dash, fill)}/>'


def dot(cx, cy, r=12, color=W):
    return f'<circle cx="{n(cx)}" cy="{n(cy)}" r="{n(r)}" fill="{color}"/>'


def arc(cx, cy, r, a0, a1, color=W, w=MID, dash=False):
    """Circular arc from angle a0 to a1, in degrees, clockwise from 12 o'clock."""
    p = lambda a: (cx + r * math.sin(math.radians(a)), cy - r * math.cos(math.radians(a)))
    (x0, y0), (x1, y1) = p(a0), p(a1)
    large, sweep = int(abs(a1 - a0) > 180), int(a1 > a0)
    return path(f"M{n(x0)} {n(y0)} A{n(r)} {n(r)} 0 {large} {sweep} {n(x1)} {n(y1)}", color, w, dash)


def arrow(x1, y1, x2, y2, color=W, w=MID, dash=False, bend=0):
    """Arrow from (x1, y1) to (x2, y2). `bend` bows it sideways by that many px (sign = side)."""
    mx, my = (x1 + x2) / 2, (y1 + y2) / 2
    length = math.hypot(x2 - x1, y2 - y1) or 1
    qx, qy = mx - (y2 - y1) / length * 2 * bend, my + (x2 - x1) / length * 2 * bend
    a = math.atan2(y2 - qy, x2 - qx)
    h = 2.8 * w + 6
    head = [(x2 - h * math.cos(a + s * 0.5), y2 - h * math.sin(a + s * 0.5)) for s in (-1, 1)]
    shaft = f"M{n(x1)} {n(y1)} Q{n(qx)} {n(qy)} {n(x2)} {n(y2)}" if bend else f"M{n(x1)} {n(y1)} L{n(x2)} {n(y2)}"
    return path(shaft, color, w, dash) + poly([head[0], (x2, y2), head[1]], color, w)


def check(cx, cy, size=60, color=G, w=BOLD, dash=False):
    """A tick centred on (cx, cy), `size` px wide."""
    s = size / 2
    return poly([(cx - s, cy), (cx - s * 0.3, cy + s * 0.7), (cx + s, cy - s * 0.7)], color, w, dash)


def cross(cx, cy, size=60, color=R, w=BOLD):
    """An X centred on (cx, cy), `size` px wide."""
    s = size / 2
    return line(cx - s, cy - s, cx + s, cy + s, color, w) + line(cx - s, cy + s, cx + s, cy - s, color, w)


def flag(x, y, h=110, color=W, dash=False):
    """A flag planted at (x, y), flying right: white pole and solid pennant, or all dashed outline."""
    pennant = [(x, y - h), (x + h * 0.5, y - h * 0.8), (x, y - h * 0.6)]
    if dash:
        return line(x, y, x, y - h, color, MID, True) + poly(pennant, color, MID, True, close=True)
    return line(x, y, x, y - h, W, MID) + poly(pennant, color, MID, close=True, fill=color)


def dim(x1, y1, x2, y2, color=MUTE, w=HAIR, tick=14, dash=False):
    """A dimension line with end ticks, to measure a distance or a duration."""
    length = math.hypot(x2 - x1, y2 - y1) or 1
    px, py = -(y2 - y1) / length * tick, (x2 - x1) / length * tick
    return (line(x1, y1, x2, y2, color, w, dash)
            + line(x1 - px, y1 - py, x1 + px, y1 + py, color, w) + line(x2 - px, y2 - py, x2 + px, y2 + py, color, w))


def group(body, dx=0, dy=0, rotate=0, scale=1):
    """Move, rotate (degrees, about the new origin) and scale a fragment. Do not put labels inside."""
    return f'<g transform="translate({n(dx)} {n(dy)}) rotate({n(rotate)}) scale({scale})">{body}</g>'


# Text ----------------------------------------------------------------------------------
def _text(x, y, s, size, color, anchor, font, weight, track):
    return (f'<text x="{n(x)}" y="{n(y)}" font-family="{font}" font-weight="{weight}" font-size="{n(size)}" '
            f'letter-spacing="{n(track)}" fill="{color}" text-anchor="{anchor}">{escape(s)}</text>')


def label(x, y, s, color=W, size=LABEL_SIZE, anchor="middle", bg=True):
    """An uppercase mono label. (x, y) is the baseline at the start/middle/end of the text.

    Cap height is 0.73 x size. `bg=True` knocks a black box out behind the text so that
    lines passing underneath never strike through it. Grey labels are set lighter.
    """
    s = s.upper()
    weight = 500 if color == MUTE else 700
    out = ""
    if bg:
        width = text_width(s, size, MONO, weight, LABEL_TRACK) - LABEL_TRACK
        left = x - {"start": 0, "middle": width / 2, "end": width}[anchor]
        out = (f'<rect x="{n(left - 8)}" y="{n(y - 0.73 * size - 8)}" width="{n(width + 16)}" '
               f'height="{n(0.73 * size + 16)}" fill="{BG}"/>')
    return out + _text(x, y, s, size, color, anchor, MONO, weight, LABEL_TRACK)


# Figures -------------------------------------------------------------------------------
# Poses in units of figure height, feet on (0, 0), y up is negative, facing right.
# hip, neck: torso ends. arms / legs: ((joint, end), (joint, end)), back limb first.
# Raised arms bow outwards: a limb never crosses the head (radius 0.105, centred above the neck).
def _pose(arms, legs, hip=(0, -.40), neck=(0, -.75), head=None):
    return dict(arms=arms, legs=legs, hip=hip, neck=neck, head=head)


_LEGS = (((-.04, -.20), (-.08, 0)), ((.04, -.20), (.08, 0)))
_STRIDE = (((-.05, -.20), (-.16, 0)), ((.09, -.21), (.14, 0)))
_ARM_B, _ARM_F = ((-.07, -.56), (-.10, -.41)), ((.07, -.56), (.10, -.41))
POSES = {
    "stand": _pose((_ARM_B, _ARM_F), _LEGS),
    "walk": _pose((((-.07, -.57), (-.14, -.44)), ((.08, -.58), (.16, -.47))), _STRIDE, neck=(.02, -.75)),
    "run": _pose((((-.04, -.57), (-.17, -.55)), ((.20, -.60), (.27, -.73))),
                 (((-.08, -.22), (-.26, -.14)), ((.17, -.29), (.15, -.06))), neck=(.11, -.73)),
    "cheer": _pose((((-.15, -.80), (-.27, -.97)), ((.15, -.80), (.27, -.97))), _LEGS),
    "reach": _pose((_ARM_B, ((.13, -.80), (.25, -.93))), _LEGS),
    "point": _pose((_ARM_B, ((.15, -.70), (.31, -.70))), _LEGS),
    "push": _pose((((.20, -.57), (.36, -.55)), ((.22, -.64), (.36, -.64))),
                  (((-.10, -.20), (-.25, 0)), ((.10, -.22), (.06, 0))), neck=(.13, -.72)),
    "carry": _pose((((.04, -.54), (.20, -.50)), ((.06, -.56), (.20, -.54))), _STRIDE),
    "sit": _pose((((.04, -.44), (.14, -.33)), ((.07, -.45), (.19, -.33))),
                 (((.17, -.29), (.15, 0)), ((.21, -.29), (.24, 0))), hip=(0, -.29), neck=(0, -.64)),
    "slump": _pose((((.06, -.56), (.07, -.40)), ((.11, -.57), (.13, -.41))), _LEGS,
                   neck=(.06, -.72), head=(.14, -.83)),
    "hang": _pose((((-.17, -.80), (-.15, -1.08)), ((.17, -.80), (.15, -1.08))),
                  (((-.03, -.20), (-.05, 0)), ((.03, -.20), (.05, 0)))),
    "climb": _pose((((.12, -.60), (.21, -.70)), ((.15, -.83), (.21, -1.01))),
                   (((-.03, -.20), (-.06, 0)), ((.16, -.36), (.16, -.16)))),
    "think": _pose((((-.03, -.55), (.11, -.57)), ((.14, -.58), (.11, -.75))), _LEGS),
    "stretch": _pose((((-.19, -.87), (-.06, -1.14)), ((.19, -.87), (.06, -1.14))), _LEGS),
}
_HEAD_R = 0.105


def joints(x, y, pose="stand", h=180, flip=False):
    """Absolute positions of a figure's points, to attach ropes, loads or labels.

    Keys: head, neck, hip, hand_back, hand_front, elbow_back, elbow_front,
    foot_back, foot_front, knee_back, knee_front, top (highest point of the head).
    """
    p = POSES[pose]
    s = -1 if flip else 1
    at = lambda u: (x + s * u[0] * h, y + u[1] * h)
    (hx, hy), (nx, ny) = p["hip"], p["neck"]
    if p["head"]:
        head = p["head"]
    else:
        length = math.hypot(nx - hx, ny - hy)
        k = (0.03 + _HEAD_R) / length
        head = (nx + (nx - hx) * k, ny + (ny - hy) * k)
    out = {"hip": at(p["hip"]), "neck": at(p["neck"]), "head": at(head), "top": at((head[0], head[1] - _HEAD_R))}
    for limb, part, end in (("arms", "elbow", "hand"), ("legs", "knee", "foot")):
        for side, (joint, tip) in zip(("back", "front"), p[limb]):
            out[f"{part}_{side}"], out[f"{end}_{side}"] = at(joint), at(tip)
    return out


def fig(x, y, pose="stand", h=180, color=W, flip=False):
    """A person, `h` px tall when standing, feet on (x, y), facing right (`flip=True`: left).

    Poses: see POSES. Solid head, jointed limbs, stroke = h / 20.
    """
    j = joints(x, y, pose, h, flip)
    nx, ny = j["neck"]
    hx, hy = j["hip"]
    shoulder = (nx + (hx - nx) * 0.10, ny + (hy - ny) * 0.10)
    w = h / 20
    out = poly([j["hip"], j["neck"]], color, w)
    for side in ("back", "front"):
        out += poly([shoulder, j[f"elbow_{side}"], j[f"hand_{side}"]], color, w)
        out += poly([j["hip"], j[f"knee_{side}"], j[f"foot_{side}"]], color, w)
    return out + dot(*j["head"], _HEAD_R * h, color)


# Frame ---------------------------------------------------------------------------------
TITLE_Y, CAPTION_Y, SIGN_Y = 142, 922, 1000


def frame(body, title, caption, number, theme):
    """Wrap a drawing in the standard frame: title, caption, signature, number and theme."""
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" viewBox="0 0 {SIZE} {SIZE}">
<rect width="{SIZE}" height="{SIZE}" fill="{BG}"/>
{_text(MARGIN - 3, TITLE_Y, title, TITLE_SIZE, W, "start", SANS, 700, TITLE_TRACK)}
<g id="drawing">{body}</g>
{_text(MARGIN, CAPTION_Y, caption, CAPTION_SIZE, W, "start", SANS, 500, 0)}
<text x="{MARGIN}" y="{SIGN_Y}" font-family="{MONO}" font-weight="700" font-size="{SIGN_SIZE}"><tspan fill="{R}">red</tspan><tspan fill="{G}">green</tspan></text>
{_text(SIZE - MARGIN, SIGN_Y, f"{number:03d} / {theme.upper()}", SIGN_SIZE, MUTE, "end", MONO, 500, LABEL_TRACK)}
</svg>'''
