# Style

The spec every illustration follows. `./build.py --check` enforces the parts marked ✔;
the rest is judged by eye against the reference set, `redgreen/art/001` to `010`.

## The idea

One image, one lesson, two outcomes: **red is the trap, green is what works.**
The drawing must make the point before the caption is read. If it needs a paragraph, it is not a drawing yet.

## Canvas

All values are pixels on a 1080 × 1080 canvas (`redgreen/draw.py` holds them as constants).

| Zone | Position | Content |
| --- | --- | --- |
| Margin | 80 on every side | nothing |
| Title | baseline y 142, left edge x 80 | Space Grotesk Bold 72, tracking −1.5, white |
| **Stage** | x 80–1000, y 200–850 (920 × 650) | the drawing, and nothing but the drawing |
| Caption | baseline y 922, left edge x 80 | Space Grotesk Medium 34, white |
| Signature | baseline y 1000 | `redgreen` left, `NNN / THEME` right, JetBrains Mono 24 |

- The frame (title, caption, signature) is drawn by `frame()`. An illustration only returns the stage content.
- ✔ Nothing may paint outside the stage, stroke caps included.
- ✔ The drawing spans at least 60% of the stage width and 45% of its height (552 × 292). Aim for 80%+.
  It must still read as a 300 px thumbnail.
- Compose on the whole stage. Left-align or centre; keep 40 px between unrelated elements.

## Colour

| Constant | Hex | Meaning | Shape cue |
| --- | --- | --- | --- |
| `G` | `#3ef08a` | what works: the path, the result, the choice to make | solid stroke or solid fill, tick |
| `R` | `#ff4d3d` | the trap: the failure, the cost, the illusion | **dashed** stroke, cross |
| `W` | `#ffffff` | neutral: people, objects, ground, the shared starting point | solid |
| `MUTE` | `#9a9a9a` | annotation: axes, units, guides, secondary labels | thin |
| `DIM` | `#3d3d3d` | ghosts: what is absent or behind. Never text | thin |
| `BG` | `#000000` | background | |

- ✔ No other colour, no opacity, no gradient, no filter.
- ✔ Every image takes a side: it uses green, red, or (almost always) both.
- Red and green are never decoration. If an element is neither the trap nor the answer, it is white or grey.
- About 8% of men cannot tell red from green, so colour never carries meaning alone:
  1. the two differ in brightness (they stay apart in greyscale);
  2. red lines, outlines and paths are dashed (`dash=True`), green ones solid. Red figures, crosses and
     small marks stay solid;
  3. each red or green element is named by a label in the same colour, or by a tick / cross.
- One red idea and one green idea per image. Two reds that mean different things is one image too many.

## Line

| Constant | Width | Use |
| --- | --- | --- |
| `BOLD` | 11 | the subject: the one or two lines the image is about |
| `MID` | 7 | structure: ground, objects, arrows, secondary lines |
| `HAIR` | 4 | guides: axes, dimension lines, ghosts |

- ✔ No stroke thinner than 4. Round caps and joins everywhere (the primitives do it).
- Geometry only: lines, polygons, circles, arcs, simple curves. No textures, no shading, no perspective tricks.
- Leave air: fewer, heavier marks beat many thin ones.

## People

`fig(x, y, pose, h, color, flip)`: solid round head, jointed limbs, stroke = h / 20, feet on (x, y).

- Height 150–250. Smaller only for crowds (never under 90).
- People are white. A figure is red or green only when the person *is* the trap or the answer.
- Poses: `stand walk run cheer reach point push carry sit slump hang climb think stretch`.
  Use `joints()` to find a hand or a foot and attach things to it. Need a new pose? Compose it in your
  own file from `poly()` and `dot()`; do not edit `draw.py`.

## Labels

`label(x, y, text, color)`: JetBrains Mono, upper case (forced), 30 px, on a black knockout box.

- ✔ 28 px minimum, 24 characters maximum, at most 8 per image, none overlapping, none inside a `group()`.
- ✔ Only characters the vendored face has (`fonts/metrics.json` lists them). Write a real minus, `−3`, not a hyphen.
- Coloured labels are bold; `MUTE` labels are medium weight. Use `MUTE` for units, axes and asides.
- A label names a thing. It is not a sentence and it does not repeat the caption.
- Prefer numbers to adjectives: `8 PEOPLE · 28 LINES`, not `TOO MANY PEOPLE`.

## Words

The title and the caption are half of the work. Write them before drawing.

- ✔ **Title**: 3–26 characters, one line, sentence case, no final punctuation (a question mark is allowed).
  It names the idea in the reader's words: *Worse, then better*, not *The learning curve*.
- ✔ **Caption**: one line, at most 64 characters and 920 px, ending with a full stop or a question mark.
  It adds what the drawing cannot: the twist, the number, the consequence. It never describes the picture.
- ✔ No exclamation marks. ✔ No poster words: *journey, hustle, grind, mindset, success, dream, passion,
  believe, unlock, inspire, motivate…* (list in `redgreen/check.py`).
- No imperatives to "you" about being a better person. State how the world works and stop.
  *A test that has never failed has never been tested.* Not: *Always test your tests.*
- Concrete beats abstract: a number, an object, a time of day.
- Original. A common idea is fine; a known quote, a famous chart or someone's signature drawing is not.
  If a search for the caption returns a poster, rewrite it.
- ✔ **ALT**: 40–260 characters describing what is drawn (not what it means), for screen readers.
- ✔ **THEME**: one of `life work learning craft teams engineering health money creativity thinking`.

## Type and rendering

- **Space Grotesk** (title, caption) and **JetBrains Mono** (labels, signature), both SIL OFL 1.1,
  vendored in `fonts/` with their licences. Grotesk for the voice, mono for the measurements:
  the labels read like annotations on a technical drawing, which is what the images are.
- Rendering is deterministic: `build.py` points fontconfig (`FONTCONFIG_FILE`) at a generated config that
  contains only `fonts/`, so `rsvg-convert` cannot see, or fall back to, any system font. This keeps real
  text and Pango's kerning in the SVG (converting text to outlines would need a shaping library at build
  time). ✔ The check renders a sample of each face and compares its width with `fonts/metrics.json`,
  so a missing or substituted font fails the build, locally and in CI.
- Text widths used for layout and checks come from `fonts/metrics.json` (advance widths, no kerning).
  Regenerate it with `tools/fontmetrics.py` only if a font file changes.

## One file per illustration

`redgreen/art/NNN_slug.py`, auto-discovered in numeric order. ✔ Numbers run 001, 002, … without gaps;
slugs, titles and captions are unique. ✔ The slug is the title in snake case (`The one-line fix` → `the_one_line_fix`).

```python
"""One line: the idea behind the picture."""
from redgreen.draw import *

TITLE = "Worse, then better"
CAPTION = "A new technique costs you before it pays you."
THEME = "learning"
ALT = "A skill-over-time chart. A dashed red line stays flat: the old habit. A solid green curve dips ..."


def draw():
    """Return the stage content as an SVG fragment, built only from redgreen.draw primitives."""
    b = line(130, 540, 970, 540, R, BOLD, dash=True)
    b += label(970, 602, "old habit", R, anchor="end")
    return b
```

- Primitives: `line poly path rect circle dot arc arrow check cross flag dim group label fig joints`,
  plus `text_width()` and the constants above (`X0 Y0 X1 Y1 CX CY`, colours, weights).
- ✔ Only those elements and attributes may appear in the output. Helpers local to your file are welcome.
- Adding an illustration never requires editing a shared file.

```sh
./build.py 12            # render images/012-*.png only
./build.py --check 12    # check it against this spec (does not render)
```

Then open the PNG and look at it at full size and at 300 px. The check finds overflow and collisions
between labels; it cannot see a label sitting on a line, a figure that reads badly, or a dull idea.
