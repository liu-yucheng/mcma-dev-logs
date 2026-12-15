"""Build the four-panel reference figure for the surface xy = 1.

Panel (a) shows the filled hyperbolic cylinder (both sheets) with its generating
slice at z = 0.
Panel (b) shows the generating hyperbola xy = 1 in the plane z = 0 with its
vertices and its asymptotes (the coordinate axes).
Panel (c) shows a pale wireframe with the horizontal traces at three heights.
Panel (d) shows the same wireframe with six generator segments parallel to the
z-axis and the vertices.

The script answers one question per panel and saves attempt/part1_figure1.png.
"""

import os
import sys

import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import matplotlib.pyplot as plt

import plot_style as ps

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "part1_figure1.png")

S_GRID = np.linspace(-0.8, 0.8, 45)
Z_GRID = np.linspace(-1.8, 1.8, 55)
S_WIRE = np.linspace(-0.8, 0.8, 71)
Z_WIRE = np.linspace(-1.8, 1.8, 55)
S_FINE = np.linspace(-0.8, 0.8, 400)

TRACES = [(-1.2, ps.TRACE_TEAL, "$z = -1.2$"), (0.0, ps.TRACE_RED, "$z = 0$"),
          (1.2, ps.TRACE_BLUE, "$z = 1.2$")]
GENERATOR_S = (-0.44, 0.0, 0.44)
SIGNS = (1.0, -1.0)


def cylinder(s_values, z_values, sign):
    """Return the coordinate grids of one sheet, (sign*e^s, sign*e^-s, z)."""
    s2, z2 = np.meshgrid(s_values, z_values, indexing="ij")
    return sign * np.exp(s2), sign * np.exp(-s2), z2


def branch_points(s_values, sign=1.0):
    """Return the (x, y) points of one branch of the hyperbola xy = 1."""
    return sign * np.exp(s_values), sign * np.exp(-s_values)


def sheets(s_values, z_values):
    """Return the coordinate grids of both sheets as a list."""
    return [cylinder(s_values, z_values, sign) for sign in SIGNS]


def relabel_axes(ax, names=("x", "y", "z"), labelpad=11):
    """Redraw the three axis labels on top of the filled surface.

    With filled surfaces the reference style draws the axes behind the glass
    (axes zorder below the surface), which can hide a label that projects onto
    the sheet. This helper repeats the exact placement logic of axes_3d with a
    high zorder so every label stays readable at the same position.
    """
    lims = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    origin = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for index, (name, pair) in enumerate(zip(names, lims)):
        reach = 0.92 * max(abs(value) for value in pair)
        tip3 = [0.0, 0.0, 0.0]
        tip3[index] = reach
        tip = proj3d.proj_transform(*tip3, ax.get_proj())[:2]
        vx, vy = tip[0] - origin[0], tip[1] - origin[1]
        norm = max(float(np.hypot(vx, vy)), 1e-9)
        ax.annotate("$%s$" % name, xy=tip,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=21)


def draw_filled_panel(fig, rect):
    """Panel (a): filled translucent blue-violet cylinder with the z = 0 slice."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    patches = sheets(S_GRID, Z_GRID)
    ps.fit_3d(ax, patches, margin=0.10, zoom=1.38)
    for x, y, z in patches:
        ps.surface(ax, x, y, z, alpha=0.56, stride=2, zorder=3)
    ps.axes_3d(ax, zorder=1, labelpad=11)
    relabel_axes(ax)
    for sign in SIGNS:
        xs, ys = branch_points(S_FINE, sign)
        ps.curve(ax, xs, ys, np.zeros_like(xs), color=ps.TRACE_RED,
                 linewidth=1.2, zorder=10)
    for s0 in (0.5, -0.5):
        for sign in SIGNS:
            x0, y0 = sign * np.exp(s0), sign * np.exp(-s0)
            ps.curve(ax, [x0, x0], [y0, y0], [-0.3, 0.3], color=ps.TRACE_TEAL,
                     linewidth=1.0, zorder=9)


def draw_hyperbola_panel(fig, rect):
    """Panel (b): the generating hyperbola in the z = 0 plane."""
    ax = fig.add_axes(rect)
    ps.axes_2d(ax, (-2.6, 2.6), (-2.6, 2.6))
    s_draw = np.linspace(np.log(0.4), np.log(2.55), 220)
    for sign in SIGNS:
        xs, ys = branch_points(s_draw, sign)
        ax.plot(xs, ys, color=ps.TRACE_RED, lw=2.0, zorder=6)
    for value in (1.0, -1.0):
        ax.plot([value], [value], marker="o", ms=4.5, color=ps.INK, zorder=8)
    ax.text(1.14, 1.10, r"$(\pm 1,\ \pm 1)$", fontsize=10, ha="left", va="bottom")
    ax.text(-1.14, -1.10, r"$(\pm 1,\ \pm 1)$", fontsize=10, ha="right", va="top")
    ax.text(0.18, 2.30, r"$x = 0$", fontsize=9.5, ha="left", va="center")
    ax.text(1.75, -0.30, r"$y = 0$", fontsize=9.5, ha="center", va="top")


def draw_wire_panel(fig, rect, show_traces):
    """Panels (c) and (d): pale wireframe with traces or with generators."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    patches = sheets(S_WIRE, Z_WIRE)
    ps.fit_3d(ax, patches, margin=0.10, zoom=1.38)
    for x, y, z in patches:
        ps.wireframe(ax, x, y, z, stride=2)
    ps.axes_3d(ax, zorder=12, labelpad=11)
    if show_traces:
        for height, color, text in TRACES:
            for sign in SIGNS:
                xs, ys = branch_points(S_FINE, sign)
                ps.curve(ax, xs, ys, np.full_like(xs, height),
                         color=color, linewidth=1.8, zorder=14)
            xs_end, ys_end = branch_points(S_FINE[-1], 1.0)
            ps.label_3d(ax, xs_end, ys_end, height, text, color=color,
                        dx=5, dy=0, fontsize=9)
    else:
        for s0 in GENERATOR_S:
            for sign in SIGNS:
                x0, y0 = sign * np.exp(s0), sign * np.exp(-s0)
                ps.curve(ax, [x0, x0], [y0, y0], [-1.8, 1.8],
                         color=ps.TRACE_TEAL, linewidth=1.2, zorder=14)
        for value in (1.0, -1.0):
            ax.scatter([value], [value], [0.0], color=ps.INK, s=8,
                       depthshade=False, zorder=16)
        ps.label_3d(ax, 1.0, 1.0, 0.0, r"$(\pm 1,\ \pm 1)$", dx=6, dy=8)
        p = proj3d.proj_transform(-1.0, -1.0, 0.0, ax.get_proj())[:2]
        ax.annotate(r"$(\pm 1,\ \pm 1)$", xy=p, xytext=(-6, -14),
                    textcoords="offset points", ha="right", va="center",
                    fontsize=9.5, color=ps.INK, zorder=20)


def main():
    """Assemble the composite figure, run residual checks, and save the PNG."""
    ps.style()
    fig = plt.figure(figsize=(8.6, 7.6))
    draw_filled_panel(fig, (0.03, 0.52, 0.44, 0.40))
    draw_hyperbola_panel(fig, (0.53, 0.52, 0.44, 0.40))
    draw_wire_panel(fig, (0.03, 0.06, 0.44, 0.40), show_traces=True)
    draw_wire_panel(fig, (0.53, 0.06, 0.44, 0.40), show_traces=False)

    headings = (
        (0.25, 0.965, r"(a) The surface $xy = 1$"),
        (0.75, 0.965, r"(b) Generating hyperbola in the plane $z = 0$"),
        (0.25, 0.505, r"(c) Horizontal traces at three heights"),
        (0.75, 0.505, r"(d) Generators parallel to the $z$-axis"),
    )
    for x_pos, y_pos, text in headings:
        fig.text(x_pos, y_pos, text, ha="center", va="center", fontsize=12)

    # Residual checks: every plotted curve must lie exactly on the surface.
    worst = 0.0
    for sign in SIGNS:
        xs, ys = branch_points(S_FINE, sign)
        worst = max(worst, float(np.max(np.abs(xs * ys - 1.0))))
    for x, y, _z in sheets(S_GRID, Z_GRID):
        worst = max(worst, float(np.max(np.abs(x * y - 1.0))))
    for x, y, _z in sheets(S_WIRE, Z_WIRE):
        worst = max(worst, float(np.max(np.abs(x * y - 1.0))))
    print(f"max |xy - 1| over plotted geometry = {worst:.3e}")
    if worst > 1e-12:
        raise SystemExit("plotted geometry left the surface xy = 1")

    ps.save(fig, OUT, pad=12)
    print(f"saved {OUT}")


if __name__ == "__main__":
    main()
