"""The gallery: a wall of framed illustrations, a lightbox, and one shareable page per illustration.

Markup is generated here; styling and behaviour live in web/style.css and web/app.js.
"""
import hashlib
import os
import shutil
import subprocess
from collections import Counter
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from html import escape as e

from . import draw

BASE = "https://c0sm0cats.github.io/redgreen/"
URL_TEXT = BASE.split("//")[1].rstrip("/")  # as printed on the social cards
REPO = "https://github.com/C0sm0cats/redgreen"
LICENCE = "https://creativecommons.org/licenses/by-nc-nd/4.0/"
NAME = "redgreen"
TAGLINE = "Small lessons, drawn as code."
LOGO = '<span class="r">red</span><span class="g">green</span>'
RSS_ICON = ('<svg viewBox="0 0 24 24" width="16" height="16" aria-hidden="true"><circle cx="5" cy="19" r="2.5" fill="currentColor"/>'
            '<path d="M3 11a10 10 0 0 1 10 10M3 4a17 17 0 0 1 17 17" fill="none" stroke="currentColor" stroke-width="3" stroke-linecap="round"/></svg>')
RSS = f'<a class="rss mono" href="{BASE}feed.xml" title="Subscribe to new illustrations (Atom feed)">{RSS_ICON}RSS</a>'
WEB_FONTS = ("SpaceGrotesk-Bold.woff2", "SpaceGrotesk-Medium.woff2", "JetBrainsMono-Bold.woff2", "JetBrainsMono-Medium.woff2")
THUMB, LARGE = 600, 2160
ASSET_VERSION = {}  # file name -> short content hash, filled by build(); busts browser caches on every change


def asset(root, name):
    v = ASSET_VERSION.get(name)
    return f"{root}{name}" + (f"?v={v}" if v else "")


def nest(svg, x, y, size):
    """Place a full illustration document inside another SVG."""
    return svg.replace(f'width="{draw.SIZE}" height="{draw.SIZE}"', f'x="{x}" y="{y}" width="{size}" height="{size}"', 1)


def _wordmark(x, y, size, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{draw.MONO}" font-weight="700" font-size="{size}" '
            f'letter-spacing="{-size / 38:.1f}" text-anchor="{anchor}">'
            f'<tspan fill="{draw.R}">red</tspan><tspan fill="{draw.G}">green</tspan></text>')


def _small(x, y, s, anchor="start"):
    return (f'<text x="{x}" y="{y}" font-family="{draw.MONO}" font-weight="500" font-size="24" letter-spacing="2" '
            f'fill="{draw.MUTE}" text-anchor="{anchor}">{e(s)}</text>')


def card(a):
    """The 1200 x 630 social card of one illustration: the artwork on the left, the signature on the right.

    Link previews crop to about 1.91:1, which would cut the title off a square image.
    """
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
<rect width="1200" height="630" fill="#000"/>{nest(a.svg, 0, 0, 630)}
<rect x="630" width="570" height="630" fill="#131314"/>
{_small(690, 250, f"{a.number:03d} / {a.theme.upper()}")}
{_wordmark(686, 330, 76)}
<text x="690" y="392" font-family="{draw.SANS}" font-weight="500" font-size="33" fill="#fff">{e(TAGLINE)}</text>
{_small(690, 570, URL_TEXT)}
</svg>'''


def index_card(count):
    """The 1200 x 630 social card of the collection, also used as the repository's social preview.

    No artwork: four illustrations at this size are unreadable in a link preview. Instead, the wordmark and
    the grammar of the whole series in one stroke: a shared start, a dashed red line that ends in a cross,
    a solid green one that dips and then climbs. Everything that matters sits in the central square, because
    some previews crop to it.
    """
    w = 14
    motif = (draw.line(230, 470, 370, 470, draw.W, w)
             + draw.line(370, 470, 884, 470, draw.R, w, dash=True) + draw.cross(936, 470, 46, draw.R, w)
             + draw.path("M370 470 C500 470 500 568 630 568 C780 568 800 420 886 408", draw.G, w)
             + draw.poly([(849, 391), (892, 407), (855, 435)], draw.G, w)
             + draw.dot(370, 470, 17, draw.W))
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="630">
<rect width="1200" height="630" fill="#000"/>
{_small(60, 76, f"{count} ILLUSTRATIONS")}
{_small(1140, 76, URL_TEXT, "end")}
{_wordmark(600, 262, 172, "middle")}
<text x="600" y="338" font-family="{draw.SANS}" font-weight="500" font-size="46" fill="#fff" text-anchor="middle">{e(TAGLINE)}</text>
{motif}
</svg>'''


def head(title, description, path, image, alt, root, extra=""):
    url = BASE + path
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#131314">{extra}
<link rel="icon" href="{root}favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="{root}apple-touch-icon.png">
<link rel="preload" href="{root}fonts/SpaceGrotesk-Bold.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{asset(root, "style.css")}">
<link rel="alternate" type="application/atom+xml" title="{NAME}" href="{BASE}feed.xml">
<meta property="og:site_name" content="{NAME}">
<meta property="og:type" content="website">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:image" content="{BASE}{image}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(alt)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(description)}">
<meta name="twitter:image" content="{BASE}{image}">
<meta name="twitter:image:alt" content="{e(alt)}">
<script src="{asset(root, "app.js")}" defer></script>
</head>
<body>
<a class="skip" href="#main">Skip to the content</a>
<div class="page">
'''


def foot(root):
    return f'''<footer class="foot">
<div><h2 class="mono">About</h2>
<p>{NAME} is a collection of small lessons about work, craft and life, each drawn by a few lines of Python:
red for the trap, green for what works.</p></div>
<div><h2 class="mono">Licence</h2>
<p>Share the illustrations freely, unmodified, with credit, for non-commercial use:
<a rel="license" href="{LICENCE}">CC BY-NC-ND 4.0</a>. The code is MIT.</p></div>
<div><h2 class="mono">Source</h2>
<p>Every illustration is a file in <a href="{REPO}">the repository</a>. New ones arrive in the <a href="{BASE}feed.xml">RSS feed</a>. Fonts: Space Grotesk and JetBrains Mono (SIL OFL).</p></div>
</footer>
</div>
</body>
</html>
'''


def index(arts):
    """The wall, in the order given (build() passes newest first); the lightbox walks it in the same order."""
    counts = Counter(a.theme for a in arts)
    chips = f'<li><button class="chip" type="button" data-theme="" aria-pressed="true">All<span>{len(arts)}</span></button></li>'
    chips += "".join(f'<li><button class="chip" type="button" data-theme="{t}" aria-pressed="false">{t}<span>{counts[t]}</span></button></li>'
                     for t in draw.THEMES if counts[t])
    works = "".join(f'''<li class="work" data-theme="{a.theme}" data-text="{e(f"{a.number:03d} {a.title} {a.caption} {a.theme}".lower())}">
<a href="{a.id}/"><div class="frame"><img src="thumbs/{a.id}.png" width="{THUMB}" height="{THUMB}" alt="{e(a.alt)}" {'fetchpriority="high"' if i < 3 else 'loading="lazy" decoding="async"'}></div>
<div class="plate"><span class="mono">{a.number:03d} / {a.theme}</span><h2>{e(a.title)}</h2><p>{e(a.caption)}</p></div></a></li>
''' for i, a in enumerate(arts))
    return head(f"{NAME}: {TAGLINE[:-1].lower()}", f"{TAGLINE} {len(arts)} minimal red-and-green illustrations about work, craft and life.",
                "", "og/index.png", f"The {NAME} wordmark over a dashed red line that ends in a cross and a solid green line that dips, then climbs.", "") + f'''<header class="top">
<a class="logo" href="./" aria-label="{NAME}, home">{LOGO}</a>{RSS}
<h1 class="tagline">{TAGLINE}</h1>
<p class="intro">Minimal illustrations in two colours: <b class="r">red</b> for the trap, <b class="g">green</b> for what works. Each one is a few lines of Python.</p>
</header>
<nav class="filters" aria-label="Filter the gallery">
<ul class="chips">{chips}</ul>
<input class="search" type="search" placeholder="Search" aria-label="Search titles and captions" autocomplete="off">
</nav>
<main id="main">
<p class="status mono" role="status" aria-live="polite">{len(arts)} illustrations</p>
<ol class="wall">
{works}</ol>
<p class="empty" hidden>Nothing matches. <button class="link" type="button">Clear the filters</button></p>
</main>
<dialog class="lb" aria-labelledby="lb-title" aria-describedby="lb-cap">
<div class="lb-stage"><img alt="" width="1080" height="1080"></div>
<div class="lb-bar">
<div class="lb-meta"><span class="lb-no mono"></span><span class="lb-pos mono" aria-live="polite"></span>
<h2 class="lb-title" id="lb-title"></h2><p class="lb-cap" id="lb-cap"></p></div>
<div class="lb-tools">
<a class="btn" data-act="page" href="./">Page</a>
<a class="btn" data-act="download" href="./">Download</a>
<button class="btn icon" type="button" data-act="zoom" aria-label="Zoom in" aria-pressed="false">+</button>
<button class="btn icon" type="button" data-act="prev" aria-label="Previous illustration">←</button>
<button class="btn icon" type="button" data-act="next" aria-label="Next illustration">→</button>
<button class="btn icon main" type="button" data-act="close" aria-label="Close" autofocus>×</button>
</div>
</div>
</dialog>
''' + foot("")


def one(a, prev, nxt):
    """The page of one illustration. `prev` and `nxt` are the illustrations numbered just below and above it,
    or None at either end of the collection: left and right arrows."""
    return head(f"{a.title} · {NAME}", a.caption, f"{a.id}/", f"og/{a.id}.png", a.alt, "../") + f'''<header class="top small">
<a class="logo" href="../" aria-label="{NAME}, back to the gallery">{LOGO}</a>{RSS}
</header>
<main id="main" class="one">
<div class="frame"><img src="../images/{a.id}.png" srcset="../images/{a.id}.png 1080w, ../large/{a.id}.png 2160w" sizes="(max-width: 860px) 100vw, 82vh" width="1080" height="1080" alt="{e(a.alt)}"></div>
<div>
<a class="mono" href="../?theme={a.theme}">{a.number:03d} / {a.theme}</a>
<h1>{e(a.title)}</h1>
<p class="caption">{e(a.caption)}</p>
<p class="actions"><a class="btn main" href="../images/{a.id}.png" download="{NAME}-{a.id}.png">Download PNG</a>
<button class="btn" type="button" data-copy="{BASE}{a.id}/" hidden>Copy link</button>
<a class="btn" href="{REPO}/blob/main/redgreen/art/{a.file}">View the code</a>
<a class="btn" href="../">All illustrations</a></p>
<nav class="pager" aria-label="Other illustrations">
{f'<a class="prev mono" href="../{prev.id}/" rel="prev">← {prev.number:03d}<b>{e(prev.title)}</b></a>' if prev else ''}
{f'<a class="next mono" href="../{nxt.id}/" rel="next">{nxt.number:03d} →<b>{e(nxt.title)}</b></a>' if nxt else ''}
</nav>
<p class="fine">Free to share unmodified, with credit, for non-commercial use (<a rel="license" href="{LICENCE}">CC BY-NC-ND 4.0</a>).</p>
</div>
</main>
''' + foot("../")


def added_dates(root):
    """When each illustration file first entered git, as {filename: ISO date}. Empty without git history."""
    done = subprocess.run(["git", "-C", root, "log", "--diff-filter=A", "--format=@%cI", "--name-only", "--", "redgreen/art"],
                          capture_output=True, text=True)
    dates, when = {}, None
    for row in done.stdout.splitlines() if done.returncode == 0 else []:
        if row.startswith("@"):
            when = row[1:]
        elif row:
            dates[os.path.basename(row)] = when  # log runs newest first: the last write is the first commit
    return dates


def feed(arts, dates, size=20):
    """Atom feed of the latest illustrations, newest first. Entry ids are page URLs, so they never change."""
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entries = "".join(f'''<entry>
<title>{a.number:03d} · {e(a.title)}</title>
<link rel="alternate" type="text/html" href="{BASE}{a.id}/"/>
<id>{BASE}{a.id}/</id>
<updated>{dates.get(a.file, now)}</updated>
<category term="{a.theme}"/>
<summary>{e(a.caption)}</summary>
<content type="html">{e(f'<p><img src="{BASE}images/{a.id}.png" width="1080" height="1080" alt="{e(a.alt)}"></p><p>{e(a.caption)}</p>')}</content>
</entry>
''' for a in arts[:size])
    updated = max((dates.get(a.file, now) for a in arts[:size]), default=now)
    return f'''<?xml version="1.0" encoding="utf-8"?>
<feed xmlns="http://www.w3.org/2005/Atom">
<title>{NAME}</title>
<subtitle>{e(TAGLINE)}</subtitle>
<link rel="self" type="application/atom+xml" href="{BASE}feed.xml"/>
<link rel="alternate" type="text/html" href="{BASE}"/>
<id>{BASE}</id>
<updated>{updated}</updated>
<author><name>{NAME}</name></author>
<icon>{BASE}apple-touch-icon.png</icon>
{entries}</feed>
'''


def redirects(root):
    """Old page ids that must keep working after a retitle: redgreen/redirects.txt, one `old-id new-id` per line."""
    path = os.path.join(root, "redgreen", "redirects.txt")
    if not os.path.exists(path):
        return []
    with open(path, encoding="utf-8") as f:
        return [tuple(row.split()) for row in f if row.strip() and not row.startswith("#")]


def moved(new_id):
    """A tiny page that sends an old address to the new one, and tells search engines where it went."""
    url = f"{BASE}{new_id}/"
    return (f'<!doctype html><html lang="en"><head><meta charset="utf-8"><title>Moved · {NAME}</title>'
            f'<link rel="canonical" href="{url}"><meta name="robots" content="noindex">'
            f'<meta http-equiv="refresh" content="0; url={url}"></head>'
            f'<body><p>This illustration moved to <a href="{url}">{url}</a>.</p></body></html>\n')


def shrink(paths):
    """Rewrite PNGs in place with a 256-colour palette, about 60% smaller. Returns False if ImageMagick is missing.

    The drawings are six flat colours plus anti-aliasing, so 256 undithered colours are visually lossless.
    Only the site copies are shrunk; images/ keeps rsvg-convert's exact output.
    """
    tool = shutil.which("magick") or shutil.which("convert")  # ImageMagick 7, or 6
    if not tool:
        return False
    env = dict(os.environ, MAGICK_THREAD_LIMIT="1")  # one thread each: the pool already uses every core

    def one(path):
        small = path + ".tmp"
        done = subprocess.run([tool, path, "-dither", "None", "-colors", "256", "-strip", "PNG8:" + small],
                              env=env, capture_output=True)
        if done.returncode == 0 and 0 < os.path.getsize(small) < os.path.getsize(path):
            os.replace(small, path)
        elif os.path.exists(small):  # a failed or larger result: keep the original
            os.remove(small)

    with ThreadPoolExecutor(os.cpu_count() or 2) as pool:
        list(pool.map(one, paths))
    return True


def build(arts, root, images, out, renderer):
    """Write the whole site to `out`. The wall and lightbox run newest first; the pager follows the numbering."""
    shutil.rmtree(out, ignore_errors=True)
    for sub in ("images", "thumbs", "large", "og", "fonts"):
        os.makedirs(os.path.join(out, sub))

    def write(path, text):
        with open(os.path.join(out, path), "w", encoding="utf-8") as f:
            f.write(text)

    wall = arts[::-1]

    for name in ("style.css", "app.js", "favicon.svg"):
        shutil.copy(os.path.join(root, "web", name), out)
        with open(os.path.join(root, "web", name), "rb") as f:
            ASSET_VERSION[name] = hashlib.sha256(f.read()).hexdigest()[:10]
    for name in WEB_FONTS:
        shutil.copy(os.path.join(root, "fonts", name), os.path.join(out, "fonts"))
    with open(os.path.join(root, "web", "favicon.svg"), encoding="utf-8") as f:
        renderer.png(f.read(), os.path.join(out, "apple-touch-icon.png"), 180)

    jobs = []
    for a in arts:
        shutil.copy(os.path.join(images, a.id + ".png"), os.path.join(out, "images"))
        jobs += [(a.svg, os.path.join(out, "thumbs", a.id + ".png"), THUMB),
                 (a.svg, os.path.join(out, "large", a.id + ".png"), LARGE),
                 (card(a), os.path.join(out, "og", a.id + ".png"), None)]
    jobs.append((index_card(len(arts)), os.path.join(out, "og", "index.png"), None))
    renderer.many(jobs)
    pngs = [os.path.join(folder, f) for folder, _, files in os.walk(out) for f in files if f.endswith(".png")]
    if not shrink(sorted(pngs)):
        print("note: ImageMagick not found, site images left unoptimised (apt: imagemagick, brew: imagemagick)")

    write("index.html", index(wall))
    for i, a in enumerate(arts):
        os.makedirs(os.path.join(out, a.id))
        write(os.path.join(a.id, "index.html"), one(a, arts[i - 1] if i else None, arts[i + 1] if i + 1 < len(arts) else None))
    # GitHub Pages serves 404.html at any depth, so its links are absolute.
    write("404.html", head(f"Not found · {NAME}", TAGLINE, "404.html", "og/index.png", NAME, BASE,
                           '\n<meta name="robots" content="noindex">')
          + f'<header class="top"><a class="logo" href="{BASE}" aria-label="{NAME}, home">{LOGO}</a></header>\n'
            f'<main id="main" class="lost"><h1 class="tagline">This wall is empty.</h1>'
            f'<p class="intro">Nothing hangs at this address. <a href="{BASE}">Back to the gallery</a></p></main>\n'
          + foot(BASE))
    write("sitemap.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
          + "".join(f"<url><loc>{BASE}{p}</loc></url>\n" for p in [""] + [a.id + "/" for a in wall]) + "</urlset>\n")
    ids = {a.id for a in arts}
    for old, new in redirects(root):
        if old in ids or new not in ids:
            raise SystemExit(f"redgreen/redirects.txt: {old} -> {new} must go from a free id to an existing one")
        os.makedirs(os.path.join(out, old))
        write(os.path.join(old, "index.html"), moved(new))
    write("feed.xml", feed(wall, added_dates(root)))
    write("robots.txt", f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
