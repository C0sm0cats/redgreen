#!/usr/bin/env python3
"""Render the illustrations, check them against STYLE.md and build the gallery site.

    ./build.py                 render images/*.png and the README contact sheet
    ./build.py --check         validate every illustration against the spec (no rendering)
    ./build.py --site          render, then build the gallery in site/
    ./build.py --check --site  validate, then render and build: what CI runs
    ./build.py [--check] 12 13 only illustrations 012 and 013 (fast loop while drawing)

Needs Python 3 and rsvg-convert (librsvg). Fonts are vendored in fonts/.
"""
import argparse
import importlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from xml.sax.saxutils import escape

from redgreen import check as spec
from redgreen import draw, site

ROOT = os.path.dirname(os.path.abspath(__file__))
ART = os.path.join(ROOT, "redgreen", "art")
IMAGES = os.path.join(ROOT, "images")
SITE = os.path.join(ROOT, "site")
FILE = re.compile(r"^(\d{3})_([a-z0-9]+(?:_[a-z0-9]+)*)\.py$")


class Art:
    """One illustration: redgreen/art/NNN_slug.py."""

    def __init__(self, filename):
        number, slug = FILE.match(filename).groups()
        self.file = filename
        self.number = int(number)
        self.slug = slug.replace("_", "-")
        self.id = f"{number}-{self.slug}"
        self.error = self.body = self.svg = None
        self.title = self.caption = self.theme = self.alt = ""
        try:
            module = importlib.import_module(f"redgreen.art.{filename[:-3]}")
            self.title, self.caption = module.TITLE, module.CAPTION
            self.theme, self.alt = module.THEME, module.ALT
            self.body = module.draw()
            self.svg = draw.frame(self.body, self.title, self.caption, self.number, self.theme)
        except Exception as e:  # one broken file must not stop the others
            self.error = f"{type(e).__name__}: {e}"


def discover():
    """Every illustration in numeric order, plus the names of files that do not fit the pattern."""
    names = sorted(f for f in os.listdir(ART) if f.endswith(".py") and f != "__init__.py")
    return [Art(f) for f in names if FILE.match(f)], [f for f in names if not FILE.match(f)]


def font_env(tmp):
    """Environment that makes rsvg-convert see the vendored fonts and nothing else."""
    conf = os.path.join(tmp, "fonts.conf")
    with open(conf, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0"?><!DOCTYPE fontconfig SYSTEM "fonts.dtd"><fontconfig>'
                f'<dir>{escape(os.path.join(ROOT, "fonts"))}</dir>'
                f'<cachedir>{escape(os.path.join(tmp, "cache"))}</cachedir></fontconfig>')
    return dict(os.environ, FONTCONFIG_FILE=conf)


class Renderer:
    """SVG text -> PNG, through rsvg-convert, several at a time."""

    def __init__(self, tmp):
        self.env = font_env(tmp)

    def png(self, svg, out=None, width=None):
        """Render to the file `out`, or return the PNG bytes."""
        cmd = ["rsvg-convert"] + (["-w", str(width)] if width else []) + (["-o", out] if out else [])
        done = subprocess.run(cmd, input=svg.encode(), env=self.env, capture_output=True)
        if done.returncode:
            sys.exit(f"rsvg-convert failed{f' on {out}' if out else ''}: {done.stderr.decode(errors='replace').strip()}")
        return done.stdout

    def many(self, jobs):
        """jobs: iterable of (svg, out, width)."""
        with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
            list(pool.map(lambda job: self.png(*job), jobs))


def contact_sheet(arts, cols=5, cell=360, gap=12):
    """The README hero: the ten latest illustrations, newest first. It never grows with the collection."""
    latest = arts[::-1][:cols * 2]
    rows = -(-len(latest) // cols)
    w, h = cols * cell + (cols + 1) * gap, rows * cell + (rows + 1) * gap
    cells = "".join(site.nest(a.svg, gap + (i % cols) * (cell + gap), gap + (i // cols) * (cell + gap), cell)
                    for i, a in enumerate(latest))
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}">'
            f'<rect width="{w}" height="{h}" fill="#161616"/>{cells}</svg>')


def parse(argv):
    parser = argparse.ArgumentParser(
        description="Render the illustrations, check them against STYLE.md and build the gallery site.",
        epilog="Needs rsvg-convert (librsvg). --check alone validates without rendering; "
               "--check --site is what CI runs: validate, render, build the gallery.")
    parser.add_argument("numbers", nargs="*", type=int, metavar="N",
                        help="only these illustrations, e.g. 12 13 (fast loop while drawing)")
    parser.add_argument("--check", action="store_true", help="validate against STYLE.md; exit 1 on any problem")
    parser.add_argument("--site", action="store_true", help="render everything, then build the gallery in site/")
    args = parser.parse_args(argv)
    if args.site and args.numbers:
        parser.error("--site builds the whole gallery: it cannot be combined with illustration numbers")
    return args


def main(argv):
    args = parse(argv)
    picked = set(args.numbers)
    if not shutil.which("rsvg-convert"):
        sys.exit("rsvg-convert not found: install librsvg (apt: librsvg2-bin, brew: librsvg)")

    arts, strays = discover()
    selected = [a for a in arts if not picked or a.number in picked]
    missing = sorted(picked - {a.number for a in arts})
    if missing:
        sys.exit(f"no such illustration: {', '.join(f'{m:03d}' for m in missing)} (redgreen/art/ has 001 to {len(arts):03d})")

    with tempfile.TemporaryDirectory() as tmp:
        renderer = Renderer(tmp)
        if args.check:
            errors = spec.run(arts, selected, strays, renderer)
            for where, message in errors:
                print(f"FAIL {where}: {message}")
            print(f"check: {len(selected)} illustration{'s' * (len(selected) != 1)}, "
                  f"{len(errors)} problem{'s' * (len(errors) != 1)}")
            if errors:
                return 1
            if not args.site:
                return 0
        broken = [a for a in selected if a.error]
        if broken:
            sys.exit("\n".join(f"{a.file}: {a.error}" for a in broken))
        os.makedirs(IMAGES, exist_ok=True)
        renderer.many((a.svg, os.path.join(IMAGES, a.id + ".png"), None) for a in selected)
        if not picked:
            keep = {a.id + ".png" for a in arts} | {"grid.png"}
            for stale in set(os.listdir(IMAGES)) - keep:
                os.remove(os.path.join(IMAGES, stale))
            renderer.png(contact_sheet(arts), os.path.join(IMAGES, "grid.png"))
        if args.site:
            site.build(arts, ROOT, IMAGES, SITE, renderer)
    print(f"rendered {len(selected)} illustration{'s' * (len(selected) != 1)}" + (", site in site/" if args.site else ""))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
