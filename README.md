# redgreen

**Small lessons, drawn as code.**

[![The ten latest redgreen illustrations](images/grid.png)](https://c0sm0cats.github.io/redgreen/)

Minimal illustrations in two colours: red for the trap, green for what works.
About work, craft, money, health, teams and the rest of life. Each one is a short Python file.

**See them all in the gallery: https://c0sm0cats.github.io/redgreen/**

<img src="web/rss.svg" width="16" height="16" alt=""> **RSS feed** for new illustrations: https://c0sm0cats.github.io/redgreen/feed.xml

Free to share, unmodified and with credit, for non-commercial use ([CC BY-NC-ND 4.0](LICENSE-IMAGES)).

## How it is made

1. Each illustration is one file in [`redgreen/art/`](redgreen/art): a title, a caption and a `draw()`
   function that composes a few primitives (lines, figures, labels) from [`redgreen/draw.py`](redgreen/draw.py).
2. [`build.py`](build.py) wraps it in the common frame as SVG and renders it to PNG with `rsvg-convert`,
   using only the fonts vendored in [`fonts/`](fonts), so the output is the same on every machine.
3. `./build.py --check` holds every illustration to [STYLE.md](STYLE.md): stage bounds, palette, type sizes,
   label collisions, title and caption rules.
4. On every push, GitHub Actions runs the check, builds the gallery and deploys it to GitHub Pages.

## Make your own

Requires Python 3 and `rsvg-convert` (`apt install librsvg2-bin`, `brew install librsvg`). No Python packages.
Optional: with ImageMagick installed, `--site` also shrinks the gallery's PNGs by about 60%.

```sh
./build.py            # render images/*.png
./build.py --check    # validate against STYLE.md
./build.py --site     # render, then build the gallery in site/
```

Preview the gallery locally at http://localhost:8000:

```sh
./build.py --site && python3 -m http.server -d site 8000
```

To add an illustration, read [STYLE.md](STYLE.md), copy one of the files in [`redgreen/art/`](redgreen/art)
to the next number, `NNN`, and iterate on that file alone:

```sh
./build.py NNN && ./build.py --check NNN
```

Then look at `images/NNN-*.png`: the check catches overflow and collisions, not a dull idea.

## Licence

Code: [MIT](LICENSE). Illustrations: [CC BY-NC-ND 4.0](LICENSE-IMAGES).
Fonts: Space Grotesk and JetBrains Mono, [SIL OFL 1.1](fonts).
