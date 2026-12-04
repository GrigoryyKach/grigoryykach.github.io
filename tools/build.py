#!/usr/bin/env python3
"""Generates the static pages of the author site (run locally; nothing here is needed at runtime).

    python tools/build.py

Reads nimvoro/catalog.json and each app's nimvoro.json (tagline, icon, i18n) from the sibling
checkouts in E:/OwnLauncher (override with --apps-root and --catalog), copies Notora's icon and
screenshots, resizes the app icons, and writes index.html pages for en (/), ru (/ru/) and uk (/uk/),
plus 404.html and sitemap.xml. Needs Python 3 and Pillow.
"""
import argparse
import json
import os
import shutil
import sys
from pathlib import Path

from PIL import Image

sys.path.insert(0, str(Path(__file__).parent))
from content import LANGS, T, PRIVACY, TERMS, SITE, REPO_NOTORA, ISSUES_NOTORA, RELEASES_NOTORA, DONATE, LAUNCHER_REPO, esc  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
# catalog id -> folder under the apps root (when it differs from id with "_")
FOLDERS = {"fps-overlay": "FPS_counter", "chronex": "Chronex/desktop"}
# Fallback taglines for apps whose manifest is not checked out locally.
FALLBACK = {
    "chronex": {"en": "Chronex for the desktop", "ru": "Chronex для компьютера", "uk": "Chronex для комп’ютера"},
}


def prefix(lang):
    return "" if lang == "en" else "/" + lang


def url(lang, rel):
    return prefix(lang) + "/" + rel


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8", newline="\n")


def layout(lang, rel, title, desc, body, cls="", with_alternates=True):
    t = T[lang]
    alts = ""
    if with_alternates:
        for l in LANGS:
            alts += f'<link rel="alternate" hreflang="{l}" href="{SITE}{url(l, rel)}">\n'
        alts += f'<link rel="alternate" hreflang="x-default" href="{SITE}{url("en", rel)}">\n'
        alts += f'<link rel="canonical" href="{SITE}{url(lang, rel)}">\n'
    switch = ""
    if with_alternates:
        for l in LANGS:
            cur = ' aria-current="true"' if l == lang else ""
            switch += f'<a href="{url(l, rel)}" hreflang="{l}" lang="{l}"{cur}>{T[l]["name"]}</a>'
    return f"""<!DOCTYPE html>
<html lang="{lang}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="color-scheme" content="light dark">
{alts}<link rel="icon" type="image/png" href="/assets/favicon.png">
<link rel="stylesheet" href="/assets/site.css">
</head>
<body class="{cls}">
<a class="skip" href="#main">{t['skip']}</a>
<header class="top"><div class="wrap">
<a class="brand" href="{url(lang, '')}">Grigoryy Kach <span>/ {t['brand_sub']}</span></a>
<nav class="langs" aria-label="{t['lang_label']}">{switch}</nav>
</div></header>
<main id="main"><div class="wrap{' narrow' if 'doc' in cls else ''}">
{body}
</div></main>
<footer class="bottom"><div class="wrap">
<span>{t['footer_left']}</span>
<span><a href="{DONATE}" rel="noopener">{t['support_link']}</a> &middot; <a href="https://github.com/GrigoryyKach" rel="noopener">GitHub</a></span>
</div></footer>
</body>
</html>
"""


def load_apps(apps_root, catalog_path):
    catalog = json.loads(Path(catalog_path).read_text(encoding="utf-8"))
    apps = []
    icons_dir = ROOT / "assets" / "apps"
    icons_dir.mkdir(parents=True, exist_ok=True)
    for row in catalog:
        cid, repo = row["id"], row["repo"]
        folder = FOLDERS.get(cid, cid.replace("-", "_"))
        mpath = Path(apps_root) / folder / "nimvoro.json"
        app = {"id": cid, "repo": repo, "name": cid, "tagline": {}, "icon": None}
        if mpath.exists():
            m = json.loads(mpath.read_text(encoding="utf-8"))
            app["name"] = m["name"]
            app["tagline"] = {"en": m["tagline"], **{l: m.get("i18n", {}).get(l, {}).get("tagline", m["tagline"]) for l in LANGS if l != "en"}}
            ipath = mpath.parent / m.get("icon", "assets/icon.png")
            if ipath.exists():
                im = Image.open(ipath).convert("RGBA")
                im.thumbnail((96, 96), Image.LANCZOS)
                im.save(icons_dir / f"{cid}.png", optimize=True)
                app["icon"] = f"/assets/apps/{cid}.png"
        else:
            app["name"] = cid.replace("-", " ").title()
            app["tagline"] = FALLBACK.get(cid, {l: "" for l in LANGS})
        apps.append(app)
    return apps


def card(lang, a, featured=False):
    t = T[lang]
    icon = f'<img src="{a["icon"]}" width="44" height="44" alt="" loading="lazy">' if a["icon"] else ""
    if a.get("page"):
        href, ext, tag = url(lang, a["page"]), "", t["tag_page"]
    else:
        href, ext, tag = f'https://github.com/{a["repo"]}', ' rel="noopener"', t["tag_github"]
    cls = "card feat" if featured else "card"
    return (f'<li><div class="{cls}">{icon}<div><h3><a href="{href}"{ext}>{esc(a["name"])}</a></h3>'
            f'<p>{esc(a["tagline"].get(lang, ""))}</p><span class="tag">{tag}</span></div></div></li>')


def build_home(lang, apps, launcher_icon):
    t = T[lang]
    cards = "\n".join(card(lang, a, a["id"] == "notora") for a in apps)
    body = f"""<h1>{t['home_h1']}</h1>
<p class="lead">{t['home_lead']}</p>
<h2>{t['launcher_h']}</h2>
<div class="panel hero">
<img class="icon" src="{launcher_icon}" width="96" height="96" alt="">
<div><h3 style="margin-top:0">NIMVORO</h3><p>{t['launcher_p']}</p>
<div class="actions" style="margin-top:8px"><a class="btn primary" href="https://github.com/{LAUNCHER_REPO}/releases/latest" rel="noopener">{t['launcher_btn']}</a>
<a class="btn" href="https://github.com/{LAUNCHER_REPO}" rel="noopener">{t['source']}</a></div></div>
</div>
<h2>{t['apps_h']}</h2>
<ul class="cards">
{cards}
</ul>
<h2>{t['support_h']}</h2>
<p>{t['support_p']} <a href="{DONATE}" rel="noopener">{DONATE.replace('https://', '')}</a></p>"""
    write(out_path(lang, ""), layout(lang, "", t["home_title"], t["home_desc"], body))


def out_path(lang, rel):
    base = ROOT if lang == "en" else ROOT / lang
    return base / rel / "index.html"


def build_notora(lang, manifest):
    t = T[lang]
    i18n = manifest.get("i18n", {}).get(lang, {})
    tagline = i18n.get("tagline", manifest["tagline"])
    feats = i18n.get("features", manifest["features"])
    shots = [("1.png", t["shot1"]), ("2.png", t["shot2"]), ("3.png", t["shot3"])]
    rows = ""
    # pair the screenshots with the features they show: editor, search, properties
    main_idx = [0, 2, 3]
    for f, (img, alt) in zip([feats[i] for i in main_idx], shots):
        rows += (f'<div class="feature"><div class="ftext"><h3>{esc(f["title"])}</h3><p>{esc(f["text"])}</p></div>'
                 f'<img src="/notora/assets/{img}" width="1306" height="833" alt="{esc(alt)}" loading="lazy"></div>\n')
    more = "".join(f'<div><h3>{esc(f["title"])}</h3><p>{esc(f["text"])}</p></div>' for f in (feats[1], *feats[4:6]))
    body = f"""<p class="crumbs"><a href="{url(lang, '')}">{t['crumb_home']}</a> / Notora</p>
<div class="hero"><img class="icon" src="/notora/assets/icon.png" width="96" height="96" alt="">
<div><h1>Notora</h1><p class="lead" style="margin:0">{esc(tagline)}</p></div></div>
<div class="actions"><a class="btn primary" href="{RELEASES_NOTORA}" rel="noopener">{t['n_download']}</a>
<a class="btn" href="{REPO_NOTORA}" rel="noopener">{t['source']}</a>
<a class="btn" href="{url(lang, 'notora/privacy/')}">{t['n_privacy']}</a></div>
<p class="muted" style="margin-top:10px">{t['n_platforms']}</p>
<h2>{t['n_why']}</h2>
<div class="features">
{rows}</div>
<div class="more">{more}</div>
<h2>{t['n_obs_h']}</h2>
<p>{t['n_obs_p']}</p>
<h2>{t['n_links_h']}</h2>
<ul>
<li><a href="{url(lang, 'notora/privacy/')}">{t['n_privacy']}</a></li>
<li><a href="{url(lang, 'notora/terms/')}">{t['n_terms']}</a></li>
<li><a href="{REPO_NOTORA}" rel="noopener">{t['n_source']}</a></li>
<li><a href="{ISSUES_NOTORA}" rel="noopener">{t['n_issues']}</a></li>
</ul>"""
    write(out_path(lang, "notora"), layout(lang, "notora/", t["n_title"], tagline, body, "app-notora"))


def build_doc(lang, rel, title, html, crumb_name):
    t = T[lang]
    body = f"""<p class="crumbs"><a href="{url(lang, '')}">{t['crumb_home']}</a> / <a href="{url(lang, 'notora/')}">Notora</a> / {crumb_name}</p>
{html}"""
    write(out_path(lang, rel), layout(lang, rel + "/", title, title, body, "app-notora doc"))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apps-root", default=r"E:\OwnLauncher\projects")
    ap.add_argument("--catalog", default=r"E:\OwnLauncher\nimvoro\catalog.json")
    ap.add_argument("--launcher-icon", default=r"E:\OwnLauncher\nimvoro\src-tauri\icons\128x128.png")
    args = ap.parse_args()

    nm_path = Path(args.apps_root) / "notora" / "nimvoro.json"
    manifest = json.loads(nm_path.read_text(encoding="utf-8"))
    src_assets = nm_path.parent / "assets"

    # Notora assets
    dst = ROOT / "notora" / "assets"
    dst.mkdir(parents=True, exist_ok=True)
    for n in ("1.png", "2.png", "3.png"):
        shutil.copyfile(src_assets / "screenshots" / n, dst / n)
    ic = Image.open(src_assets / "icon.png").convert("RGBA")
    ic.thumbnail((192, 192), Image.LANCZOS)
    ic.save(dst / "icon.png", optimize=True)
    fav = ic.copy()
    fav.thumbnail((64, 64), Image.LANCZOS)
    fav.save(ROOT / "assets" / "favicon.png", optimize=True)
    li = Image.open(args.launcher_icon).convert("RGBA")
    li.thumbnail((192, 192), Image.LANCZOS)
    li.save(ROOT / "assets" / "nimvoro.png", optimize=True)

    apps = load_apps(args.apps_root, args.catalog)
    if not any(a["id"] == "notora" for a in apps):
        apps.insert(0, {"id": "notora", "repo": "GrigoryyKach/notora", "name": "Notora", "tagline": {}, "icon": None})
    notora = next(a for a in apps if a["id"] == "notora")
    notora["page"] = "notora/"
    notora["icon"] = "/notora/assets/icon.png"
    notora["tagline"] = {l: manifest.get("i18n", {}).get(l, {}).get("tagline", manifest["tagline"]) for l in LANGS}
    apps = [notora] + [a for a in apps if a["id"] != "notora"]

    for lang in LANGS:
        build_home(lang, apps, "/assets/nimvoro.png")
        build_notora(lang, manifest)
        build_doc(lang, "notora/privacy", T[lang]["p_title"], PRIVACY[lang], T[lang]["n_privacy"])
        build_doc(lang, "notora/terms", T[lang]["t_title"], TERMS[lang], T[lang]["n_terms"])

    t = T["en"]
    body404 = f'<h1>{t["nf_h"]}</h1><p class="lead">{t["nf_p"]}</p><div class="actions"><a class="btn primary" href="/">{t["crumb_home"]}</a></div>'
    write(ROOT / "404.html", layout("en", "", t["nf_h"], t["nf_h"], body404, with_alternates=False))

    urls = []
    for lang in LANGS:
        for rel in ("", "notora/", "notora/privacy/", "notora/terms/"):
            urls.append(SITE + url(lang, rel))
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    sm += "".join(f"<url><loc>{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write(ROOT / "sitemap.xml", sm)
    print(f"built {len(apps)} apps, {len(LANGS)} languages")


if __name__ == "__main__":
    main()
