"""Validate every calculus directory after the batch solve workflow.

For each calculus-* directory, check that attempt.html exists and is a
self-contained page, that every embedded image decodes as a PNG, that KaTeX is
inlined and invoked, and that the attempt/ directory holds the reference
plotting module plus verification scripts and figure artifacts.
Print one report line per directory and a final PASS count.
"""

import base64
import pathlib
import re
import sys

WORKSPACE = pathlib.Path(__file__).resolve().parent.parent
HTML_NAME = "attempt.html"
NAMESPACES = ("http://www.w3.org/", "https://www.w3.org/")


def external_url_violations(html_text: str) -> list:
    """Return every external URL occurrence that is not an XML namespace."""
    violations = []
    for match in re.finditer(r"(https?://[^\s\"'<>]+)", html_text):
        url = match.group(1)
        if url.startswith(NAMESPACES):
            continue
        violations.append(url)
    return violations


def check_directory(directory: pathlib.Path) -> dict:
    """Run all standalone-page and artifact checks for one directory."""
    report = {"dir": directory.name, "problems": [], "figures": 0,
              "step_scripts": 0, "figure_scripts": 0}
    html_path = directory / HTML_NAME
    if not html_path.is_file():
        report["problems"].append("attempt.html missing")
        return report
    html_text = html_path.read_text(encoding="utf-8", errors="replace")

    for bad_marker in ("<link", "<script src", 'src="./', "src='./"):
        if bad_marker in html_text:
            report["problems"].append("external marker: " + bad_marker)
    for url in external_url_violations(html_text):
        report["problems"].append("external URL: " + url[:80])
    if "renderMathInElement" not in html_text:
        report["problems"].append("renderMathInElement call missing")
    if "data:font/woff2;base64," not in html_text:
        report["problems"].append("KaTeX fonts not inlined")
    if "\r" in html_text:
        report["problems"].append("carriage-return characters present")

    images = re.findall(r"data:image/png;base64,([A-Za-z0-9+/=]+)", html_text)
    report["figures"] = len(images)
    for index, payload in enumerate(images):
        try:
            header = base64.b64decode(payload[:64] + "==")[:4] if len(payload) > 64 \
                else base64.b64decode(payload)[:4]
            if header != b"\x89PNG":
                report["problems"].append("embedded image %d not PNG" % index)
        except Exception:
            report["problems"].append("embedded image %d undecodable" % index)

    attempt_dir = directory / "attempt"
    if not attempt_dir.is_dir():
        report["problems"].append("attempt/ missing")
        return report
    names = [p.name for p in attempt_dir.iterdir()]
    report["step_scripts"] = sum(1 for n in names if re.match(r"part\d+_step\d+\.py$", n))
    report["figure_scripts"] = sum(1 for n in names if re.match(r"part\d+_figure\d+\.py$", n))
    if "plot_style.py" not in names:
        report["problems"].append("attempt/plot_style.py missing")
    if report["step_scripts"] == 0:
        report["problems"].append("no part<i>_step<j>.py verification scripts")
    if report["figure_scripts"] == 0:
        report["problems"].append("no part<i>_figure<k>.py scripts")
    png_count = sum(1 for n in names if re.match(r"part\d+_figure\d+\.png$", n))
    if png_count != report["figures"]:
        report["problems"].append(
            "PNG count %d != embedded image count %d" % (png_count, report["figures"]))
    if report["figures"] == 0:
        report["problems"].append("no embedded figures")
    if "\\boxed" not in html_text:
        report["problems"].append("no boxed final result")
    return report


def main() -> None:
    """Validate every calculus-* directory and print the report."""
    directories = sorted(path for path in WORKSPACE.iterdir()
                         if path.is_dir() and path.name.startswith("calculus-"))
    all_ok = True
    for directory in directories:
        report = check_directory(directory)
        status = "OK" if not report["problems"] else "FAIL"
        if report["problems"]:
            all_ok = False
        print("%-20s %s  figs=%d steps=%d fig_scripts=%d" % (
            report["dir"], status, report["figures"],
            report["step_scripts"], report["figure_scripts"]))
        for problem in report["problems"]:
            print("    - " + problem)
    print("PASS" if all_ok else "SOME DIRECTORIES FAILED")
    sys.exit(0 if all_ok else 1)


if __name__ == "__main__":
    main()
