"""Include the Robot reference and keep the manual usable from file://."""

from __future__ import annotations

import os
import re
from pathlib import Path

from mkdocs.config.defaults import MkDocsConfig
from mkdocs.structure.files import File, Files

_REMOTE_SHIM = "https://unpkg.com/iframe-worker/shim"
_SHIM = Path("assets/javascripts/iframe-worker-shim.js")


def on_files(files: Files, config: MkDocsConfig) -> Files:
    """Add the same bundled Libdoc reference to the published and offline manual."""
    reference = Path(config.docs_dir).parent / "evidoc/resources/docs/robot-library.html"
    files.append(File.generated(config, "robot-library.html", content=reference.read_bytes()))
    return files


def on_post_build(config: MkDocsConfig) -> None:
    """Keep search and the repository link available without remote requests."""
    site = Path(config.site_dir)
    shim = site / _SHIM
    if not shim.is_file():
        raise FileNotFoundError(f"Offline search asset is missing: {shim}")
    for page in site.rglob("*.html"):
        original = page.read_text(encoding="utf-8")
        html = original
        if _REMOTE_SHIM in html:
            relative = Path(os.path.relpath(shim, start=page.parent)).as_posix()
            html = html.replace(_REMOTE_SHIM, relative)

        # Material mounts a repository-statistics component on this attribute.
        # Keep the GitHub hyperlink and icon without fetching releases/stars/forks.
        html = re.sub(r"""\s+data-md-component=(?:"source"|'source'|source)(?=[\s>])""", "", html)
        if html != original:
            page.write_text(html, encoding="utf-8")
