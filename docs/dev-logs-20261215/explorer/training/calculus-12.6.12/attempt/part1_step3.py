"""Verify the standalone HTML, the embedded figure, and its presentation sizes."""

import base64
import re
from pathlib import Path

import numpy as np
from PIL import Image

ROOT = Path(__file__).resolve().parent.parent
HTML_PATH = ROOT / "attempt.html"
FIGURE_PATH = ROOT / "attempt" / "part1_figure1.png"
BASE64_PATH = ROOT / "attempt" / "part1_figure1.b64.txt"


def verify_html_structure(page: str) -> tuple[int, int, int]:
    """Check self-containment and count display equations, inline equations, and figures."""
    assert "@@" not in page
    assert "<link" not in page.lower()
    assert "<script src" not in page.lower()
    assert 'src="./' not in page
    assert "fonts/" not in page
    assert not any(ord(character) < 32 and character not in "\n\t\r" for character in page)

    urls = set(re.findall(r"https?://[^\s\"')<>]+", page))
    allowed = {"http://www.w3.org/1998/Math/MathML", "http://www.w3.org/2000/svg"}
    assert urls <= allowed, urls

    assert "renderMathInElement" in page
    assert 'document.addEventListener("DOMContentLoaded"' in page
    assert "data:font/woff2;base64," in page
    assert "data:image/png;base64," in page

    main = page[page.find("<main>") : page.find("</main>")]
    display_count = main.count("$$") // 2
    inline_count = main.count(chr(92) + "(")
    image_count = main.count("<img ")
    assert display_count == 11
    assert inline_count > 20
    assert image_count == 1
    assert '<img src="data:image/png;base64,' in main
    return display_count, inline_count, image_count


def verify_embedded_figure(page: str) -> None:
    """Check that the embedded PNG matches the Base64 text and has a tight border."""
    expected = BASE64_PATH.read_text(encoding="ascii").strip()
    match = re.search(r'<img src="data:image/png;base64,([A-Za-z0-9+/=]+)"', page)
    assert match is not None
    embedded = match.group(1)
    assert embedded == expected
    png_bytes = base64.b64decode(embedded)
    assert png_bytes == FIGURE_PATH.read_bytes()

    image = Image.open(FIGURE_PATH).convert("RGB")
    pixels = np.asarray(image)
    mask = np.any(pixels < 248, axis=2)
    rows = np.where(mask.any(axis=1))[0]
    columns = np.where(mask.any(axis=0))[0]
    top, bottom = int(rows.min()), int(rows.max())
    left, right = int(columns.min()), int(columns.max())
    pads = (left, top, image.width - 1 - right, image.height - 1 - bottom)
    assert all(11 <= pad <= 13 for pad in pads), pads
    assert image.width >= 300
    print("Figure dimensions:", image.size)
    print("Figure white border pads (left, top, right, bottom):", pads)
    print("Embedded PNG matches the Base64 text and the saved PNG.")


def main() -> None:
    """Run the HTML and figure checks."""
    page = HTML_PATH.read_text(encoding="utf-8")
    counts = verify_html_structure(page)
    print("Display equations:", counts[0])
    print("Inline equations:", counts[1])
    print("Figures:", counts[2])
    verify_embedded_figure(page)
    print("All part 1 step 3 checks passed.")


if __name__ == "__main__":
    main()
