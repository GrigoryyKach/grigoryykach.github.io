#!/usr/bin/env python3
"""Offline checks for the built site.

    python tools/check.py

Pages: every internal link, asset and anchor exists, ids are unique, tags are balanced, every <img> has alt, width and
height, nothing loads from an external host and links leave only to GitHub, donatello and the policy links of the
privacy page, no e-mail address, a page is at most 300 KB. Apps: every app of the catalog has 2-4 known tags with en/ru/uk
labels, the first tag is its category, release asset names carry no version number, each language has a page for it.
Colours: text and button pairs of the tokens and of every app accent reach 4.5:1. Files: screenshots are at most 350 KB,
site.js at most 3 KB.
"""
import argparse
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

sys.path.insert(0, str(Path(__file__).parent))
from colors import accent_vars, contrast  # noqa: E402
import build  # noqa: E402
from content import LANGS  # noqa: E402
from tags import TAGS, APP_TAGS, CATEGORY_TAG, AUTO_TAGS  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "area", "base", "col", "embed", "wbr"}
LINK_HOSTS = {"github.com", "donatello.to", "grigoryykach.github.io", "developers.google.com", "myaccount.google.com",
              "drive.google.com", "docs.github.com"}
errors = []


class P(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.page, self.stack, self.ids, self.refs, self.size_imgs = page, [], set(), [], 0

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                errors.append(f"{self.page}: duplicate id {a['id']}")
            self.ids.add(a["id"])
        if tag == "img":
            for k in ("alt", "width", "height"):
                if k not in a:
                    errors.append(f"{self.page}: img without {k} {a.get('src')}")
        if tag == "script" and "src" in a and a["src"].startswith("http"):
            errors.append(f"{self.page}: external script {a['src']}")
        for k in ("href", "src"):
            if k in a:
                self.refs.append((tag, k, a[k]))
        if tag not in VOID:
            self.stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        self.handle_starttag(tag, attrs)
        if tag not in VOID and self.stack:
            self.stack.pop()

    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack or self.stack[-1] != tag:
            errors.append(f"{self.page}: unexpected </{tag}> (open: {self.stack[-3:]})")
            if tag in self.stack:
                while self.stack.pop() != tag:
                    pass
        else:
            self.stack.pop()


def resolve(page, ref):
    path = unquote(urlparse(ref).path)
    p = ROOT / path.lstrip("/") if path.startswith("/") else (page.parent / path)
    if p.is_dir():
        p = p / "index.html"
    return p


def check_pages():
    # chronex/ is Chronex Launcher's own site, built and tested in its repository and copied here by tools/chronex.py
    pages = [p for p in sorted(ROOT.rglob("*.html")) if ".git" not in p.parts and p.relative_to(ROOT).parts[0] != "chronex"]
    parsed, n = {}, 0
    for pg in pages:
        text = pg.read_text(encoding="utf-8")
        if not text.startswith("<!DOCTYPE html>"):
            errors.append(f"{pg}: no doctype")
        if not re.search(r"<html lang=\"[a-z]{2}\"", text):
            errors.append(f"{pg}: no lang")
        if len(text.encode("utf-8")) > 300 * 1024:
            errors.append(f"{pg}: page is {len(text) // 1024} KB, the limit is 300 KB")
        pr = P(pg.relative_to(ROOT))
        pr.feed(text)
        if pr.stack:
            errors.append(f"{pg}: unclosed {pr.stack}")
        if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", text):
            errors.append(f"{pg}: looks like an e-mail address")
        parsed[pg] = pr
    for pg, pr in parsed.items():
        for tag, k, ref in pr.refs:
            u = urlparse(ref)
            if u.scheme in ("http", "https"):
                if u.netloc == "grigoryykach.github.io":
                    n += 1
                    if not resolve(pg, u.path or "/").exists():
                        errors.append(f"{pr.page}: broken absolute link {ref}")
                    continue
                if tag != "a":
                    errors.append(f"{pr.page}: external load {ref}")
                elif u.netloc not in LINK_HOSTS:
                    errors.append(f"{pr.page}: link to a host outside the allowed list {ref}")
                continue
            if u.scheme in ("mailto", "tel", "javascript") or ref.startswith("#"):
                if u.scheme == "mailto":
                    errors.append(f"{pr.page}: mailto link {ref}")
                if ref.startswith("#") and ref[1:] and ref[1:] not in pr.ids:
                    errors.append(f"{pr.page}: missing anchor {ref}")
                continue
            t = resolve(pg, ref)
            n += 1
            if not t.exists():
                errors.append(f"{pr.page}: broken link {ref}")
            elif u.fragment and t.suffix == ".html" and t in parsed and u.fragment not in parsed[t].ids:
                errors.append(f"{pr.page}: missing anchor {ref}")
    for f in ("site.css", "site.js", "home.js", "gallery.js"):
        text = (ROOT / "assets" / f).read_text(encoding="utf-8")
        if f.endswith(".css"):
            for m in re.finditer(r"url\(\"?([^)\"]+)\"?\)", text):
                n += 1
                if m.group(1).startswith("http") or not (ROOT / m.group(1).lstrip("/")).exists():
                    errors.append(f"{f}: bad url {m.group(1)}")
        elif re.search(r"https?://", text):
            errors.append(f"{f}: contains an absolute URL")
    if (ROOT / "assets" / "site.js").stat().st_size > 3 * 1024:
        errors.append("assets/site.js is over 3 KB")
    return len(pages), n


def check_apps(args):
    for tid, labels in TAGS.items():
        for l in LANGS:
            if not labels.get(l):
                errors.append(f"tag {tid}: no {l} label")
    apps = build.load_apps(args, process=False)
    for a in apps:
        mt = APP_TAGS.get(a["id"])
        if not mt:
            errors.append(f"{a['id']}: no tags in tools/tags.py (APP_TAGS)")
            continue
        if not 2 <= len(mt) <= 4:
            errors.append(f"{a['id']}: needs 2-4 tags, has {len(mt)}")
        for x in mt:
            if x not in TAGS:
                errors.append(f"{a['id']}: tag {x} is not in the vocabulary")
            if x in AUTO_TAGS:
                errors.append(f"{a['id']}: tag {x} is added automatically, remove it from APP_TAGS")
        cat = CATEGORY_TAG.get(a["category"])
        if cat is None:
            errors.append(f"{a['id']}: category {a['category']!r} has no tag in CATEGORY_TAG")
        elif mt[0] != cat:
            errors.append(f"{a['id']}: the first tag must be the category tag {cat!r}, got {mt[0]!r}")
        v = accent_vars(a["accent"][0], a["accent"][1])
        for i, (bg, card) in enumerate((("#fafafa", "#ffffff"), ("#141415", "#19191b"))):
            if contrast(v["fill"][i], v["on"][i]) < 4.5:
                errors.append(f"{a['id']}: button text contrast {contrast(v['fill'][i], v['on'][i]):.2f} < 4.5")
            for b in (bg, card):
                if contrast(v["text"][i], b) < 4.5:
                    errors.append(f"{a['id']}: accent text contrast {contrast(v['text'][i], b):.2f} < 4.5")
        if a.get("external"):
            for lang in LANGS:
                if not (ROOT / a["href"][lang].lstrip("/") / "index.html").exists():
                    errors.append(f"{a['id']}: no {lang} site, run tools/chronex.py")
            continue
        for key in ("win_asset", "linux_asset", "mac_asset"):
            name = a.get(key)
            if name and re.search(r"\d+\.\d+", name):
                errors.append(f"{a['id']}: release asset {name!r} has a version number; releases/latest/download/<asset> needs a stable name")
        for lang in LANGS:
            rel = f"{a['id']}/index.html"
            p = ROOT / rel if lang == "en" else ROOT / lang / rel
            if not p.exists():
                errors.append(f"{a['id']}: no {lang} page")
            elif (a["mac_url"] or "") not in (html := p.read_text(encoding="utf-8")) or ("dl-mac" in html) != bool(a["mac_url"]):
                errors.append(f"{a['id']}: {lang} page does not match the manifest's macOS build, run tools/build.py")
    sm = (ROOT / "sitemap.xml").read_text(encoding="utf-8")
    for a in [a for a in apps if not a.get("external")] + [{"id": "nimvoro"}]:
        if f"/{a['id']}/</loc>" not in sm:
            errors.append(f"{a['id']}: missing from sitemap.xml")
    for f in ROOT.rglob("*.webp"):
        if f.stat().st_size > 350 * 1024:
            errors.append(f"{f.relative_to(ROOT)}: {f.stat().st_size // 1024} KB, the limit is 350 KB")
    return len(apps)


def check_tokens():
    css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
    tok = {m.group(1): (m.group(2), m.group(3)) for m in re.finditer(r"--([\w-]+):\s*light-dark\((#[0-9a-f]{6}),\s*(#[0-9a-f]{6})\)", css)}
    pairs = [("text", "bg"), ("text", "card"), ("text-2", "bg"), ("text-2", "card"), ("text-2", "raised"), ("muted", "bg"), ("muted", "card"),
             ("muted", "raised"), ("accent-text", "bg"), ("accent-text", "card")]
    for i, scheme in enumerate(("light", "dark")):
        for fg, bg in pairs:
            c = contrast(tok[fg][i], tok[bg][i])
            if c < 4.5:
                errors.append(f"site.css {scheme}: {fg} on {bg} is {c:.2f}:1, below 4.5:1")
        c = contrast("#ffffff", tok["accent"][i])
        if c < 4.5:
            errors.append(f"site.css {scheme}: white on --accent is {c:.2f}:1, below 4.5:1")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--apps-root", default=r"E:\OwnLauncher\projects")
    ap.add_argument("--catalog", default=r"E:\OwnLauncher\nimvoro\catalog.json")
    args = ap.parse_args()
    pages, refs = check_pages()
    napps = check_apps(args)
    check_tokens()
    print(f"{pages} pages, {refs} local references, {napps} catalog apps checked")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
