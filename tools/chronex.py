#!/usr/bin/env python3
"""Builds Chronex Launcher's site from its checkout and puts it in chronex/, replacing what was there.

    python tools/chronex.py [launcher checkout]
"""
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
launcher = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT.parent / "chronex_launcher"

with tempfile.TemporaryDirectory() as tmp:
    out = Path(tmp) / "site"
    subprocess.run(["node", str(launcher / "site" / "build.mjs")], env={**os.environ, "OUT": str(out)}, check=True)
    if not (out / "index.html").exists():
        sys.exit("the build left no index.html, chronex/ is untouched")
    shutil.rmtree(ROOT / "chronex", ignore_errors=True)
    shutil.copytree(out, ROOT / "chronex")
print("chronex/ updated")
