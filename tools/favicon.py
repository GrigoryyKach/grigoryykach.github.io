#!/usr/bin/env python3
"""Draws the site mark (a 2x2 grid of rounded squares, one in the site accent) and writes the favicon files.

    python tools/favicon.py sketch <outdir>     # logo-A/B/C sheets (16, 32, 128 px on light and dark)
    python tools/favicon.py build [A|B|C]       # favicon.svg, favicon.ico, apple-touch-icon.png, icon-512.png, site.webmanifest

The mark is a logo, so it is drawn by hand (the Lucide rule is for interface icons). Needs Pillow.
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
ACCENT = {"light": "#3f5bf0", "dark": "#4f6bff"}
# Graphite squares per scheme: dark squares on a light page, light squares on a dark page.
INK = {"light": "#26262a", "dark": "#e4e4e8"}
TILE = {"light": "#1c1c1f", "dark": "#1c1c1f"}
TILE_INK = {"light": "#e9e9ec", "dark": "#e9e9ec"}

# Each variant: optional tile (x, y, w, h, r) and four cells (x, y, w, h, r) in a 32x32 box; cell 0 is the accent one.
VARIANTS = {
    # A: four flat squares, accent top-right, no background.
    "A": {"tile": None, "inkset": INK, "cells": [(17.5, 2.5, 12, 12, 3.5), (2.5, 2.5, 12, 12, 3.5), (2.5, 17.5, 12, 12, 3.5), (17.5, 17.5, 12, 12, 3.5)],
          "accent_on_tile": False},
    # B (the site mark, also drawn in the header by build.py from these cells): larger, rounder squares, accent top-left.
    "B": {"tile": None, "inkset": INK, "cells": [(1.5, 1.5, 13.5, 13.5, 5), (17, 1.5, 13.5, 13.5, 5), (1.5, 17.5, 13.5, 13.5, 5), (17, 17.5, 13.5, 13.5, 5)],
          "accent_on_tile": False},
    # C: a graphite tile with four light squares, accent top-left. Reads on any tab colour.
    "C": {"tile": (0, 0, 32, 32, 8), "inkset": TILE_INK, "cells": [(6, 6, 9, 9, 2.5), (17, 6, 9, 9, 2.5), (6, 17, 9, 9, 2.5), (17, 17, 9, 9, 2.5)],
          "accent_on_tile": True},
}


def render(variant, size, scheme, bg=None):
    v = VARIANTS[variant]
    k = 16  # supersampling
    s = size * k
    im = Image.new("RGBA", (s, s), bg or (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    u = s / 32
    if v["tile"]:
        x, y, w, h, r = v["tile"]
        d.rounded_rectangle([x * u, y * u, (x + w) * u - 1, (y + h) * u - 1], r * u, fill=TILE[scheme])
    for i, (x, y, w, h, r) in enumerate(v["cells"]):
        col = ACCENT["dark"] if (i == 0 and v["accent_on_tile"]) else (ACCENT[scheme] if i == 0 else v["inkset"][scheme])
        d.rounded_rectangle([x * u, y * u, (x + w) * u - 1, (y + h) * u - 1], r * u, fill=col)
    return im.resize((size, size), Image.LANCZOS)


def svg(variant):
    v = VARIANTS[variant]

    def body(scheme):
        out = ""
        if v["tile"]:
            x, y, w, h, r = v["tile"]
            out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{TILE[scheme]}"/>'
        for i, (x, y, w, h, r) in enumerate(v["cells"]):
            col = ACCENT["dark"] if (i == 0 and v["accent_on_tile"]) else (ACCENT[scheme] if i == 0 else v["inkset"][scheme])
            out += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{col}"/>'
        return out

    # The default (no media query) is the light scheme; the dark scheme swaps fills through classes.
    cells = ""
    if v["tile"]:
        x, y, w, h, r = v["tile"]
        cells += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{TILE["light"]}"/>'
    for i, (x, y, w, h, r) in enumerate(v["cells"]):
        cls = "a" if i == 0 else "b"
        cells += f'<rect class="{cls}" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
    a_l = ACCENT["dark"] if v["accent_on_tile"] else ACCENT["light"]
    a_d = ACCENT["dark"]
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 32 32" width="32" height="32"><style>'
            f'.a{{fill:{a_l}}}.b{{fill:{v["inkset"]["light"]}}}'
            f'@media (prefers-color-scheme:dark){{.a{{fill:{a_d}}}.b{{fill:{v["inkset"]["dark"]}}}}}'
            f'</style>{cells}</svg>\n')


def sketch(outdir):
    out = Path(outdir)
    out.mkdir(parents=True, exist_ok=True)
    font = ImageFont.load_default()
    for name in VARIANTS:
        W, H = 760, 330
        sheet = Image.new("RGB", (W, H), "#888888")
        d = ImageDraw.Draw(sheet)
        for row, (scheme, bgc) in enumerate((("light", "#fafafa"), ("dark", "#141415"))):
            y0 = row * 165
            d.rectangle([0, y0, W, y0 + 165], fill=bgc)
            fg = "#222" if scheme == "light" else "#ddd"
            x = 16
            d.text((x, y0 + 6), f"{name} {scheme}: 16, 16 x8, 32, 128", fill=fg, font=font)
            for size, zoom in ((16, 1), (16, 8), (32, 1), (128, 1)):
                im = render(name, size, scheme)
                if zoom > 1:
                    # what a 16 px tab icon really looks like, enlarged without smoothing
                    bgim = Image.new("RGBA", (size, size), bgc)
                    bgim.alpha_composite(im)
                    im = bgim.resize((size * zoom, size * zoom), Image.NEAREST)
                    sheet.paste(im.convert("RGB"), (x, y0 + 24))
                else:
                    sheet.paste(im, (x, y0 + 24), im)
                x += im.width + 36
        sheet.save(out / f"logo-{name}.png")
        for size in (16, 32, 128):
            for scheme, bgc in (("light", "#fafafa"), ("dark", "#141415")):
                im = render(name, size, scheme, bg=bgc)
                im.save(out / f"logo-{name}-{size}-{scheme}.png")
    print("sketches in", out)


def build(variant):
    (ROOT / "favicon.svg").write_text(svg(variant), encoding="utf-8", newline="\n")
    # ico: dark-on-transparent for light tabs would vanish on dark tabs, so the .ico uses the tile-safe look:
    # for flat variants it keeps the accent square plus mid-grey squares that read on both.
    def ico_im(sz):
        if VARIANTS[variant]["tile"]:
            return render(variant, sz, "dark")
        im = render(variant, sz, "light")
        px = im.load()
        mid = (0x80, 0x80, 0x88)
        a = tuple(int(ACCENT["light"][i:i + 2], 16) for i in (1, 3, 5))
        for yy in range(sz):
            for xx in range(sz):
                r, g, b, al = px[xx, yy]
                if al and (r, g, b) == tuple(int(INK["light"][i:i + 2], 16) for i in (1, 3, 5)):
                    px[xx, yy] = (*mid, al)
        return im
    ico_im(48).save(ROOT / "favicon.ico", sizes=[(16, 16), (32, 32), (48, 48)])
    # touch icons need an opaque background
    for name, size in (("apple-touch-icon.png", 180), ("icon-512.png", 512)):
        scheme = "dark"
        base = Image.new("RGBA", (size, size), "#141415")
        inner = render(variant, int(size * 0.62) if not VARIANTS[variant]["tile"] else int(size * 0.7), scheme)
        base.alpha_composite(inner, ((size - inner.width) // 2, (size - inner.height) // 2))
        base.convert("RGB").save(ROOT / name, optimize=True)
    wm = {"name": "Grigoryy Kach / apps", "short_name": "GK apps", "start_url": "/", "display": "browser",
          "background_color": "#141415", "theme_color": "#141415",
          "icons": [{"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
                    {"src": "/apple-touch-icon.png", "sizes": "180x180", "type": "image/png"},
                    {"src": "/favicon.svg", "sizes": "any", "type": "image/svg+xml"}]}
    (ROOT / "site.webmanifest").write_text(json.dumps(wm, indent=2) + "\n", encoding="utf-8", newline="\n")
    print("favicon files written for variant", variant)


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "sketch":
        sketch(sys.argv[2])
    elif len(sys.argv) >= 2 and sys.argv[1] == "build":
        build(sys.argv[2] if len(sys.argv) > 2 else "A")
    else:
        print(__doc__)
