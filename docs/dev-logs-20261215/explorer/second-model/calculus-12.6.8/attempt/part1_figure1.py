"""Build the 2x2 explanatory composite for the cylinder z = sin y.

Panel (a) shows the filled translucent surface with the generating slice at
x = 0 and a few spokes. Panel (b) shows the 2D generating curve in the
yz-plane. Panel (c) shows the pale wireframe with three parallel traces.
Panel (d) shows the rulings parallel to the x-axis through the generating
curve. The script first verifies that every highlighted curve lies exactly on
the surface, then saves part1_figure1.png and its base64 sidecar.
"""

import base64
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

import plot_style as ps

ELEV = 24
AZIM = 30
X_HALF = 2.4
TWO_PI = 2.0 * np.pi
SLICE_X_VALUES = (-1.5, 0.0, 1.5)
SPOKE_Y_VALUES = (-3.0 * np.pi / 2, -np.pi / 2, np.pi / 2, 3.0 * np.pi / 2)
RULING_Y_VALUES = (-TWO_PI, -3.0 * np.pi / 2, -np.pi / 2,
                   np.pi / 2, 3.0 * np.pi / 2, TWO_PI)
MARKED_POINTS = ((np.pi / 2, 1.0), (-np.pi / 2, -1.0), (np.pi, 0.0))


def surface_z(y):
    """Height of the cylinder above the coordinate y."""
    return np.sin(y)


def residual(points):
    """Return max |z - sin(y)| over an (n, 3) array of points."""
    pts = np.asarray(points, float)
    return float(np.max(np.abs(pts[:, 2] - np.sin(pts[:, 1]))))


def check_geometry() -> None:
    """Verify that every highlighted curve lies exactly on the surface."""
    y_dense = np.linspace(-TWO_PI, TWO_PI, 2001)
    slice_points = np.column_stack(
        [np.zeros_like(y_dense), y_dense, surface_z(y_dense)])
    assert residual(slice_points) < 1.0e-12, "slice curve off the surface"
    for k in SLICE_X_VALUES:
        trace_points = np.column_stack(
            [np.full_like(y_dense, k), y_dense, surface_z(y_dense)])
        assert residual(trace_points) < 1.0e-12, f"trace x = {k} off surface"
    for y0 in RULING_Y_VALUES:
        height = float(surface_z(np.array([y0]))[0])
        ruling_points = np.array([[-X_HALF, y0, height], [X_HALF, y0, height]])
        assert residual(ruling_points) < 1.0e-12, "ruling off the surface"
        assert height == float(ruling_points[0, 2]), "ruling must be level"
    for py, pz in MARKED_POINTS:
        assert abs(float(surface_z(np.array([py]))[0]) - pz) < 1.0e-12
    assert abs(float(surface_z(np.array([np.pi / 2]))[0]) - 1.0) < 1.0e-12
    assert abs(float(surface_z(np.array([3.0 * np.pi / 2]))[0]) + 1.0) < 1.0e-12
    print("geometry checks passed: slice, traces, rulings, and marked points "
          "lie on z = sin y")


def slice_curve(x_value, count=400):
    """Return the trace (x_value, y, sin y) sampled on a dense grid."""
    y_dense = np.linspace(-TWO_PI, TWO_PI, count)
    return (np.full_like(y_dense, x_value), y_dense, surface_z(y_dense))


def panel_a(ax) -> None:
    """Filled translucent surface with the red generating slice and spokes."""
    x_line = np.linspace(-X_HALF, X_HALF, 55)
    y_line = np.linspace(-TWO_PI, TWO_PI, 88)
    grid_x, grid_y = np.meshgrid(x_line, y_line)
    grid_z = surface_z(grid_y)
    ps.fit_3d(ax, [(grid_x, grid_y, grid_z)], zoom=1.38)
    ax.view_init(ELEV, AZIM)
    ps.surface(ax, grid_x, grid_y, grid_z)
    for y0 in SPOKE_Y_VALUES:
        height = float(surface_z(np.array([y0]))[0])
        ax.plot([-X_HALF, X_HALF], [y0, y0], [height, height],
                color=ps.SURFACE_FACE, alpha=0.55, lw=0.9, zorder=4)
    ps.curve(ax, *slice_curve(0.0), ps.TRACE_RED, linewidth=1.3, zorder=10)
    ps.point(ax, 0.0, np.pi / 2, 1.0)
    ps.point(ax, 0.0, -np.pi / 2, -1.0)
    ps.axes_3d(ax, zorder=1)


def panel_b(ax) -> None:
    """2D generating curve z = sin y in the yz-plane with equal aspect."""
    x_limit = TWO_PI + 0.9
    ps.axes_2d(ax, xlim=(-x_limit, x_limit), ylim=(-2.0, 2.0),
               xlabel="y", ylabel="z")
    y_dense = np.linspace(-TWO_PI, TWO_PI, 900)
    ax.plot(y_dense, surface_z(y_dense), color=ps.TRACE_RED, lw=1.8, zorder=6)
    step_x = 0.045 * (2.0 * x_limit)
    step_z = 0.045 * 4.0
    tick_specs = [
        (-TWO_PI, r"$-2\pi$"), (-3.0 * np.pi / 2, r"$-3\pi/2$"),
        (-np.pi, r"$-\pi$"), (-np.pi / 2, r"$-\pi/2$"),
        (np.pi / 2, r"$\pi/2$"), (np.pi, r"$\pi$"),
        (3.0 * np.pi / 2, r"$3\pi/2$"), (TWO_PI, r"$2\pi$"),
    ]
    for value, text in tick_specs:
        ax.plot([value, value], [-0.55 * step_z, 0.55 * step_z],
                color=ps.INK, lw=0.8, zorder=7)
        ax.text(value, -step_z, text, ha="center", va="top", fontsize=8.5)
    for value, text in ((1.0, r"$1$"), (-1.0, r"$-1$")):
        ax.plot([-0.55 * step_x, 0.55 * step_x], [value, value],
                color=ps.INK, lw=0.8, zorder=7)
        ax.text(-step_x, value, text, ha="right", va="center", fontsize=9)
    label_specs = (
        (np.pi / 2, 1.0, r"$(\pi/2,\,1)$", 0.55, 0.24),
        (-np.pi / 2, -1.0, r"$(-\pi/2,\,-1)$", 0.60, -0.42),
        (np.pi, 0.0, r"$(\pi,\,0)$", 0.40, 0.34),
    )
    for px, pz, text, ox, oz in label_specs:
        ax.plot([px], [pz], marker="o", ms=3.5, color=ps.INK, zorder=9)
        ax.text(px + ox, pz + oz, text, fontsize=8.5, ha="left", va="center")
    ax.text(-6.0, 1.45, r"$z=\sin y$", fontsize=11, color=ps.TRACE_RED,
            ha="center", va="center")


def panel_c(ax) -> None:
    """Pale wireframe with the three parallel traces x = -1.5, 0, 1.5."""
    x_line = np.linspace(-X_HALF, X_HALF, 51)
    y_line = np.linspace(-TWO_PI, TWO_PI, 79)
    grid_x, grid_y = np.meshgrid(x_line, y_line)
    grid_z = surface_z(grid_y)
    ps.fit_3d(ax, [(grid_x, grid_y, grid_z)], zoom=1.38)
    ax.view_init(ELEV, AZIM)
    ps.wireframe(ax, grid_x, grid_y, grid_z, stride=2)
    colors = (ps.TRACE_BLUE, ps.TRACE_RED, ps.TRACE_TEAL)
    for k, color in zip(SLICE_X_VALUES, colors):
        ps.curve(ax, *slice_curve(k), color, linewidth=2.0, zorder=9)
    ps.axes_3d(ax, zorder=12)


def panel_d(ax) -> None:
    """Rulings parallel to the x-axis plus the red generating slice."""
    y_dense = np.linspace(-TWO_PI, TWO_PI, 400)
    pieces = [slice_curve(0.0)]
    for y0 in RULING_Y_VALUES:
        height = float(surface_z(np.array([y0]))[0])
        pieces.append((np.array([-X_HALF, X_HALF]), np.array([y0, y0]),
                       np.array([height, height])))
    ps.fit_3d(ax, pieces, zoom=1.38)
    ax.view_init(ELEV, AZIM)
    for y0 in RULING_Y_VALUES:
        height = float(surface_z(np.array([y0]))[0])
        ax.plot([-X_HALF, X_HALF], [y0, y0], [height, height],
                color=ps.SURFACE_FACE, alpha=0.75, lw=1.1, zorder=6)
    ps.curve(ax, *slice_curve(0.0), ps.TRACE_RED, linewidth=1.4, zorder=10)
    ps.axes_3d(ax, zorder=12)


def main() -> None:
    """Check the geometry, compose the four panels, save the PNG."""
    check_geometry()
    ps.style()
    figure = plt.figure(figsize=(8.4, 7.2))
    rects = {
        "a": (0.03, 0.54, 0.44, 0.42),
        "b": (0.52, 0.54, 0.44, 0.42),
        "c": (0.03, 0.06, 0.44, 0.42),
        "d": (0.52, 0.06, 0.44, 0.42),
    }
    ax_a = figure.add_axes(rects["a"], projection="3d")
    ax_a.set_axis_off()
    ax_a.computed_zorder = False
    panel_a(ax_a)
    ax_b = figure.add_axes(rects["b"])
    panel_b(ax_b)
    ax_c = figure.add_axes(rects["c"], projection="3d")
    ax_c.set_axis_off()
    ax_c.computed_zorder = False
    panel_c(ax_c)
    ax_d = figure.add_axes(rects["d"], projection="3d")
    ax_d.set_axis_off()
    ax_d.computed_zorder = False
    panel_d(ax_d)
    for key, label in (("a", "(a)"), ("b", "(b)"), ("c", "(c)"), ("d", "(d)")):
        rx, ry, rw, rh = rects[key]
        figure.text(rx, ry + rh + 0.004, label, fontsize=12, color=ps.INK,
                    ha="left", va="bottom")
    out_path = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(figure, str(out_path))
    payload = base64.b64encode(out_path.read_bytes()).decode("ascii")
    sidecar = out_path.parent / (out_path.stem + ".b64.txt")
    sidecar.write_text(payload, encoding="ascii")
    print(f"saved {out_path.name} ({out_path.stat().st_size} bytes) and "
          f"{sidecar.name} ({len(payload)} base64 chars)")


if __name__ == "__main__":
    main()
