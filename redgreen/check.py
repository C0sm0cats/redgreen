"""The automatable half of STYLE.md. `./build.py --check` runs it locally and in CI."""
import re
import struct
import xml.etree.ElementTree as ET
import zlib

from . import draw

TITLE_MAX, CAPTION_MAX, ALT_MIN, ALT_MAX = 26, 64, 40, 260
LABEL_MAX_CHARS, LABELS_MAX = 24, 8
MIN_INK_W, MIN_INK_H = 0.60, 0.45  # share of the stage the drawing must span
TEXT_W = draw.SIZE - 2 * draw.MARGIN
ZOOM = 5  # the overflow test renders at 1/5 scale; stage edges are multiples of 5
SLACK = ZOOM  # px of overflow tolerated: one test pixel, so another librsvg/Pango version cannot fail a sound drawing

# Words that turn a caption into a motivational poster. Lower case, matched on word starts.
BANNED = ("journey", "hustle", "grind", "mindset", "success", "dream", "passion", "believe", "unlock",
          "comfort zone", "game changer", "level up", "never give up", "inspir", "motivat", "manifest",
          "limitless", "unstoppable", "greatness")

TAGS = {"g", "line", "polyline", "polygon", "path", "rect", "circle", "text"}
ATTRS = {"x", "y", "x1", "y1", "x2", "y2", "cx", "cy", "r", "rx", "width", "height", "points", "d", "transform",
         "fill", "stroke", "stroke-width", "stroke-linecap", "stroke-linejoin", "stroke-dasharray",
         "font-family", "font-weight", "font-size", "letter-spacing", "text-anchor"}


def decode_png(data):
    """Minimal PNG reader for rsvg-convert output (8-bit RGB/RGBA): width, height, bpp, rows."""
    assert data[:8] == b"\x89PNG\r\n\x1a\n"
    pos, idat = 8, b""
    while pos < len(data):
        size, kind = struct.unpack(">I4s", data[pos:pos + 8])
        chunk = data[pos + 8:pos + 8 + size]
        if kind == b"IHDR":
            w, h, depth, colour = struct.unpack(">IIBB", chunk[:10])
            assert depth == 8 and colour in (2, 6), "unexpected PNG format"
            bpp = 4 if colour == 6 else 3
        elif kind == b"IDAT":
            idat += chunk
        pos += size + 12
    raw, stride, rows, prev = zlib.decompress(idat), w * bpp, [], bytearray(w * bpp)
    for y in range(h):
        kind, row = raw[y * (stride + 1)], bytearray(raw[y * (stride + 1) + 1:(y + 1) * (stride + 1)])
        if kind == 1:
            for i in range(bpp, stride):
                row[i] = (row[i] + row[i - bpp]) & 255
        elif kind == 2:
            for i in range(stride):
                row[i] = (row[i] + prev[i]) & 255
        elif kind == 3:
            for i in range(stride):
                row[i] = (row[i] + ((row[i - bpp] if i >= bpp else 0) + prev[i]) // 2) & 255
        elif kind == 4:
            for i in range(stride):
                a, b, c = (row[i - bpp] if i >= bpp else 0), prev[i], (prev[i - bpp] if i >= bpp else 0)
                p = a + b - c
                pa, pb, pc = abs(p - a), abs(p - b), abs(p - c)
                row[i] = (row[i] + (a if pa <= pb and pa <= pc else b if pb <= pc else c)) & 255
        rows.append(row)
        prev = row
    return w, h, bpp, rows


def ink_box(renderer, body, scale=1 / ZOOM):
    """Bounding box (x0, y0, x1, y1, in canvas px) of everything `body` paints, or None."""
    size = round(draw.SIZE * scale)
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" '
           f'viewBox="0 0 {draw.SIZE} {draw.SIZE}"><rect width="100%" height="100%" fill="#000"/>{body}</svg>')
    w, h, bpp, rows = decode_png(renderer.png(svg))
    xs, ys = [], []
    for y, row in enumerate(rows):
        lit = [x for x in range(w) if max(row[x * bpp:x * bpp + 3]) > 40]
        if lit:
            ys.append(y)
            xs += (lit[0], lit[-1])
    if not xs:
        return None
    return min(xs) / scale, min(ys) / scale, (max(xs) + 1) / scale, (max(ys) + 1) / scale


def fonts(renderer):
    """Prove the vendored fonts are the ones being rendered: measured ink must match the metrics."""
    errors = []
    for font, weight in ((draw.SANS, 700), (draw.SANS, 500), (draw.MONO, 700), (draw.MONO, 500)):
        text = ('<text x="60" y="600" font-family="{}" font-weight="{}" font-size="200" fill="#fff">{}</text>')
        wide, narrow = (ink_box(renderer, text.format(font, weight, s)) for s in ("HWMWH", "HH"))
        expected = draw.text_width("WMW", 200, font, weight)
        got = wide and narrow and (wide[2] - wide[0]) - (narrow[2] - narrow[0])
        if not got or abs(got - expected) > 0.03 * expected:
            errors.append(("fonts", f"{font} {weight} is not rendering from fonts/ "
                                    f"(measured {got and round(got)} px, expected {round(expected)})"))
    return errors


def _line(name, s, size, font, weight, track):
    """Problems with one line of frame text: a glyph the face lacks, or a line wider than the text column."""
    try:
        wide = draw.text_width(s, size, font, weight, track) > TEXT_W
    except ValueError as e:
        return [f"{name} cannot be set: {e}"]
    return [f"{name} is wider than the {TEXT_W} px text column"] if wide else []


def slug(title):
    """The file name a title must have: lower case, apostrophes dropped, anything else non-alphanumeric as _."""
    return re.sub(r"[^a-z0-9]+", "_", re.sub(r"['’]", "", title.lower())).strip("_")


def meta(art):
    """Title, caption, theme and alt text rules."""
    out = []
    title, caption, alt = art.title, art.caption, art.alt
    if not all(isinstance(v, str) for v in (title, caption, alt, art.theme)):
        return ["TITLE, CAPTION, THEME and ALT must be strings"]
    if art.theme not in draw.THEMES:
        out.append(f"THEME {art.theme!r} is not one of {', '.join(draw.THEMES)}")
    if not 3 <= len(title) <= TITLE_MAX:
        out.append(f"TITLE is {len(title)} chars (3 to {TITLE_MAX})")
    if title.strip() != title or title.endswith((".", "!", ":", ",")):
        out.append("TITLE must not end with punctuation or spaces (a question mark is fine)")
    if title.isupper() or title != title[:1].upper() + title[1:]:
        out.append("TITLE is sentence case: first letter capital, not all caps")
    if not caption or len(caption) > CAPTION_MAX:
        out.append(f"CAPTION is {len(caption)} chars (1 to {CAPTION_MAX})")
    if not caption.endswith((".", "?")):
        out.append("CAPTION ends with a full stop or a question mark (no exclamation marks)")
    if "!" in title + caption:
        out.append("no exclamation marks")
    if caption.strip(".?").lower() == title.strip("?").lower():
        out.append("CAPTION repeats TITLE")
    out += _line("TITLE", title, draw.TITLE_SIZE, draw.SANS, 700, draw.TITLE_TRACK)
    out += _line("CAPTION", caption, draw.CAPTION_SIZE, draw.SANS, 500, 0)
    if slug(title) != art.slug.replace("-", "_"):
        out.append(f"file name does not match TITLE: expected {art.number:03d}_{slug(title)}.py")
    if not ALT_MIN <= len(alt) <= ALT_MAX:
        out.append(f"ALT is {len(alt)} chars ({ALT_MIN} to {ALT_MAX}): describe what is drawn")
    lowered = f" {title} {caption} ".lower()
    for word in BANNED:
        if re.search(r"\b" + re.escape(word), lowered):
            out.append(f"poster word {word.strip()!r} in title or caption")
    return out


def _label_box(el):
    size, s = float(el.get("font-size")), el.text or ""
    width = draw.text_width(s, size, draw.MONO, int(el.get("font-weight")), float(el.get("letter-spacing", 0)))
    x, y = float(el.get("x")), float(el.get("y"))
    left = x - {"start": 0, "middle": width / 2, "end": width}[el.get("text-anchor", "start")]
    return left, y - 0.73 * size, left + width, y


def body(art):
    """Structure rules on the SVG a draw() returns: elements, palette, strokes, labels."""
    out = []
    try:
        root = ET.fromstring(f"<g>{art.body}</g>")
    except ET.ParseError as e:
        return [f"draw() does not return well-formed SVG: {e}"]
    labels, colours = [], set()

    def walk(el, transformed):
        tag = el.tag.split("}")[-1]
        if tag not in TAGS:
            out.append(f"<{tag}> is not allowed (use the primitives in redgreen/draw.py)")
            return
        for name, value in el.attrib.items():
            if name not in ATTRS:
                out.append(f"attribute {name!r} is not allowed on <{tag}>")
            if name in ("fill", "stroke") and value != "none":
                colours.add(value)
                if value not in draw.PALETTE:
                    out.append(f"{name} {value} is outside the palette")
        if tag != "text" and tag != "g" and el.get("stroke", "none") != "none":
            if float(el.get("stroke-width", 1)) < draw.HAIR:
                out.append(f"stroke-width {el.get('stroke-width', 1)} is thinner than {draw.HAIR}")
        if tag == "text":
            s = el.text or ""
            if transformed:
                out.append(f"label {s!r} is inside a transformed group")
            if el.get("font-family") != draw.MONO or el.get("fill") == draw.DIM:
                out.append(f"label {s!r} must be set with label() in a legible palette colour")
            elif float(el.get("font-size", 0)) < draw.LABEL_MIN:
                out.append(f"label {s!r} is smaller than {draw.LABEL_MIN} px")
            elif len(s) > LABEL_MAX_CHARS or s != s.upper() or len(el):
                out.append(f"label {s!r} must be upper case, at most {LABEL_MAX_CHARS} chars")
            else:
                try:
                    labels.append((s, _label_box(el)))
                except ValueError as e:
                    out.append(f"label {s!r} cannot be set: {e}")
        for child in el:
            walk(child, transformed or bool(el.get("transform")))

    for el in root:
        walk(el, False)
    if len(labels) > LABELS_MAX:
        out.append(f"{len(labels)} labels (at most {LABELS_MAX}): let the drawing do the talking")
    for i, (a, (ax0, ay0, ax1, ay1)) in enumerate(labels):
        for b, (bx0, by0, bx1, by1) in labels[i + 1:]:
            if ax0 < bx1 + 6 and bx0 < ax1 + 6 and ay0 < by1 + 6 and by0 < ay1 + 6:
                out.append(f"labels {a!r} and {b!r} overlap")
    if not colours & {draw.G, draw.R}:
        out.append("no green and no red: the drawing takes no side")
    return out


def ink(art, renderer):
    """Rendered rules: nothing outside the stage, and the drawing fills it."""
    box = ink_box(renderer, art.body)
    if not box:
        return ["draw() paints nothing"]
    out = []
    x0, y0, x1, y1 = box
    for side, over in (("left", draw.X0 - x0), ("top", draw.Y0 - y0), ("right", x1 - draw.X1), ("bottom", y1 - draw.Y1)):
        if over > SLACK:
            out.append(f"drawing leaves the stage on the {side} by about {round(over)} px "
                       f"(stage: x {draw.X0}-{draw.X1}, y {draw.Y0}-{draw.Y1})")
    if x1 - x0 < MIN_INK_W * draw.STAGE_W or y1 - y0 < MIN_INK_H * draw.STAGE_H:
        out.append(f"drawing is too small: it spans {round(x1 - x0)} x {round(y1 - y0)} px, "
                   f"needs at least {round(MIN_INK_W * draw.STAGE_W)} x {round(MIN_INK_H * draw.STAGE_H)}")
    return out


def run(arts, selected, strays, renderer):
    """Return [(where, message)] for the selected illustrations plus the collection-wide rules."""
    errors = fonts(renderer)
    errors += [(f, "file name must look like 012_two_words.py") for f in strays]
    numbers = [a.number for a in arts]
    if len(selected) == len(arts) and numbers != list(range(1, len(arts) + 1)):
        errors.append(("redgreen/art", f"numbers must run 001..{len(arts):03d} without gaps or repeats"))
    for field in ("slug", "title", "caption"):
        seen = {}
        for a in arts:
            key = getattr(a, field).lower()
            if key and key in seen and (a in selected or seen[key] in selected):
                errors.append((a.file, f"same {field} as {seen[key].file}"))
            seen.setdefault(key, a)
    for a in selected:
        problems = [a.error] if a.error else meta(a) + body(a)
        if not problems:  # only render what is structurally sound
            problems = ink(a, renderer)
        errors += [(a.file, p) for p in problems]
    return errors
