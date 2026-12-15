"""Assemble one exercise page from a content module.

Usage:
    python toolkit/make_page.py <target-directory>

The target directory holds `content.py` that defines PROBLEM_HTML, SOLUTION_HTML,
FIGURE (a PNG path or None), FIGURE_CLASS, and TITLE.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
import pagebuilder

target = pathlib.Path(sys.argv[1]).resolve()
module_dir = target / "attempt" if (target / "attempt" / "content.py").exists() else target
sys.path.insert(0, str(module_dir))
import content

figure = None
if content.FIGURE:
    figure = module_dir / content.FIGURE
    if not figure.exists():
        figure = target / content.FIGURE

html = pagebuilder.render(
    content.PROBLEM_HTML,
    content.SOLUTION_HTML,
    figure_path=figure,
    figure_class=getattr(content, "FIGURE_CLASS", "figure"),
    title=getattr(content, "TITLE", "Solution"),
    crumbs_html=getattr(content, "CRUMBS_HTML", ""),
)
(target / "attempt.html").write_text(html, encoding="utf-8")
print("wrote", (target / "attempt.html").stat().st_size, "bytes")
