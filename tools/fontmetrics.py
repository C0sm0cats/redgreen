#!/usr/bin/env python3
"""Regenerate fonts/metrics.json (advance widths per 1000 em) from the vendored TTFs.

Only needed when a font file changes. Requires fontTools: `pip install fonttools`.
"""
import json
import os

from fontTools.ttLib import TTFont

FONTS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "fonts")
FACES = {"Space Grotesk:700": "SpaceGrotesk-Bold.ttf", "Space Grotesk:500": "SpaceGrotesk-Medium.ttf",
         "JetBrains Mono:700": "JetBrainsMono-Bold.ttf", "JetBrains Mono:500": "JetBrainsMono-Medium.ttf"}
# Latin, Latin-1, Latin Extended-A, then punctuation, currency, arrows, maths and shapes: whatever each face has.
RANGES = ((0x20, 0x7F), (0xA1, 0x180), (0x2010, 0x2060), (0x20A0, 0x20C0), (0x2100, 0x2200), (0x2200, 0x2300),
          (0x25A0, 0x2600), (0x2713, 0x2718))
CHARS = [chr(c) for a, b in RANGES for c in range(a, b)]

out = {}
for face, name in FACES.items():
    font = TTFont(os.path.join(FONTS, name))
    cmap, hmtx, upm = font.getBestCmap(), font["hmtx"], font["head"].unitsPerEm
    out[face] = {c: round(hmtx[cmap[ord(c)]][0] * 1000 / upm) for c in CHARS if ord(c) in cmap}
with open(os.path.join(FONTS, "metrics.json"), "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, sort_keys=True, separators=(",", ":"))
    f.write("\n")
print({k: len(v) for k, v in out.items()})
