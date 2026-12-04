#!/usr/bin/env python3
"""Offline checks for the built site: every internal link and asset exists, ids are unique,
tags are balanced, and nothing loads from an external host.

    python tools/check.py
"""
import re
import sys
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse, unquote

ROOT = Path(__file__).resolve().parent.parent
VOID = {"meta", "link", "img", "br", "hr", "input", "source", "area", "base", "col", "embed", "wbr"}
errors = []


class P(HTMLParser):
    def __init__(self, page):
        super().__init__(convert_charrefs=True)
        self.page, self.stack, self.ids, self.refs, self.ext_loads = page, [], set(), [], []

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if "id" in a:
            if a["id"] in self.ids:
                errors.append(f"{self.page}: duplicate id {a['id']}")
            self.ids.add(a["id"])
        if tag == "img" and "alt" not in a:
            errors.append(f"{self.page}: img without alt {a.get('src')}")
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


def main():
    pages = sorted(ROOT.rglob("*.html"))
    pages = [p for p in pages if ".git" not in p.parts]
    parsed = {}
    for pg in pages:
        text = pg.read_text(encoding="utf-8")
        if not text.startswith("<!DOCTYPE html>"):
            errors.append(f"{pg}: no doctype")
        if not re.search(r"<html lang=\"[a-z]{2}\"", text):
            errors.append(f"{pg}: no lang")
        pr = P(pg.relative_to(ROOT))
        pr.feed(text)
        if pr.stack:
            errors.append(f"{pg}: unclosed {pr.stack}")
        parsed[pg] = pr
    n = 0
    for pg, pr in parsed.items():
        for tag, k, ref in pr.refs:
            u = urlparse(ref)
            if u.scheme in ("http", "https"):
                if tag in ("link", "img", "script", "source") and u.netloc not in ("",):
                    # <link rel=alternate/canonical> point to this site; others would be an external load
                    if not (tag == "link" and u.netloc == "grigoryykach.github.io"):
                        errors.append(f"{pr.page}: external load {ref}")
                if u.netloc == "grigoryykach.github.io":
                    t = resolve(pg, u.path or "/")
                    n += 1
                    if not t.exists():
                        errors.append(f"{pr.page}: broken absolute link {ref}")
                continue
            if u.scheme in ("mailto", "tel", "javascript") or ref.startswith("#"):
                if u.scheme == "mailto":
                    errors.append(f"{pr.page}: mailto link {ref}")
                continue
            t = resolve(pg, ref)
            n += 1
            if not t.exists():
                errors.append(f"{pr.page}: broken link {ref}")
            elif u.fragment and t.suffix == ".html":
                if u.fragment not in parsed.get(t, P(t)).ids and t in parsed:
                    errors.append(f"{pr.page}: missing anchor {ref}")
    css = (ROOT / "assets" / "site.css").read_text(encoding="utf-8")
    for m in re.finditer(r"url\(\"?([^)\"]+)\"?\)", css):
        n += 1
        if m.group(1).startswith("http") or not (ROOT / m.group(1).lstrip("/")).exists():
            errors.append(f"site.css: bad url {m.group(1)}")
    emails = [p for p in pages if re.search(r"[\w.+-]+@[\w-]+\.[\w.]+", p.read_text(encoding="utf-8"))]
    for p in emails:
        errors.append(f"{p}: looks like an e-mail address")
    print(f"{len(pages)} pages, {n} local references checked")
    if errors:
        print("\n".join(errors))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
