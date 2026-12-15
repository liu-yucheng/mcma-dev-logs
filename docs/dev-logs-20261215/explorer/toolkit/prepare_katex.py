"""Prepare a shared KaTeX cache with fonts embedded as data URIs.

Download katex.min.css, katex.min.js, and contrib/auto-render.min.js from the
jsDelivr CDN, download every woff2 font referenced by the CSS, and replace each
woff2/woff/ttf source group with one data:font/woff2;base64 URI.
Write the artifacts into .katex-cache/ at the workspace root.
"""

import base64
import pathlib
import re
import urllib.request

BASE_URL = "https://cdn.jsdelivr.net/npm/katex@0.16.9/dist/"
CACHE_DIR = pathlib.Path(__file__).resolve().parent.parent / ".katex-cache"


def fetch(relative_path: str) -> bytes:
    """Download one file from the KaTeX distribution and return its bytes."""
    url = BASE_URL + relative_path
    with urllib.request.urlopen(url, timeout=60) as response:
        return response.read()


def main() -> None:
    """Download the KaTeX distribution and build the font-inlined CSS."""
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    css_text = fetch("katex.min.css").decode("utf-8")
    (CACHE_DIR / "katex.min.js").write_bytes(fetch("katex.min.js"))
    (CACHE_DIR / "auto-render.min.js").write_bytes(fetch("contrib/auto-render.min.js"))

    group_pattern = re.compile(
        r"url\(fonts/([^)]+)\.woff2\) format\([\"']woff2[\"']\),"
        r"url\(fonts/[^)]+\.woff\) format\([\"']woff[\"']\),"
        r"url\(fonts/[^)]+\.ttf\) format\([\"']truetype[\"']\)")
    fallback_pattern = re.compile(
        r"url\(data:font/woff2;base64,[A-Za-z0-9+/=]+\)[^}]*?"
        r"url\(fonts/[^)]+\.woff\)[^}]*?url\(fonts/[^)]+\.ttf\)[^}]*")

    count = 0

    def embed(match: re.Match) -> str:
        """Replace one source group with the embedded woff2 data URI."""
        nonlocal count
        encoded = base64.b64encode(fetch("fonts/" + match.group(1) + ".woff2")).decode("ascii")
        count += 1
        return "url(data:font/woff2;base64," + encoded + ") format('woff2')"

    css_text = group_pattern.sub(embed, css_text)
    if re.search(r"url\(fonts/", css_text):
        raise RuntimeError("unreplaced font reference remains in CSS")
    (CACHE_DIR / "katex-inline.css").write_text(css_text, encoding="utf-8")
    print("fonts embedded:", count)
    print("css size:", len(css_text))


if __name__ == "__main__":
    main()
