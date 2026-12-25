# grigoryykach.github.io

The author site: a home page for the apps by Grigoryy Kach, a project page for Notora, and Notora's privacy policy and terms (needed by Google's OAuth consent screen). It is served by GitHub Pages at `https://grigoryykach.github.io/`.

Static HTML and CSS plus a small self-hosted script for search, theme and the download button. No build step on the server, no frameworks, no trackers, no external requests, no cookies and no external fonts or CDNs. IBM Plex is self-hosted (SIL Open Font License, `assets/fonts/OFL.txt`).

## Pages

| Path | Page |
|---|---|
| `/` | Home: search by name and tag, tag filters, app grid, NIMVORO, support |
| `/<id>/` | One page per app of `catalog.json` and `/nimvoro/`: download button, screenshots, features, requirements |
| `/chronex/` | Chronex Launcher's own site (all three languages, its own sitemap), built in its repository |
| `/notora/privacy/`, `/notora/terms/` | Notora privacy policy and terms (URLs are used by Google's OAuth consent screen) |
| `/ru/...`, `/uk/...` | The same pages in Russian and Ukrainian (English is the binding version) |
| `/404.html` | Not found, with a search box that opens the home page search |

## Download button

Release assets have no version in their names, so `https://github.com/<repo>/releases/latest/download/<asset>` always points at the newest release and the site never needs a rebuild after a release. `assets/site.js` picks Windows, Linux or macOS from the browser; without JavaScript all links are shown. A macOS button (Apple Silicon) appears only for apps whose manifest lists `macos`, and for NIMVORO (`NIMVORO_MAC` in `tools/build.py`); publish such pages only after the releases carry the macOS files. NIMVORO's Windows installer still carries the version in its name, so its button opens `releases/latest`; after the first launcher release that ships `NIMVORO-win-x64-installer.exe`, set `NIMVORO_WIN_STABLE = "NIMVORO-win-x64-installer.exe"` in `tools/build.py` and rebuild.

## Regenerate the pages

The generated HTML is committed; the script is not needed at runtime.

```
pip install pillow
python tools/build.py
python tools/check.py
```

`tools/build.py` reads `nimvoro/catalog.json` and every app's `nimvoro.json` from the sibling checkouts (an app without one is read from its `main` branch on GitHub) (`--apps-root`, `--catalog`, `--launcher-icon` override the paths), converts screenshots to WebP, and writes all pages. Tags are in `tools/tags.py`, texts in `tools/strings.py` and `tools/content.py`, the mark and favicons come from `tools/favicon.py`, interface icons are Lucide (ISC) in `tools/lucide/`.

`tools/check.py` fails on: broken links or anchors, an `<img>` without alt, width or height, external loads or links outside GitHub and donatello, a page over 300 KB, a screenshot over 350 KB, an app without 2-4 known tags with en/ru/uk labels, a first tag that is not the category, a release asset name with a version number, text or button colours under 4.5:1.

## Chronex Launcher

`chronex/` is not written by `build.py`: it is the launcher's own site. To update it, run one command (needs Node and `npm ci` done in the launcher's checkout, `../chronex_launcher` unless a path is given):

```
python tools/chronex.py [launcher checkout]
```

It builds the site and replaces everything in `chronex/`, so files that are gone there are gone here too. In the catalog the launcher is `chronex-launcher`; `build.py` gives it a card that leads to `/chronex/`, and writes redirect pages at `/ru/chronex/` and `/uk/chronex/`, the old addresses.

## Preview locally

```
python -m http.server 8000
```

Open `http://localhost:8000/`. Paths are root-relative, so serve the repository folder as the site root.

## Licence

MIT, as in the apps; see `LICENSE`. The fonts are under the SIL Open Font License 1.1. App names, icons and screenshots belong to their projects.
