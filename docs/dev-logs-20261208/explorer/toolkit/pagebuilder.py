"""Build one self contained exercise page with inline KaTeX and one figure."""
import base64
import pathlib

TOOLKIT = pathlib.Path(__file__).resolve().parent
KATEX = TOOLKIT / "katex"

STYLE = """
:root { --ink:#373a3c; --muted:#6b7280; --line:#e4e4e4; --link:#1a8ed8; }
* { box-sizing:border-box; }
body { margin:0; background:#f9f9f9; color:var(--ink);
  font-family:Cambria,"XITS","Noto Serif",Georgia,serif; font-size:15px; line-height:1.5; }
.page { width:956px; margin:0 auto; padding:14px 0 26px; }
.crumbs { font-size:13px; color:var(--muted); padding:0 2px 10px; }
.crumbs a { color:var(--link); text-decoration:none; }
.crumbs .sep { margin:0 7px; color:#9aa0a6; }
.card { background:#fff; border:1px solid var(--line); margin-bottom:14px; }
.exercise .strip { height:50px; border-bottom:1px solid var(--line);
  display:flex; align-items:center; justify-content:flex-end; padding:0 14px; }
.bookmark { border:1px solid #d9d9d9; border-radius:3px; background:#fbfbfb; color:#4a4a4a;
  font-family:inherit; font-size:13px; padding:5px 10px; display:flex; gap:7px; align-items:center; }
.exercise .body { padding:14px 16px 18px; }
.exercise .body p { margin:0 0 6px; }
.tabs { height:48px; border-bottom:1px solid var(--line); display:flex; align-items:center;
  gap:26px; padding:0 14px; font-size:14px; color:#5a5a5a; }
.tab { display:flex; align-items:center; gap:8px; }
.tab svg { width:20px; height:20px; fill:#7c8794; flex:none; }
.tab.active { align-self:stretch; color:var(--link); border:1px solid #e2e2e2;
  border-bottom:1px solid #fff; background:#fff; padding:0 14px; margin-bottom:-1px; }
.tab.active svg { fill:var(--link); }
.solution { padding:14px 16px 20px; }
.solution p { margin:0 0 10px; text-align:left; }
.display { color:#111; font-size:15px; padding:4px 0 8px; }
.figure { margin:10px 0 14px; text-align:center; }
.figure img { width:460px; max-height:460px; height:auto; }
.figure.wide img { width:700px; max-height:560px; }
.figure.small img { width:340px; max-height:380px; }
.answer { margin-top:12px; }
"""

ICONS = {
    "prerequisite": '<svg viewBox="0 0 24 24"><rect x="3" y="3" width="8" height="8"/>'
                    '<rect x="13" y="3" width="8" height="5"/><rect x="3" y="13" width="8" height="8"/>'
                    '<rect x="13" y="10" width="8" height="11"/></svg>',
    "hints": '<svg viewBox="0 0 24 24"><circle cx="12" cy="9" r="5"/><rect x="10" y="15" width="4" height="2"/>'
             '<rect x="10.5" y="18" width="3" height="1.6"/></svg>',
    "solution": '<svg viewBox="0 0 24 24"><circle cx="5" cy="7" r="1.6"/><rect x="9" y="6" width="11" height="2"/>'
                '<circle cx="5" cy="12" r="1.6"/><rect x="9" y="11" width="11" height="2"/>'
                '<circle cx="5" cy="17" r="1.6"/><rect x="9" y="16" width="11" height="2"/></svg>',
    "answer": '<svg viewBox="0 0 24 24"><ellipse cx="12" cy="12" rx="9" ry="6"/>'
              '<circle cx="12" cy="12" r="3" fill="#fff"/></svg>',
    "comments": '<svg viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="14"/>'
                '<rect x="6" y="7" width="12" height="1.8" fill="#fff"/>'
                '<rect x="6" y="10.5" width="9" height="1.8" fill="#fff"/>'
                '<polygon points="7,18 7,22 12,18"/></svg>',
}

TABS = (("prerequisite", "Prerequisite"), ("hints", "Hints"), ("solution", "Solution"),
        ("answer", "Answer"), ("comments", "Comments"))


def tabs_html():
    """Return the five tab cells with the solution tab active."""
    cells = []
    for key, label in TABS:
        css = "tab active" if key == "solution" else "tab"
        cells.append('<span class="%s">%s<span>%s</span></span>' % (css, ICONS[key], label))
    return "\n      ".join(cells)


def figure_base64(path):
    """Return a data URI for one PNG file."""
    return "data:image/png;base64," + base64.b64encode(pathlib.Path(path).read_bytes()).decode("ascii")


def render(problem_html, solution_html, figure_path=None, figure_class="figure", title="Solution",
           crumbs_html=""):
    """Assemble the full HTML document."""
    crumbs_html = crumbs_html or ("Home" if not crumbs_html else crumbs_html)
    css_inline = (KATEX / "katex-inline.css").read_text(encoding="utf-8")
    katex_js = (KATEX / "katex.min.js").read_text(encoding="utf-8")
    render_js = (KATEX / "auto-render.min.js").read_text(encoding="utf-8")
    figure_block = ""
    if figure_path:
        figure_block = ('<div class="%s"><img src="%s" alt="figure"></div>'
                        % (figure_class, figure_base64(figure_path)))
    if "{{FIGURE}}" in solution_html:
        solution_html = solution_html.replace("{{FIGURE}}", figure_block)
        figure_block = ""
    return """<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<title>%s</title>
<style>
%s
%s
</style>
</head>
<body>
<div class="page">
<nav class="crumbs">%s</nav>
<section class="card exercise">
  <div class="strip"><button class="bookmark">&#9734; Bookmark this page</button></div>
  <div class="body">%s</div>
</section>
<section class="card">
  <div class="tabs">
      %s
  </div>
  <div class="solution">%s</div>
</section>
</div>
<script>%s</script>
<script>%s</script>
<script>
renderMathInElement(document.body, {delimiters: [
  {left: "$$", right: "$$", display: true},
  {left: "\\\\(", right: "\\\\)", display: false},
  {left: "$", right: "$", display: false}]});
</script>
</body>
</html>
""" % (title, STYLE, css_inline, crumbs_html, problem_html, tabs_html(), solution_html + figure_block,
       katex_js, render_js)
