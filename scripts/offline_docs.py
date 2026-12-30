"""Keep Material's file:// search shim inside the distributable manual."""

from __future__ import annotations

import os
from pathlib import Path

from mkdocs.config.defaults import MkDocsConfig

_REMOTE_SHIM = "https://unpkg.com/iframe-worker/shim"
_SHIM = Path("assets/javascripts/iframe-worker-shim.js")


def on_post_build(config: MkDocsConfig) -> None:
    """Rewrite Material's CDN URL to the vendored, MIT-licensed search shim."""
    site = Path(config.site_dir)
    shim = site / _SHIM
    if not shim.is_file():
        raise FileNotFoundError(f"Offline search asset is missing: {shim}")
    for page in site.rglob("*.html"):
        html = page.read_text(encoding="utf-8")
        if _REMOTE_SHIM in html:
            relative = Path(os.path.relpath(shim, start=page.parent)).as_posix()
            page.write_text(html.replace(_REMOTE_SHIM, relative), encoding="utf-8")
