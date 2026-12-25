#!/usr/bin/env python3
"""Generates the static pages of the author site (run locally; nothing here is needed at runtime).

    python tools/build.py

Reads nimvoro/catalog.json and each app's nimvoro.json from the sibling checkouts in E:/OwnLauncher
(override with --apps-root and --catalog) and writes, for en (/), ru (/ru/) and uk (/uk/): the home page,
one page per app and for NIMVORO, Notora's privacy policy and terms, plus 404.html, sitemap.xml and the
per-app assets (icons, WebP screenshots). Chronex has no manifest in the checkout: --chronex-manifest points
to a file, and if it is missing the manifest and its assets are fetched from GitHub (build time only).
Needs Python 3 and Pillow.
"""
import argparse
import html as htmllib
import json
import re
import shutil
import sys
import unicodedata
import urllib.request
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from colors import accent_vars  # noqa: E402
from content import LANGS, T, PRIVACY, TERMS, SITE, DONATE, LAUNCHER_REPO, esc, ISSUES_NOTORA, REPO_NOTORA  # noqa: E402
from strings import S, NIMVORO  # noqa: E402
from tags import TAGS, APP_TAGS, CATEGORY_TAG, AUTO_TAGS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
LUCIDE = Path(__file__).parent / "lucide"
FOLDERS = {"fps-overlay": "FPS_counter"}
# NIMVORO's Windows installer carries the version in its name until a release ships the stable copy
# (nimvoro release.yml uploads NIMVORO-win-x64-installer.exe). Set this to that name after the next launcher release
# and the button links straight to releases/latest/download/<name>.
NIMVORO_WIN_STABLE = "NIMVORO-win-x64-installer.exe"
NIMVORO_LINUX = "NIMVORO-linux-x64.AppImage"
NIMVORO_MAC = "NIMVORO-macos-arm64.dmg"
SITE_ACCENT = ("#4f6bff", "#3f5bf0")  # (dark, light)
ICON_NAMES = ["search", "download", "code-xml", "external-link", "x", "chevron-right", "chevron-left", "monitor", "terminal", "smartphone",
              "heart", "sun", "moon", "languages", "arrow-right", "laptop"]
from favicon import VARIANTS as _MARKS  # noqa: E402
MARK_CELLS = _MARKS["B"]["cells"]  # one source for the header mark and favicon.svg; cell 0 is the accent one
MAX_SHOT = 350 * 1024
THEME_JS = ('<script>(function(d){d.classList.add("js");try{var t=localStorage.getItem("theme");'
            'if(t==="light"||t==="dark")d.dataset.theme=t}catch(e){}})(document.documentElement)</script>')


# ---------------------------------------------------------------- helpers

def prefix(lang):
    return "" if lang == "en" else "/" + lang


def url(lang, rel):
    return prefix(lang) + "/" + rel


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def out_path(lang, rel):
    base = ROOT if lang == "en" else ROOT / lang
    return base / rel / "index.html"


def norm(s):
    s = unicodedata.normalize("NFD", s.lower())
    return "".join(c for c in s if unicodedata.category(c) != "Mn")


def fmt(s, **kw):
    for k, v in kw.items():
        s = s.replace("{" + k + "}", str(v))
    return s


def read_bytes(base, rel):
    if str(base).startswith("http"):
        req = urllib.request.Request(base + rel, headers={"User-Agent": "site-build"})
        with urllib.request.urlopen(req, timeout=30) as r:
            return r.read()
    return (Path(base) / rel).read_bytes()


def can_read(base, rel):
    try:
        read_bytes(base, rel)
        return True
    except Exception:
        return False


_icons = {}


def lucide_inner(name):
    if name not in _icons:
        svg = (LUCIDE / f"{name}.svg").read_text(encoding="utf-8")
        inner = re.search(r"<svg[^>]*>\s*(.*?)\s*</svg>", svg, re.S).group(1)
        _icons[name] = re.sub(r"\s+", " ", inner).replace(" />", "/>")
    return _icons[name]


def ic(name, cls=""):
    return f'<svg class="ic{" " + cls if cls else ""}" aria-hidden="true"><use href="#i-{name}"/></svg>'


def sprite():
    out = "".join(f'<symbol id="i-{n}" viewBox="0 0 24 24">{lucide_inner(n)}</symbol>' for n in ICON_NAMES)
    rects = "".join(f'<rect style="fill:var({"--accent" if i == 0 else "--mark"})" x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}"/>'
                    for i, (x, y, w, h, r) in enumerate(MARK_CELLS))
    return (f'<svg width="0" height="0" style="position:absolute" aria-hidden="true" focusable="false"><defs>{out}'
            f'<symbol id="i-mark" viewBox="0 0 32 32">{rects}</symbol></defs></svg>')


# ---------------------------------------------------------------- images

def save_webp(img, dst, width, quality=82):
    im = img
    if im.width > width:
        im = im.resize((width, round(im.height * width / im.width)), Image.LANCZOS)
    if im.mode not in ("RGB", "RGBA"):
        im = im.convert("RGBA" if "A" in im.getbands() else "RGB")
    if im.mode == "RGBA" and im.getchannel("A").getextrema()[0] == 255:
        im = im.convert("RGB")
    q = quality
    while True:
        im.save(dst, "WEBP", quality=q, method=6)
        if dst.stat().st_size <= MAX_SHOT or q <= 50:
            break
        q -= 8
    if dst.stat().st_size > MAX_SHOT:
        w = int(im.width * 0.85)
        im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(dst, "WEBP", quality=60, method=6)
    return Image.open(dst).size


def group_shots(base, rels):
    """Pairs dark and light screenshots: [(dark_rel, light_rel or None)]."""
    def light_of(r):
        d, _, name = r.rpartition("/")
        stem, dot, ext = name.rpartition(".")
        cands = []
        if name.startswith("dark-"):
            cands.append(f"{d}/light-{name[5:]}")
        elif not name.startswith("light-"):
            cands.append(f"{d}/{stem}-light.{ext}")
        for c in cands:
            if c in rels or can_read(base, c):
                return c
        return None
    used, pairs = set(), {}
    for r in rels:
        lt = light_of(r)
        if lt:
            pairs[r] = lt
            used.add(lt)
    return [(r, pairs.get(r)) for r in rels if r not in used]


# ---------------------------------------------------------------- data

def load_manifest(cid, repo, apps_root):
    """Returns (manifest dict, base) where base is a folder or a raw URL that its relative paths resolve against."""
    folder = FOLDERS.get(cid, cid.replace("-", "_"))
    p = Path(apps_root) / folder / "nimvoro.json"
    if not p.exists():  # no local checkout: read the app's main branch
        base = f"https://raw.githubusercontent.com/{repo}/main/"
        return json.loads(read_bytes(base, "nimvoro.json")), base
    return json.loads(p.read_text(encoding="utf-8")), str(p.parent)


def loc(m, lang, key, default=None):
    if lang != "en":
        v = m.get("i18n", {}).get(lang, {}).get(key)
        if v is not None:
            return v
    return m.get(key, default)


def as_list(v):
    if v is None:
        return []
    return v if isinstance(v, list) else [v]


# Chronex Launcher has a site of its own at /chronex/ (tools/chronex.py copies it here): a card, no page made by this script.
LAUNCHER_SITE = {l: "/chronex/" + ("" if l == "en" else l + "/") for l in LANGS}


def load_apps(args, process=True):
    catalog = json.loads(Path(args.catalog).read_text(encoding="utf-8"))
    apps = []
    for row in catalog:
        cid, repo = row["id"], row["repo"]
        m, base = load_manifest(cid, repo, args.apps_root)
        plats = m.get("platforms", ["windows"])
        lin = m.get("linux") or {}
        mac = m.get("macos") or {}
        app = {
            "id": cid, "repo": repo, "name": m["name"], "manifest": m, "base": base,
            "category": m.get("category", ""), "accent": m.get("accent") or list(SITE_ACCENT),
            "platforms": plats, "win_asset": m["asset"], "linux_asset": lin.get("asset") if "linux" in plats else None,
            "tagline": {l: loc(m, l, "tagline") for l in LANGS},
            "description": {l: loc(m, l, "description", "") for l in LANGS},
            "features": {l: loc(m, l, "features", []) for l in LANGS},
            "req_win": {l: as_list(loc(m, l, "requirements")) for l in LANGS},
            "req_linux": {l: as_list((m.get("i18n", {}).get(l, {}).get("linux") or {}).get("requirements", lin.get("requirements"))) for l in LANGS},
            "mac_asset": mac.get("asset") if "macos" in plats else None,
            "req_mac": {l: as_list((m.get("i18n", {}).get(l, {}).get("macos") or {}).get("requirements", mac.get("requirements"))) for l in LANGS},
            "tags": [],
        }
        app["only_windows"] = app["linux_asset"] is None and app["mac_asset"] is None
        app["win_url"] = f"https://github.com/{repo}/releases/latest/download/{app['win_asset']}"
        app["linux_url"] = f"https://github.com/{repo}/releases/latest/download/{app['linux_asset']}" if app["linux_asset"] else None
        app["mac_url"] = f"https://github.com/{repo}/releases/latest/download/{app['mac_asset']}" if app["mac_asset"] else None
        app["win_ext"], app["linux_ext"] = ext_of(app["win_asset"]), ext_of(app["linux_asset"] or "")
        app["tags"] = tags_for(app)
        app["shots_src"] = group_shots(base, m.get("screenshots", []))
        app["icon_src"] = m.get("icon", "assets/icon.png")
        if cid == "chronex-launcher":
            # the phone app is not in the manifest: NIMVORO does not install it
            app.update(external=True, android=True, href=LAUNCHER_SITE, shots_src=[])
        if process:
            process_assets(app)
        apps.append(app)
    return apps


def ext_of(name):
    for e in (".tar.gz", ".AppImage", ".dmg", ".zip", ".exe"):
        if name.endswith(e):
            return e
    return ""


def tags_for(app):
    tags = list(APP_TAGS.get(app["id"], []))
    if "linux" in app["platforms"] and "linux" not in tags:
        tags.append("linux")
    if "macos" in app["platforms"]:
        tags.append("macos")
    return tags


def process_assets(app, icon=True):
    out = ROOT / app["id"] / "assets"
    if icon:
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        icon_im = Image.open(__import__("io").BytesIO(read_bytes(app["base"], app["icon_src"]))).convert("RGBA")
        make_icons(icon_im, out)
    shots = []
    for i, (dark, light) in enumerate(app["shots_src"], 1):
        item = {"n": i}
        im = Image.open(__import__("io").BytesIO(read_bytes(app["base"], dark)))
        item["dark"] = f"/{app['id']}/assets/{i}.webp"
        item["w"], item["h"] = save_webp(im, out / f"{i}.webp", 1600)
        item["dark_t"] = f"/{app['id']}/assets/{i}-t.webp"
        item["tw"], item["th"] = save_webp(im, out / f"{i}-t.webp", 480, 78)
        if light:
            li = Image.open(__import__("io").BytesIO(read_bytes(app["base"], light)))
            item["light"] = f"/{app['id']}/assets/{i}-light.webp"
            save_webp(li, out / f"{i}-light.webp", 1600)
            item["light_t"] = f"/{app['id']}/assets/{i}-light-t.webp"
            save_webp(li, out / f"{i}-light-t.webp", 480, 78)
        shots.append(item)
    app["shots"] = shots


def make_icons(icon, out):
    for size in (96, 192):
        im = icon.copy()
        im.thumbnail((size, size), Image.LANCZOS)
        im.save(out / f"icon-{size}.png", optimize=True)


def nimvoro_app(args, process=True):
    app = {
        "id": "nimvoro", "repo": LAUNCHER_REPO, "name": "NIMVORO", "category": "Utilities", "accent": list(SITE_ACCENT),
        "platforms": ["windows", "linux", "macos"], "tags": [], "shots": [], "special": True,
        "tagline": {l: NIMVORO[l]["tagline"] for l in LANGS}, "description": {l: NIMVORO[l]["description"] for l in LANGS},
        "features": {l: NIMVORO[l]["features"] for l in LANGS},
        "req_win": {l: NIMVORO[l]["requirements_win"] for l in LANGS}, "req_linux": {l: NIMVORO[l]["requirements_linux"] for l in LANGS},
        "req_mac": {l: NIMVORO[l]["requirements_mac"] for l in LANGS},
        "only_windows": False, "mac_asset": NIMVORO_MAC, "linux_asset": NIMVORO_LINUX, "win_asset": NIMVORO_WIN_STABLE or "",
        "win_ext": ".exe" if NIMVORO_WIN_STABLE else "", "linux_ext": ".AppImage",
    }
    repo = LAUNCHER_REPO
    app["win_url"] = (f"https://github.com/{repo}/releases/latest/download/{NIMVORO_WIN_STABLE}" if NIMVORO_WIN_STABLE
                      else f"https://github.com/{repo}/releases/latest")
    app["linux_url"] = f"https://github.com/{repo}/releases/latest/download/{NIMVORO_LINUX}"
    app["mac_url"] = f"https://github.com/{repo}/releases/latest/download/{NIMVORO_MAC}"
    app["tags"] = tags_for(app)
    if process:
        out = ROOT / "nimvoro" / "assets"
        if out.exists():
            shutil.rmtree(out)
        out.mkdir(parents=True)
        make_icons(Image.open(args.launcher_icon).convert("RGBA"), out)
        shots_dir = Path(args.launcher_shots)
        rels = sorted(f.name for f in shots_dir.glob("dark-*.png")) if shots_dir.is_dir() else []
        app["base"] = str(shots_dir)
        app["shots_src"] = group_shots(app["base"], rels)
        process_assets(app, icon=False)
    return app


# ---------------------------------------------------------------- html pieces

def tr(lang):
    return {**T[lang], **S[lang]}


def accent_style(app):
    dk, lt = app["accent"][0], app["accent"][1]
    v = accent_vars(dk, lt)
    pair = lambda k: f"light-dark({v[k][0]},{v[k][1]})"  # noqa: E731
    return f"--a:{pair('fill')};--on-a:{pair('on')};--a-text:{pair('text')};--a-line:{pair('line')}"


def layout(lang, rel, title, desc, body, cls="", alts=True, body_style="", og_image=None, scripts=(), url_override=None):
    t = tr(lang)
    head_alts = ""
    switch_wide = switch_narrow = ""
    if alts:
        for l in LANGS:
            head_alts += f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l, rel)}">\n'
        head_alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", rel)}">\n'
        head_alts += f'<link rel="canonical" href="{SITE}{url(lang, rel)}">\n'
        for l in LANGS:
            cur = ' aria-current="true"' if l == lang else ""
            switch_wide += f'<a href="{url(l, rel)}" hreflang="{l}" lang="{l}"{cur}>{l.upper()}</a>'
        items = "".join(f'<a href="{url(l, rel)}" hreflang="{l}" lang="{l}"{" aria-current=\"true\"" if l == lang else ""}>{T[l]["name"]}</a>' for l in LANGS)
        switch_narrow = (f'<details class="langmenu"><summary aria-label="{lang.upper()}: {t["lang_label"]}">{ic("languages")}<span>{lang.upper()}</span></summary>'
                         f'<div class="menu">{items}</div></details>')
    og = ""
    if alts:
        img = og_image or f"{SITE}/icon-512.png"
        og = (f'<meta property="og:type" content="website">\n<meta property="og:site_name" content="Grigoryy Kach / apps">\n'
              f'<meta property="og:title" content="{esc(title)}">\n<meta property="og:description" content="{esc(desc)}">\n'
              f'<meta property="og:url" content="{SITE}{url(lang, rel)}">\n<meta property="og:image" content="{img}">\n'
              f'<meta property="og:locale" content="{ {"en": "en_US", "ru": "ru_RU", "uk": "uk_UA"}[lang] }">\n<meta name="twitter:card" content="summary_large_image">\n')
    theme = "".join(
        f'<button type="button" data-theme-set="{k}" aria-pressed="false" aria-label="{t["theme_" + k]}" title="{t["theme_" + k]}">{ic(i)}</button>'
        for k, i in (("auto", "monitor"), ("light", "sun"), ("dark", "moon")))
    scr = "".join(f'<script src="{s}" defer></script>\n' for s in ("/assets/site.js", *scripts))
    style_attr = f' style="{body_style}"' if body_style else ""
    app_links = ""
    foot = (f'<footer class="bottom"><div class="wrap"><div class="fcols">'
            f'<div><p class="fb">Grigoryy Kach / {t["brand_sub"]}</p><p class="muted">{t["foot_note"]}</p></div>'
            f'<nav aria-label="{t["foot_h"]}"><ul>'
            f'<li><a href="{url(lang, "")}">{t["foot_apps"]}</a></li>'
            f'<li><a href="{url(lang, "nimvoro/")}">{t["foot_nimvoro"]}</a></li>'
            f'<li><a href="https://github.com/GrigoryyKach" rel="noopener">GitHub</a></li>'
            f'<li><a href="{DONATE}" rel="noopener">{t["foot_support"]}</a></li></ul>'
            f'<ul><li><a href="{url(lang, "notora/privacy/")}">{t["foot_privacy"]}</a></li>'
            f'<li><a href="{url(lang, "notora/terms/")}">{t["foot_terms"]}</a></li></ul></nav>'
            f'</div></div></footer>')
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="color-scheme" content="light dark">
{head_alts}{og}<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="48x48">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/site.webmanifest">
{THEME_JS}
<link rel="stylesheet" href="/assets/site.css">
{scr}</head>
<body class="{cls}"{style_attr}>
{sprite()}
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap bar">
<a class="brand" href="{url(lang, '')}"><svg class="mark" viewBox="0 0 32 32" aria-hidden="true"><use href="#i-mark"/></svg><span class="bn">Grigoryy Kach</span><span class="bs">/ {t['brand_sub']}</span></a>
<div class="tools">
<nav class="langs" aria-label="{t['lang_label']}">{switch_wide}</nav>{switch_narrow}
<div class="theme" role="group" aria-label="{t['theme_label']}">{theme}</div>
</div>
</div></header>
<main id="main">
{body}
</main>
{foot}
</body>
</html>
"""


def tag_label(lang, tid):
    return TAGS[tid][lang]


def plats(t, app):
    p = f'<span class="plat">{ic("monitor")}{t["plat_win"]}</span>'
    if app["linux_asset"]:
        p += f'<span class="plat">{ic("terminal")}{t["plat_linux"]}</span>'
    if app["mac_asset"]:
        p += f'<span class="plat">{ic("laptop")}{t["plat_mac"]}</span>'
    if app.get("android"):
        p += f'<span class="plat">{ic("smartphone")}Android</span>'
    return f'<span class="plats" aria-label="{t["plat_label"]}">{p}</span>'


def card(lang, a, t, search=True):
    tags = "".join(f'<span class="tg">{esc(tag_label(lang, x))}</span>' for x in a["tags"] if x not in AUTO_TAGS)
    data = ""
    if search:
        hay = [a["name"], a["tagline"]["en"], a["tagline"][lang]] + [TAGS[x]["en"] for x in a["tags"]] + [TAGS[x][lang] for x in a["tags"]] + a["tags"]
        data = f' data-tags="{" ".join(a["tags"])}" data-s="{esc(norm(" ".join(hay)))}"'
    return (f'<li class="cell"{data}><article class="card" style="{accent_style(a)}">'
            f'<span class="plate"><img src="/{a["id"]}/assets/icon-96.png" width="48" height="48" alt="" loading="lazy"></span>'
            f'<div class="ct"><h3><a class="stretch" href="{a["href"][lang] if "href" in a else url(lang, a["id"] + "/")}">{esc(a["name"])}</a></h3>'
            f'<p>{esc(a["tagline"][lang])}</p></div>'
            f'<div class="meta"><span class="tgs">{tags}</span>{plats(t, a)}</div></article></li>')


def dl_block(lang, a, t, cls=""):
    win_main = t["dl_win"] + (f" ({a['win_ext']})" if a["win_ext"] and not a.get("special") else "")
    win_also = t["win_build"] if a["only_windows"] else t["also_win"]
    win = (f'<a class="dl-b dl-win" href="{a["win_url"]}" rel="noopener">{ic("download")}'
           f'<span class="l-main">{win_main}</span><span class="l-also">{win_also}</span></a>')
    if a["linux_url"]:
        lin = (f'<a class="dl-b dl-linux" href="{a["linux_url"]}" rel="noopener">{ic("download")}'
               f'<span class="l-main">{t["dl_linux"]} ({a["linux_ext"]})</span><span class="l-also">{t["also_linux"]}</span></a>')
        both = t["dl_all"] if a["mac_url"] else t["dl_both"]
    elif a["mac_url"]:
        lin, both = "", t["dl_win_mac"]
    else:
        lin = f'<span class="dl-b dl-nolinux" aria-disabled="true"><span class="l-main">{t["win_only"]}</span></span>'
        both = t["win_only"]
    mac = note = ""
    if a["mac_url"]:
        mac = (f'<a class="dl-b dl-mac" href="{a["mac_url"]}" rel="noopener">{ic("download")}'
               f'<span class="l-main">{t["dl_mac"]} ({ext_of(a["mac_asset"])})</span><span class="l-also">{t["also_mac"]}</span></a>')
        note = f'<p class="note-mac">{t["note_nimvoro_mac"] if a.get("special") else t["note_mac"]}</p>'
    tip_win = t["tip_nimvoro_win"] if a.get("special") and not NIMVORO_WIN_STABLE else t["tip_win"]
    tips = f'<p class="tip-win">{tip_win}</p>'
    if a["linux_url"]:
        tips += f'<p class="tip-linux">{t["tip_appimage"] if a["linux_ext"] == ".AppImage" else t["tip_linux"]}</p>'
    return (f'<div class="dl {cls}" data-os="other"><p class="dl-both">{both}</p><div class="dl-row">{win}{lin}{mac}</div>{note}'
            f'<p class="dl-meta">{t["dl_meta"]} &middot; <a href="https://github.com/{a["repo"]}/releases" rel="noopener">{t["all_releases"]}</a></p>'
            f'<details class="tips"><summary>{t["tips"]}</summary>{tips}</details></div>')


def build_home(lang, apps, nim, t):
    cards = "\n".join(card(lang, a, t) for a in apps)
    counts = {}
    for a in apps:
        for x in a["tags"]:
            counts[x] = counts.get(x, 0) + 1
    order = list(TAGS)
    chips = "".join(
        f'<button type="button" class="chip" data-tag="{x}" aria-pressed="false">{esc(tag_label(lang, x))}<span class="n">{counts[x]}</span></button>'
        for x in sorted(counts, key=lambda x: (-counts[x], order.index(x))))
    body = f"""<div class="hero-home"><div class="wrap">
<h1>{t['hero_h1']}</h1>
<p class="lead">{t['hero_lead']}</p>
<form class="search js-only" role="search" action="{url(lang, '')}" method="get" data-count="{esc(t['count'])}" data-empty="{esc(t['empty'])}" data-empty-tags="{esc(t['empty_tags'])}" data-total="{len(apps)}">
<label for="q" class="sr">{t['search_label']}</label>
{ic('search', 'si')}<input id="q" name="q" type="search" autocomplete="off" spellcheck="false" placeholder="{esc(t['search_ph'])}">
<span class="kbd" aria-hidden="true">/</span>
</form>
<p class="muted hint js-only">{t['search_hint']}</p>
</div></div>
<div class="wrap">
<div class="chips js-only" role="group" aria-label="{t['tags_label']}"><button type="button" class="chip" data-tag="" aria-pressed="true">{t['tag_all']}<span class="n">{len(apps)}</span></button>{chips}</div>
<h2 id="apps" class="sr-h">{t['apps_h']}</h2>
<p class="status muted" role="status" aria-live="polite"></p>
<ul class="grid" id="grid">
{cards}
</ul>
<div class="empty" hidden><p></p><button type="button" class="btn" data-reset>{t['reset']}</button></div>
<section class="band nim" aria-labelledby="nim-h" style="{accent_style(nim)}">
<img src="/nimvoro/assets/icon-192.png" width="96" height="96" alt="" loading="lazy">
<div class="nim-t"><h2 id="nim-h">{t['nim_h']}</h2><p>{t['nim_p']}</p>
<div class="actions"><a class="btn primary" href="{url(lang, 'nimvoro/')}">{t['nim_dl']}</a><a class="btn" href="{url(lang, 'nimvoro/')}">{t['nim_more']}</a></div></div>
</section>
<section class="band sup" aria-labelledby="sup-h"><div><h2 id="sup-h">{t['support_h']}</h2><p>{t['support_p']}</p></div>
<a class="btn" href="{DONATE}" rel="noopener">{ic('heart')}{t['support_btn']}</a></section>
</div>"""
    write(out_path(lang, ""), layout(lang, "", t["home_title"], t["home_desc"], body, "home", scripts=("/assets/home.js",)))


def gallery(lang, a, t):
    shots = a["shots"]
    if not shots:
        return ""
    notora = a["id"] == "notora"
    has_pairs = any("light" in s for s in shots)
    items = ""
    first_html = ""
    for i, s in enumerate(shots):
        alt = T[lang].get(f"shot{s['n']}_alt") if notora and f"shot{s['n']}_alt" in T[lang] else fmt(t["shot_alt"], name=a["name"], n=s["n"])
        first = i == 0
        src_d, src_l = (s["dark"], s.get("light")) if first else (s["dark_t"], s.get("light_t"))
        w, h = (s["w"], s["h"]) if first else (s["tw"], s["th"])
        lazy = "" if first else ' loading="lazy"'
        cls_d = "s-dark" if "light" in s else "s-any"
        imgs = f'<img class="{cls_d}" src="{src_d}" width="{w}" height="{h}" alt="{esc(alt)}"{lazy}>'
        if "light" in s:
            imgs += f'<img class="s-light" src="{src_l}" width="{w}" height="{h}" alt="{esc(alt)}"{lazy}>'
        data = f' data-dark="{s["dark"]}" data-w="{s["w"]}" data-h="{s["h"]}" data-alt="{esc(alt)}"'
        if "light" in s:
            data += f' data-light="{s["light"]}"'
        li = f'<li class="{"first" if first else "thumb"}"><a class="shot" href="{s["dark"]}"{data}>{imgs}</a></li>\n'
        if first:
            first_html = li
        else:
            items += li
    seg = ""
    if has_pairs:
        seg = (f'<div class="seg js-only" role="group" aria-label="{t["shots_theme"]}">'
               f'<button type="button" data-mode="light" aria-pressed="false">{t["shots_light"]}</button>'
               f'<button type="button" data-mode="dark" aria-pressed="false">{t["shots_dark"]}</button></div>')
    dialog = (f'<dialog class="lb" aria-label="{t["lb_label"]}"><div class="lb-top"><span class="lb-count" aria-live="polite"></span>'
              f'<button type="button" class="lb-x" aria-label="{t["lb_close"]}">{ic("x")}</button></div>'
              f'<button type="button" class="lb-prev" aria-label="{t["lb_prev"]}">{ic("chevron-left")}</button>'
              f'<img class="lb-img" alt="" width="1600" height="900">'
              f'<button type="button" class="lb-next" aria-label="{t["lb_next"]}">{ic("chevron-right")}</button></dialog>')
    return (f'<section class="shots" id="screenshots" aria-labelledby="h-shots"><div class="sec-head"><h2 id="h-shots">{t["shots_h"]}</h2>{seg}</div>'
            f'<ul class="shot-first">{first_html}</ul>' + (f'<ul class="strip">\n{items}</ul>' if items else '') + f'{dialog}</section>')


def build_app(lang, a, apps, t):
    rel = a["id"] + "/"
    tagline = a["tagline"][lang]
    tags = "".join(f'<a class="chip sm" href="{url(lang, "")}?tag={x}">{esc(tag_label(lang, x))}</a>' for x in a["tags"])
    feats = "".join(f'<li><h3>{esc(f["title"])}</h3><p>{esc(f["text"])}</p></li>' for f in a["features"][lang])
    paras = "".join(f"<p>{esc(p)}</p>" for p in a["description"][lang].split("\n\n") if p.strip())
    wl = "".join(f"<li>{esc(x)}</li>" for x in a["req_win"][lang]) or "<li>Windows 10/11 x64</li>"
    if a["linux_asset"]:
        ll = "".join(f"<li>{esc(x)}</li>" for x in a["req_linux"][lang])
    else:
        ll = f'<li class="muted">{t["req_linux_none"]}</li>'
    req_cls, req_mac = "req", ""
    if a["mac_asset"]:
        ml = "".join(f"<li>{esc(x)}</li>" for x in a["req_mac"][lang])
        req_cls, req_mac = "req three", f'<div><h3>{ic("laptop")}{t["req_mac"]}</h3><ul>{ml}</ul></div>'
    extra = ""
    if a["id"] == "notora":
        extra = (f'<section class="sec" aria-labelledby="h-obs"><h2 id="h-obs">{t["n_obs_h"]}</h2><p>{t["n_obs_p"]}</p></section>'
                 f'<section class="sec" aria-labelledby="h-legal"><h2 id="h-legal">{t["legal_h"]}</h2><ul class="links">'
                 f'<li><a href="{url(lang, "notora/privacy/")}">{t["n_privacy"]}</a></li><li><a href="{url(lang, "notora/terms/")}">{t["n_terms"]}</a></li>'
                 f'<li><a href="{ISSUES_NOTORA}" rel="noopener">{t["n_issues"]}</a></li></ul></section>')
    via = ""
    if a["id"] != "nimvoro":
        via = (f'<section class="band via" aria-labelledby="h-via"><div><h2 id="h-via">{t["via_h"]}</h2><p>{t["via_p"]}</p></div>'
               f'<a class="btn" href="{url(lang, "nimvoro/")}">{t["via_btn"]}</a></section>')
    others = sorted((o for o in apps if o["id"] != a["id"]),
                    key=lambda o: (-len(set(o["tags"]) & set(a["tags"])), o["name"]))[:3]
    more = "".join(card(lang, o, t, search=False) for o in others)
    first_shot = f"{SITE}{a['shots'][0]['dark']}" if a["shots"] else f"{SITE}/{a['id']}/assets/icon-192.png"
    body = f"""<div class="app-hero"><div class="wrap">
<nav class="crumbs" aria-label="{t['crumb_label']}"><a href="{url(lang, '')}">{t['crumb_apps']}</a>{ic('chevron-right', 'sep')}<span aria-current="page">{esc(a['name'])}</span></nav>
<div class="hero-grid">
<div class="hero-main">
<img class="app-icon" src="/{a['id']}/assets/icon-192.png" width="96" height="96" alt="">
<div><h1>{esc(a['name'])}</h1><p class="lead">{esc(tagline)}</p>
<div class="chips" aria-label="{t['tags_of']}">{tags}</div></div></div>
<div class="dl-panel">{dl_block(lang, a, t)}
<p class="dl-links"><a href="https://github.com/{a['repo']}" rel="noopener">{ic('code-xml')}{t['source']}</a></p></div>
</div></div></div>
<div class="wrap page">
{gallery(lang, a, t)}
<section class="sec" aria-labelledby="h-feat"><h2 id="h-feat">{t['feat_h']}</h2><ul class="feats">{feats}</ul></section>
<section class="sec prose" aria-labelledby="h-about"><h2 id="h-about">{t['about_h']}</h2>{paras}</section>
<section class="sec" aria-labelledby="h-req"><h2 id="h-req">{t['req_h']}</h2>
<div class="{req_cls}"><div><h3>{ic('monitor')}{t['req_win']}</h3><ul>{wl}</ul></div><div><h3>{ic('terminal')}{t['req_linux']}</h3><ul>{ll}</ul></div>{req_mac}</div></section>
{extra}{via}
<section class="sec" aria-labelledby="h-more"><h2 id="h-more">{t['more_h']}</h2><ul class="grid">{more}</ul></section>
</div>"""
    scripts = ("/assets/gallery.js",) if a["shots"] else ()
    title = (t["nimvoro_title"] if a["id"] == "nimvoro" else fmt(t["page_title"], name=a["name"], tagline=tagline)) + ("" if a["id"] == "nimvoro" else "")
    write(out_path(lang, a["id"]), layout(lang, rel, title, tagline + ". " + a["description"][lang].split("\n\n")[0][:140].rsplit(" ", 1)[0] + "…",
                                          body, "app", body_style=accent_style(a), og_image=first_shot, scripts=scripts))


def build_doc(lang, rel, title, htmltext, crumb_name, t):
    body = f"""<div class="wrap narrow doc page"><nav class="crumbs" aria-label="{t['crumb_label']}"><a href="{url(lang, '')}">{t['crumb_apps']}</a>{ic('chevron-right', 'sep')}<a href="{url(lang, 'notora/')}">Notora</a>{ic('chevron-right', 'sep')}<span aria-current="page">{crumb_name}</span></nav>
{htmltext}</div>"""
    write(out_path(lang, rel), layout(lang, rel + "/", title, title, body, "doc", body_style=accent_style({"accent": ["#d65ce0", "#9b2aa6"]})))


def build_404(t):
    body = (f'<div class="wrap narrow page nf"><h1>{t["nf_h"]}</h1><p class="lead">{t["nf_p"]}</p>'
            f'<form class="search" role="search" action="/" method="get"><label for="q" class="sr">{t["search_label"]}</label>'
            f'{ic("search", "si")}<input id="q" name="q" type="search" autocomplete="off" placeholder="{esc(t["nf_search"])}"></form>'
            f'<div class="actions"><a class="btn primary" href="/">{t["foot_apps"]}</a></div></div>')
    write(ROOT / "404.html", layout("en", "", t["nf_h"], t["nf_h"], body, "nf", alts=False))


def redirect(lang, to):
    return (f'<!DOCTYPE html>\n<html lang="{lang}">\n<head>\n<meta charset="utf-8">\n<meta http-equiv="refresh" content="0; url={to}">\n'
            f'<link rel="canonical" href="{SITE}{to}">\n<title>Chronex Launcher</title>\n</head>\n<body>\n<p><a href="{to}">Chronex Launcher</a></p>\n</body>\n</html>\n')


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apps-root", default=r"E:\OwnLauncher\projects")
    ap.add_argument("--catalog", default=r"E:\OwnLauncher\nimvoro\catalog.json")
    ap.add_argument("--launcher-icon", default=r"E:\OwnLauncher\nimvoro\src-tauri\icons\128x128@2x.png")
    ap.add_argument("--launcher-shots", default=r"E:\OwnLauncher\nimvoro\docs\screenshots")
    args = ap.parse_args()

    apps = sorted(load_apps(args), key=lambda a: a["name"].lower())
    nim = nimvoro_app(args)
    allapps = apps + [nim]
    for lang in LANGS:
        t = tr(lang)
        build_home(lang, apps, nim, t)
        for a in allapps:
            if not a.get("external"):
                build_app(lang, a, [o for o in apps], t)
        build_doc(lang, "notora/privacy", T[lang]["p_title"], PRIVACY[lang], T[lang]["n_privacy"], t)
        build_doc(lang, "notora/terms", T[lang]["t_title"], TERMS[lang], T[lang]["n_terms"], t)
    build_404(tr("en"))
    # the launcher's pages were at /ru/chronex/ before; search engines know those addresses
    for lang, to in LAUNCHER_SITE.items():
        if lang != "en":
            write(out_path(lang, "chronex"), redirect(lang, to))

    # remove files of the previous design
    for old in (ROOT / "assets" / "favicon.png", ROOT / "assets" / "nimvoro.png"):
        if old.exists():
            old.unlink()
    shutil.rmtree(ROOT / "assets" / "apps", ignore_errors=True)

    rels = [""] + [a["id"] + "/" for a in allapps if not a.get("external")] + ["notora/privacy/", "notora/terms/"]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
    for rel in rels:
        for lang in LANGS:
            sm += f"<url><loc>{SITE}{url(lang, rel)}</loc>"
            for l in LANGS:
                sm += f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{url(l, rel)}"/>'
            sm += f'<xhtml:link rel="alternate" hreflang="x-default" href="{SITE}{url("en", rel)}"/></url>\n'
    sm += "</urlset>\n"
    write(ROOT / "sitemap.xml", sm)
    print(f"built {len(allapps)} apps, {len(LANGS)} languages")


if __name__ == "__main__":
    main()
