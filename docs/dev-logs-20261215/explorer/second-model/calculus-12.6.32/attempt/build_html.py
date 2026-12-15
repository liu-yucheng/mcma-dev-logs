"""Assemble the standalone solution page ``attempt.html`` for Exercise 12.6.32.

The page embeds KaTeX 0.16.9 from the shared cache (the inline CSS already
carries every font as a data URI), the composite figure as a base64 data URI,
and the full worked solution. The assembly is a single-pass concatenation of
plain string segments and a few f-string fragments, so the minified KaTeX
script and the base64 payload can never corrupt each other through repeated
placeholder substitution.

The script also validates the standalone rules: no ``<link>``, no
``<script src=``, no relative ``src="./``, and no ``http://`` or ``https://``
URL outside the XML namespace strings inside the inlined KaTeX script.
"""

import binascii
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
CACHE = ROOT.parent / ".katex-cache"
PAGE_PATH = ROOT / "attempt.html"
FIGURE_PATH = HERE / "part1_figure1.png"
FIGURE_B64_PATH = HERE / "part1_figure1.png.b64.txt"


def load_asset(path: Path) -> str:
    """Read one UTF-8 text asset."""
    return path.read_text(encoding="utf-8")


def load_figure_base64() -> str:
    """Return the base64 payload of the composite figure, regenerating it if stale."""
    import base64

    payload = base64.b64encode(FIGURE_PATH.read_bytes()).decode("ascii")
    if not FIGURE_B64_PATH.exists() or FIGURE_B64_PATH.read_text(encoding="ascii") != payload:
        FIGURE_B64_PATH.write_text(payload, encoding="ascii")
    return payload


def validate_standalone(html: str, css: str, katex_js: str, autorender_js: str) -> None:
    """Assert every standalone-HTML rule for the assembled page."""
    lowered = html.lower()
    assert "<link" not in lowered, "page contains a <link> tag"
    assert "<script src=" not in lowered, "page contains a <script src=> tag"
    assert 'src="./' not in lowered, "page contains a relative src attribute"
    rest = html.replace(css, "").replace(katex_js, "").replace(autorender_js, "")
    for marker in ("http://", "https://"):
        assert marker not in rest, f"page references {marker} outside the KaTeX script"
    assert katex_js in html and autorender_js in html and css in html
    try:
        start = html.index('src="data:image/png;base64,') + len('src="data:image/png;base64,')
        end = html.index('"', start)
        decoded = binascii.a2b_base64(html[start:end])
    except (ValueError, binascii.Error) as error:
        raise AssertionError(f"embedded figure is not valid base64: {error}") from error
    assert decoded == FIGURE_PATH.read_bytes(), "embedded figure bytes differ from the PNG"


def build_page() -> str:
    """Assemble the full standalone HTML page in one pass."""
    css = load_asset(CACHE / "katex-inline.css")
    katex_js = load_asset(CACHE / "katex.min.js")
    autorender_js = load_asset(CACHE / "auto-render.min.js")
    figure_b64 = load_figure_base64()

    head = (
        '<!DOCTYPE html>\n'
        '<html lang="en">\n'
        '<head>\n'
        '<meta charset="utf-8">\n'
        '<title>Exercise 12.6.32 — Hyperboloid of Two Sheets</title>\n'
        f'<style>{css}</style>\n'
    )

    page_css = (
        '<style>\n'
        'body { margin: 0; background: #ffffff; color: #1a1a1a;\n'
        '  font-family: Cambria, "STIX Two Text", Georgia, "Times New Roman", serif;\n'
        '  font-size: 16px; line-height: 1.55; }\n'
        'main { max-width: 860px; margin: 0 auto; padding: 30px 22px 46px 22px; }\n'
        'h1 { font-size: 24px; margin: 0 0 4px 0; line-height: 1.3; }\n'
        'h2 { font-size: 20px; margin: 28px 0 8px 0;\n'
        '  border-bottom: 1px solid #d9d9d9; padding-bottom: 4px; }\n'
        'h3 { font-size: 17px; margin: 22px 0 6px 0; }\n'
        'p { margin: 8px 0; }\n'
        '.meta { color: #666666; font-size: 14px; margin-top: 0; }\n'
        '.problem { font-size: 17px; }\n'
        '.katex-display { margin: 13px 0; }\n'
        'figure { margin: 16px auto; }\n'
        'figure img { display: block; margin: 8px auto 12px auto;\n'
        '  width: 100%; max-width: 860px; height: auto;\n'
        '  border: 1px solid #e4e4e4; }\n'
        'figcaption { font-size: 14px; color: #555555; text-align: left;\n'
        '  line-height: 1.5; }\n'
        'code { font-family: Consolas, "Courier New", monospace; font-size: 14px;\n'
        '  background: #f4f4f4; padding: 1px 4px; border-radius: 3px; }\n'
        '</style>\n'
        '</head>\n'
        '<body>\n'
        '<main>\n'
    )

    body_top = (
        '<h1>Exercise 12.6.32 — Cylinders and Quadric Surfaces</h1>\n'
        '<p class="meta">Stewart, <em>Calculus: Early Transcendentals</em>, '
        'Section 12.6, Exercise 32.</p>\n'
        '\n'
        '<h2>Problem</h2>\n'
        '<p class="problem">Reduce the equation to one of the standard forms, '
        'classify the surface, and sketch it.</p>\n'
        '$$y^2 = x^2 + 4z^2 + 4$$\n'
        '\n'
        '<h2>Solution</h2>\n'
        '\n'
        '<h3>Step 1 — Reduce to a standard form</h3>\n'
        '<p>Collect every variable term on the left:</p>\n'
        '$$y^2 - x^2 - 4z^2 = 4.$$\n'
        '<p>Divide both sides by $4$ so that the constant term becomes $1$:</p>\n'
        '$$\\frac{y^2}{4} - \\frac{x^2}{4} - \\frac{z^2}{1} = 1.$$\n'
        '<p>This matches the standard form of a hyperboloid of two sheets,</p>\n'
        '$$\\frac{y^2}{a^2} - \\frac{x^2}{b^2} - \\frac{z^2}{c^2} = 1,$$\n'
        '<p>with $a^2 = 4$, $b^2 = 4$, $c^2 = 1$, so $a = 2$, $b = 2$, and '
        '$c = 1$. The single positive sign sits on $y^2$, so the transverse axis '
        'is the $y$-axis and the surface opens along $y$ in both directions. '
        'Setting $x = z = 0$ gives $y^2 = 4$, so the vertices are '
        '$(0, \\pm 2, 0)$.</p>\n'
        '\n'
        '<h3>Step 2 — Traces confirm the shape</h3>\n'
        '<p>Intersect with a horizontal plane $y = k$. Substituting '
        '$y = k$ and rearranging:</p>\n'
        '$$\\frac{k^2}{4} - \\frac{x^2}{4} - z^2 = 1 '
        '\\quad\\Longleftrightarrow\\quad '
        '\\frac{x^2}{4} + z^2 = \\frac{k^2}{4} - 1.$$\n'
        '<p>If $|k| < 2$ the right side is negative, so the plane misses the '
        'surface. If $|k| = 2$ the plane touches the surface at the single '
        'vertex $(0, k, 0)$. If $|k| > 2$ the trace is the ellipse</p>\n'
        '$$\\frac{x^2}{k^2 - 4} + \\frac{z^2}{(k^2 - 4)/4} = 1,$$\n'
        '<p>whose $x$-semiaxis $\\sqrt{k^2 - 4}$ is twice its $z$-semiaxis '
        '$\\tfrac{1}{2}\\sqrt{k^2 - 4}$. Each sheet is a stack of such ellipses '
        'growing without bound.</p>\n'
        '<p>Vertical planes give hyperbolas that open along $y$. The plane '
        '$x = k$ cuts the surface in '
        '$\\dfrac{y^2}{4} - z^2 = 1 + \\dfrac{k^2}{4}$, and the plane $z = k$ '
        'cuts it in $\\dfrac{y^2}{4} - \\dfrac{x^2}{4} = 1 + k^2$.</p>\n'
        '\n'
        '<h3>Step 3 — Sketch</h3>\n'
        '<p>First draw the generating hyperbola in the $yz$-plane ($x = 0$): '
        '$\\dfrac{y^2}{4} - z^2 = 1$, with the dashed asymptotes '
        '$z = \\pm y/2$ inherited from the cone '
        '$y^2 = x^2 + 4z^2$. The two branches form the narrow throats of the '
        'sheets at $y = \\pm 2$. Then sweep the horizontal ellipse along the '
        '$y$-axis, stretching it to twice its height in the $x$-direction, and '
        'the two flaring bowls of the figure below result.</p>\n'
    )

    figure_block = (
        '<figure>\n'
        f'<img alt="Four-panel sketch of the hyperboloid of two sheets" '
        f'src="data:image/png;base64,{figure_b64}">\n'
        '<figcaption><strong>Figure 1.</strong> '
        '(a) The filled surface $\\frac{y^2}{4} - \\frac{x^2}{4} - z^2 = 1$ with '
        'its vertices $(0, \\pm 2, 0)$. '
        '(b) The generating section $x = 0$: the hyperbola '
        '$\\frac{y^2}{4} - z^2 = 1$ (drawn with $y$ horizontal) and its '
        'asymptotes $z = \\pm y/2$. '
        '(c) Horizontal traces: the planes $y = \\pm 3$ and $y = \\pm 4$ cut the '
        'sheets in ellipses whose $x$-semiaxis is twice the $z$-semiaxis. '
        '(d) Vertical sections: the planes $z = 0$ and $x = 0$ cut both sheets '
        'in hyperbolas opening along $y$.</figcaption>\n'
        '</figure>\n'
    )

    body_bottom = (
        '\n'
        '<h3>Checks</h3>\n'
        '<p>Three verification scripts accompany this page. '
        '<code>part1_step1.py</code> (SymPy, exact) proves that '
        '$4\\left(\\frac{y^2}{4} - \\frac{x^2}{4} - z^2 - 1\\right)$ equals '
        '$y^2 - x^2 - 4z^2 - 4$ identically, confirms both vertices satisfy the '
        'original equation while the origin satisfies only the cone, matches the '
        'semiaxis template term by term, and derives the bound '
        '$y^2 = 4 + x^2 + 4z^2 \\ge 4$. '
        '<code>part1_step2.py</code> (NumPy/SciPy, numerical) samples $5400$ '
        'points per sheet of the parametrization '
        '$x = 2\\sinh u \\cos\\theta$, $z = \\sinh u \\sin\\theta$, '
        '$y = \\pm 2\\cosh u$ with largest equation residual '
        '$1.1 \\times 10^{-14}$, measures the minimum distance from the origin '
        'to the surface as $2.0000000000$, and recovers the trace semiaxes at '
        '$y = 3$ and $y = 4$ to within $10^{-3}$. '
        '<code>part1_step3.py</code> classifies the quadric independently from '
        'the spectrum of the quadratic-form matrix: eigenvalues $-4, -1, 1$ '
        'give the signature $(+,-,-)$ of a two-sheet hyperboloid, the positive '
        'eigenvector is the $y$-axis, the spectrum reproduces $a = 2$, $b = 2$, '
        '$c = 1$, and the relative cone gap $4/(x^2 + 4z^2 + 4)$ decreases '
        '$0.42 \\to 0.07 \\to 0.0013$ as the sheets flare toward the asymptotic '
        'cone.</p>\n'
        '\n'
        '<h2>Answer</h2>\n'
        '<p>Dividing $y^2 = x^2 + 4z^2 + 4$ by $4$ after collecting terms gives '
        'the standard form below; its single positive sign identifies the '
        'surface.</p>\n'
        '$$\\boxed{\\begin{gathered}\n'
        '\\frac{y^2}{4} - \\frac{x^2}{4} - z^2 = 1\\\\[3pt]\n'
        '\\text{hyperboloid of two sheets opening along the } y\\text{-axis}\\\\[3pt]\n'
        '\\text{vertices } (0, \\pm 2, 0),\\qquad a = 2,\\ b = 2,\\ c = 1\n'
        '\\end{gathered}}$$\n'
        '</main>\n'
    )

    render_call = (
        'renderMathInElement(document.body, {\n'
        '  delimiters: [\n'
        '    {left: "$$", right: "$$", display: true},\n'
        '    {left: "$", right: "$", display: false}\n'
        '  ],\n'
        '  throwOnError: false\n'
        '});\n'
    )

    scripts = (
        f'<script>{katex_js}</script>\n'
        f'<script>{autorender_js}</script>\n'
        '<script>\n' + render_call + '</script>\n'
        '</body>\n'
        '</html>\n'
    )

    page = head + page_css + body_top + figure_block + body_bottom + scripts
    validate_standalone(page, css, katex_js, autorender_js)
    return page


def main() -> None:
    """Build, validate, and write the standalone page."""
    page = build_page()
    PAGE_PATH.write_text(page, encoding="utf-8", newline="\n")
    print(f"attempt.html written: {PAGE_PATH.stat().st_size} bytes")


if __name__ == "__main__":
    main()
