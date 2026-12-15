"""Build the standalone attempt.html for problem 15.7.50.

The page embeds KaTeX (JS, auto-render, CSS with all fonts inlined as base64)
and the figure PNGs as data URIs, so the file has no external references.
"""

from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ATTEMPT = ROOT / "attempt"
CACHE = ROOT.parent / ".katex-cache"


def read(cache_name: str) -> str:
    """Return the text of a KaTeX cache file."""
    return (CACHE / cache_name).read_text(encoding="utf-8")


def b64(name: str) -> str:
    """Return the base64 payload of an attempt PNG."""
    return (ATTEMPT / name).read_text(encoding="ascii")


CSS = """
  :root { --accent: #2c3e8f; --soft: #f4f6fc; --line: #c9cfdf; }
  * { box-sizing: border-box; }
  body {
    font-family: Georgia, 'Times New Roman', 'Palatino Linotype', serif;
    color: #1c1e26; background: #ffffff; margin: 0;
    font-size: 16.5px; line-height: 1.62;
  }
  main { max-width: 880px; margin: 0 auto; padding: 44px 40px 80px; }
  h1 {
    font-size: 26px; line-height: 1.3; margin: 0 0 6px;
    color: #14162b;
  }
  .subtitle { color: #626879; font-size: 14.5px; margin-bottom: 30px; }
  h2 {
    font-size: 20px; margin: 42px 0 12px; padding-top: 14px;
    border-top: 1px solid var(--line); color: var(--accent);
  }
  .statement {
    background: var(--soft); border: 1px solid var(--line);
    border-radius: 8px; padding: 18px 22px; margin: 18px 0;
  }
  .boxed {
    background: var(--soft); border: 1.4px solid var(--accent);
    border-left-width: 7px; border-radius: 6px;
    padding: 14px 20px; margin: 22px 0; font-size: 17.5px;
  }
  .boxed .tag {
    display: block; font-family: 'Segoe UI', Arial, sans-serif;
    font-size: 12px; letter-spacing: 1.4px; text-transform: uppercase;
    color: var(--accent); margin-bottom: 6px;
  }
  figure { margin: 26px 0; text-align: center; }
  figure img { max-width: 100%; border: 1px solid var(--line);
    border-radius: 6px; }
  figcaption {
    font-size: 14px; color: #565c6e; margin-top: 10px;
    font-family: 'Segoe UI', Arial, sans-serif;
  }
  table.checks { border-collapse: collapse; width: 100%; margin: 18px 0;
    font-size: 13px; font-family: 'Segoe UI', Arial, sans-serif;
    table-layout: fixed; }
  table.checks th, table.checks td {
    border: 1px solid var(--line); padding: 6px 9px; text-align: left;
    vertical-align: top; overflow-wrap: anywhere;
  }
  table.checks th { background: var(--soft); }
  code, .mono {
    font-family: Consolas, 'Courier New', monospace; font-size: 13.5px;
    background: var(--soft); padding: 1px 5px; border-radius: 4px;
  }
  .step { margin: 14px 0 8px 0; }
  .note { color: #4a4f60; font-size: 15px; }
  .katex-display { margin: 14px 0; }
"""

RENDER_JS = """
  renderMathInElement(document.body, {
    delimiters: [
      {left: '$$', right: '$$', display: true},
      {left: '$', right: '$', display: false}
    ],
    throwOnError: false
  });
"""


def build() -> None:
    """Assemble and write attempt.html in one pass."""
    katex_js = read("katex.min.js")
    render_js = read("auto-render.min.js")
    katex_css = read("katex-inline.css")
    fig1 = b64("part1_figure1.b64.txt")

    body = """
<h1>Mass, Center of Mass, and Moment of Inertia of a Cylindrical Wedge</h1>
<div class="subtitle">Stewart Calculus, Section 15.7, Exercise 50 &mdash;
triple integrals in rectangular coordinates, worked and verified</div>

<h2>The problem</h2>
<div class="statement">
If $E$ is the solid bounded by the cylinder $y^2+z^2=9$ and the planes
$x=0$, $y=3x$, and $z=0$ in the first octant, with density function
$\\rho(x,y,z)=x^2+y^2$, find the following quantities, correct to three
decimal places:
<p>(a) the mass;&nbsp;&nbsp; (b) the center of mass;&nbsp;&nbsp;
(c) the moment of inertia about the $z$-axis.</p>
</div>

<h2>Setting up the region</h2>
<p class="step">The cylinder $y^2+z^2=9$ has the $x$-axis as its axis, so it
imposes no restriction on $x$.  The other two surfaces both involve $x$
through the single relation $x=y/3$, so the cleanest description of $E$ is to
<b>project onto the $yz$-plane</b>.  For a point $(y,z)$ in
$$D=\\bigl\\{(y,z): y^2+z^2\\le 9,\\ y\\ge 0,\\ z\\ge 0\\bigr\\},$$
a quarter disk of radius $3$, the $x$-coordinate runs from the plane $x=0$ to
the plane $x=y/3$ (the plane $z=0$ and the cylinder enter only through $D$).
Hence
$$E=\\bigl\\{(x,y,z):\\ 0\\le y\\le 3,\\ 0\\le z\\le \\sqrt{9-y^2},\\
0\\le x\\le y/3\\bigr\\},$$
and every integral over $E$ becomes
$$\\iiint_E f\\,dV=\\int_{0}^{3}\\!\\int_{0}^{\\sqrt{9-y^2}}\\!
\\int_{0}^{y/3} f(x,y,z)\\;dx\\,dz\\,dy.$$
The solid is a wedge cut out of the quarter cylinder by the slanted plane
$y=3x$; its decisive vertices are $(1,3,0)$, where the slant plane, the
floor, and the cylinder meet, and $(0,0,3)$, the top of the quarter arc.</p>

<figure>
<img alt="Two-panel figure of the solid E: the quarter-disk projection D on
the yz-plane, and the 3D wedge with tan planar faces and blue-violet
cylinder wall" src="data:image/png;base64,__FIG1__">
<figcaption><b>Figure 1.</b>  What does $E$ look like, and why does it
project along $x$ onto the quarter disk $D$?  Left: the projection $D$ with
its boundary arc $y^2+z^2=9$.  Right: $E$ itself &mdash; tan faces
$x=0$, $y=3x$, $z=0$, blue-violet cylinder wall $y^2+z^2=9$, dashed rays
parallel to the $x$-axis showing how each point of $D$ lifts to a segment
$0\\le x\\le y/3$.</figcaption>
</figure>

<h2>(a) The mass</h2>
<p class="step">With $\\rho=x^2+y^2$,
$$m=\\iiint_E (x^2+y^2)\\,dV
=\\int_{0}^{3}\\!\\int_{0}^{\\sqrt{9-y^2}}\\!\\int_{0}^{y/3}
\\left(x^2+y^2\\right) dx\\,dz\\,dy.$$
The inner integral is
$$\\int_{0}^{y/3}\\left(x^2+y^2\\right)dx
=\\left[\\frac{x^3}{3}+y^2x\\right]_{0}^{y/3}
=\\frac{y^3}{81}+\\frac{y^3}{3}=\\frac{28y^3}{81},$$
which is independent of $z$, so the $z$-integral contributes the factor
$\\sqrt{9-y^2}$:
$$m=\\int_0^3 \\frac{28y^3}{81}\\sqrt{9-y^2}\\,dy
=\\frac{28}{81}\\int_0^3 y^3\\sqrt{9-y^2}\\,dy.$$
Substitute $y=3\\sin t$, $dy=3\\cos t\\,dt$, $t\\in[0,\\pi/2]$:
$$\\int_0^3 y^3\\sqrt{9-y^2}\\,dy
=243\\int_0^{\\pi/2}\\sin^3 t\\,\\cos^2 t\\,dt
=243\\int_0^1(1-u^2)u^2\\,du
=243\\left(\\frac13-\\frac15\\right)=\\frac{162}{5},$$
where the second step used $u=\\cos t$.  Therefore
$$m=\\frac{28}{81}\\cdot\\frac{162}{5}=\\frac{56}{5}.$$</p>

<div class="boxed"><span class="tag">Answer (a)</span>
$$m=\\frac{56}{5}=11.200$$</div>

<h2>(b) The center of mass</h2>
<p class="step">The moments about the three coordinate planes are
$M_{yz}=\\iiint_E x\\rho\\,dV$, $M_{xz}=\\iiint_E y\\rho\\,dV$, and
$M_{xy}=\\iiint_E z\\rho\\,dV$, with
$(\\bar x,\\bar y,\\bar z)=\\bigl(M_{yz}/m,\\ M_{xz}/m,\\ M_{xy}/m\\bigr)$.
All three use the same bounds, so each reduces to a weighted version of the
inner $x$-integral:</p>
$$\\int_{0}^{y/3} x\\left(x^2+y^2\\right)dx=\\frac{y^4}{324}+\\frac{y^4}{18}
=\\frac{19y^4}{324},\\qquad
\\int_{0}^{y/3} y\\left(x^2+y^2\\right)dx=\\frac{y^4}{81}+\\frac{y^4}{3}
=\\frac{28y^4}{81}.$$
<p class="step">For $M_{xy}$ it is cheaper to integrate $z$ first, using
$\\int_0^{\\sqrt{9-y^2}} z\\,dz=(9-y^2)/2$.  With
$\\int_0^3 y^4\\sqrt{9-y^2}\\,dy=729\\int_0^{\\pi/2}\\sin^4t\\,\\cos^2t\\,dt
=729\\cdot\\frac{\\pi}{32}$ (the trigonometric integral equals
$\\tfrac12 B(\\tfrac52,\\tfrac32)=\\tfrac{\\pi}{32}$), the three moments are
$$M_{yz}=\\int_0^3\\frac{19y^4}{324}\\sqrt{9-y^2}\\,dy
=\\frac{19}{324}\\cdot\\frac{729\\pi}{32}=\\frac{171\\pi}{128},$$
$$M_{xz}=\\int_0^3\\frac{28y^4}{81}\\sqrt{9-y^2}\\,dy
=\\frac{28}{81}\\cdot\\frac{729\\pi}{32}=\\frac{63\\pi}{8},$$
$$M_{xy}=\\int_0^3\\frac{9-y^2}{2}\\cdot\\frac{28y^3}{81}\\,dy
=\\frac{14}{81}\\int_0^3\\left(9y^3-y^5\\right)dy
=\\frac{14}{81}\\cdot\\frac{243}{4}=\\frac{21}{2}.$$
Dividing by $m=56/5$,
$$\\bar x=\\frac{171\\pi/128}{56/5}=\\frac{855\\pi}{7168},\\qquad
\\bar y=\\frac{63\\pi/8}{56/5}=\\frac{315\\pi}{448}=\\frac{45\\pi}{64},\\qquad
\\bar z=\\frac{21/2}{56/5}=\\frac{15}{16}.$$</p>

<div class="boxed"><span class="tag">Answer (b)</span>
$$(\\bar x,\\ \\bar y,\\ \\bar z)=\\left(\\frac{855\\pi}{7168},\\
\\frac{45\\pi}{64},\\ \\frac{15}{16}\\right)
\\approx(0.375,\\ 2.209,\\ 0.938)$$</div>

<p class="note">Sanity checks: $\\bar y\\approx 2.2$ lies between the mid
line of the quarter disk and the arc, and $\\bar z<\\bar y$ because the
density $x^2+y^2$ favors large $y$; $\\bar z=15/16$ is exactly $\\tfrac58$
of the mid-plane height $3/2$, consistent with the density $z^2\\rho$
weighting the arc side of $D$.</p>

<h2>(c) The moment of inertia about the $z$-axis</h2>
<p class="step">A point $(x,y,z)$ lies at distance $\\sqrt{x^2+y^2}$ from the
$z$-axis, so
$$I_z=\\iiint_E (x^2+y^2)\\,\\rho(x,y,z)\\,dV
=\\iiint_E \\left(x^2+y^2\\right)^2 dV
=\\int_{0}^{3}\\!\\int_{0}^{\\sqrt{9-y^2}}\\!\\int_{0}^{y/3}
\\left(x^2+y^2\\right)^2 dx\\,dz\\,dy.$$
Expanding and integrating in $x$,
$$\\int_{0}^{y/3}\\left(x^4+2x^2y^2+y^4\\right)dx
=\\frac{y^5}{1215}+\\frac{2y^5}{81}+\\frac{y^5}{3}
=\\frac{(1+30+405)\\,y^5}{1215}=\\frac{436\\,y^5}{1215},$$
so, as before, the $z$-integral only appends the factor
$\\sqrt{9-y^2}$:
$$I_z=\\frac{436}{1215}\\int_0^3 y^5\\sqrt{9-y^2}\\,dy.$$
With $y=3\\sin t$ the remaining integral is
$$\\int_0^3 y^5\\sqrt{9-y^2}\\,dy
=2187\\int_0^{\\pi/2}\\sin^5 t\\,\\cos^2 t\\,dt
=2187\\int_0^1\\left(1-u^2\\right)^2u^2\\,du
=2187\\left(\\frac13-\\frac25+\\frac17\\right)=2187\\cdot\\frac{8}{105}
=\\frac{5832}{35}.$$
Since $5832/1215=24/5$,
$$I_z=\\frac{436}{1215}\\cdot\\frac{5832}{35}
=\\frac{436}{35}\\cdot\\frac{24}{5}=\\frac{10464}{175}.$$</p>

<div class="boxed"><span class="tag">Answer (c)</span>
$$I_z=\\frac{10464}{175}=59.794$$</div>

<h2>Verification</h2>
<p>Every result was checked with two or three independent computations; the
scripts live next to this page in <code>attempt/</code> and run with plain
Python 3.11 (SymPy, SciPy, NumPy).</p>
<table class="checks">
<tr><th>Quantity</th><th>SymPy exact integral</th><th>SciPy <code>tplquad</code>
(numeric)</th><th>Seeded Monte Carlo</th></tr>
<tr><td>$m$ &mdash; <code>part1_step1.py</code></td>
<td>$\\tfrac{56}{5}$, also via the reduced 1-D integral
$\\tfrac{28}{81}\\int_0^3 y^3\\sqrt{9-y^2}\\,dy=\\tfrac{162}{5}\\cdot\\tfrac{28}{81}$</td>
<td>11.200000000 (abs err $9.5\\times10^{-8}$)</td>
<td>$11.183\\pm0.010$, $4\\times10^6$ box samples</td></tr>
<tr><td>$M_{yz}$ &mdash; <code>part2_step1.py</code></td>
<td>$\\tfrac{171\\pi}{128}$</td><td>$4.196971436$</td><td>&mdash;
(checked through $\\bar x$)</td></tr>
<tr><td>$M_{xz}$ &mdash; <code>part2_step1.py</code></td>
<td>$\\tfrac{63\\pi}{8}$</td><td>$24.740042147$</td><td>&mdash;</td></tr>
<tr><td>$M_{xy}$ &mdash; <code>part2_step1.py</code></td>
<td>$\\tfrac{21}{2}$</td><td>$10.50000000$</td><td>&mdash;</td></tr>
<tr><td>center $(\\bar x,\\bar y,\\bar z)$ &mdash;
<code>part2_step1.py</code></td>
<td>exactly $(\\tfrac{855\\pi}{7168},\\tfrac{45\\pi}{64},\\tfrac{15}{16})$;
consistency $\\bar x\\,m=M_{yz}$ (and cyclic) holds symbolically</td>
<td>$(0.374729592,\\ 2.208932335,\\ 0.937500000)$</td>
<td>density-weighted sample mean $(0.37474,\\ 2.20903,\\ 0.93763)$</td></tr>
<tr><td>$I_z$ &mdash; <code>part3_step1.py</code></td>
<td>$\\tfrac{10464}{175}$, also via the Wallis-type integral
$\\int_0^{\\pi/2}\\sin^5t\\cos^2t\\,dt=\\tfrac{8}{105}$</td>
<td>$59.794285714$ (abs err $3\\times10^{-8}$)</td>
<td>$59.80\\pm0.07$ over $4\\times10^6$ box samples</td></tr>
</table>
<p class="note"><code>part1_step2.py</code> verifies the geometry itself: it
confirms the four vertices $(0,0,0)$, $(0,0,3)$, $(0,3,0)$, $(1,3,0)$ each
lie on exactly the three faces listed in Figure&nbsp;1, that the slant-cylinder
intersection curve $(y/3,\\,y,\\,\\sqrt{9-y^2})$ satisfies both surfaces to
$2\\times10^{-16}$, and that $66{,}618$ random interior points project into
$D$.  The rounding is safe: every third decimal digit sits far from a tie
($11.200$ from $11.20000$, $0.375$ from $0.37473$, $2.209$ from $2.20893$,
$0.938$ from $0.93750$, $59.794$ from $59.79429$).</p>

<h2>Summary</h2>
<div class="boxed"><span class="tag">All results</span>
<p style="margin:4px 0">$m=\\dfrac{56}{5}=11.200$</p>
<p style="margin:4px 0">$(\\bar x,\\bar y,\\bar z)=
\\left(\\dfrac{855\\pi}{7168},\\ \\dfrac{45\\pi}{64},\\
\\dfrac{15}{16}\\right)\\approx(0.375,\\ 2.209,\\ 0.938)$</p>
<p style="margin:4px 0">$I_z=\\dfrac{10464}{175}=59.794$</p></div>
"""

    html = """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>15.7.50 &mdash; Mass, Center of Mass, and Moment of Inertia</title>
<style>__CSS__</style>
<script>__KATEX_JS__</script>
<script>__RENDER_LIB__</script>
</head>
<body>
<main>
__BODY__
</main>
<script>__RENDER_CALL__</script>
</body>
</html>
"""
    html = (html
            .replace("__CSS__", CSS + "\n" + katex_css)
            .replace("__KATEX_JS__", katex_js)
            .replace("__RENDER_LIB__", render_js)
            .replace("__RENDER_CALL__", RENDER_JS)
            .replace("__BODY__", body)
            .replace("__FIG1__", fig1))

    out = ROOT / "attempt.html"
    out.write_text(html, encoding="utf-8")
    size = out.stat().st_size
    print(f"wrote {out} ({size} bytes)")

    lowered = html.lower()
    for forbidden in ("<link", "<script src=", 'src="./', "https://"):
        assert forbidden not in lowered, f"forbidden token present: {forbidden}"
    http_count = lowered.count("http://")
    assert http_count > 0, "KaTeX svg namespace strings should remain"
    # The libraries must be INLINED, not referenced: probe distinctive tokens.
    for probe in ("renderMathInElement", "data:font/woff2;base64",
                  "katex-display", "throwOnError"):
        assert probe.lower() in lowered, f"missing inlined token {probe}"
    assert "__FIG1__" not in html and "__BODY__" not in html
    print("standalone checks passed:", http_count, "http:// namespace strings")


if __name__ == "__main__":
    build()
