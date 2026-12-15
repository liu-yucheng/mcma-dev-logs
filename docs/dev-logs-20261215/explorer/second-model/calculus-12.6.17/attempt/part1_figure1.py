"""Trace-identification figure for Exercise 12.6.17.

The figure answers one question: what does the surface of
``36*x**2 + y**2 + 36*z**2 = 36`` look like, and how do the representative
traces (one profile ellipse and two parallel circles) expose the ellipsoid
and its axis? The panel shows a pale wireframe of the ellipsoid with three
highlighted traces: the profile ellipse in the plane x = 0 (red), the
equatorial circle in the plane y = 0 (blue), and the parallel circle in the
plane y = 3 (teal).
"""

import base64
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plot_style as ps  # noqa: E402

TOLERANCE = 1e-9


def surface_residual(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Return the residual 36x^2 + y^2 + 36z^2 - 36 of input points.

    :param x: x coordinates.
    :param y: y coordinates.
    :param z: z coordinates.
    :return: residual array of the same broadcast shape.
    """
    return 36.0 * np.asarray(x) ** 2 + np.asarray(y) ** 2 + 36.0 * np.asarray(z) ** 2 - 36.0


def ellipsoid_wireframe(longitude_count: int, latitude_count: int):
    """Return the wireframe grid of the ellipsoid x^2 + y^2/36 + z^2 = 1.

    The parametrization of the revolution ellipsoid about the y-axis is
    x = cos(v)cos(u), y = 6 sin(v), z = cos(v)sin(u).

    :param longitude_count: number of u samples around the axis.
    :param latitude_count: number of v samples from pole to pole.
    :return: the tuple (x, y, z) coordinate grids.
    """
    u = np.linspace(0.0, 2.0 * np.pi, longitude_count)
    v = np.linspace(-np.pi / 2.0, np.pi / 2.0, latitude_count)
    u_grid, v_grid = np.meshgrid(u, v)
    x_grid = np.cos(v_grid) * np.cos(u_grid)
    y_grid = 6.0 * np.sin(v_grid)
    z_grid = np.cos(v_grid) * np.sin(u_grid)
    return x_grid, y_grid, z_grid


def trace_profile_ellipse(sample_count: int):
    """Return the trace in the plane x = 0, the ellipse y^2/36 + z^2 = 1.

    :param sample_count: number of samples around the ellipse.
    :return: the tuple (x, y, z) coordinates of the trace curve.
    """
    t = np.linspace(0.0, 2.0 * np.pi, sample_count)
    return np.zeros_like(t), 6.0 * np.sin(t), np.cos(t)


def trace_parallel_circle(plane_value: float, sample_count: int):
    """Return the trace in the plane y = plane_value.

    The trace is the circle x^2 + z^2 = 1 - plane_value^2/36 of radius
    sqrt(1 - plane_value^2/36).

    :param plane_value: the constant value of y.
    :param sample_count: number of samples around the circle.
    :return: the tuple (x, y, z) coordinates of the trace curve.
    """
    radius = float(np.sqrt(1.0 - plane_value**2 / 36.0))
    t = np.linspace(0.0, 2.0 * np.pi, sample_count)
    x = radius * np.cos(t)
    z = radius * np.sin(t)
    return x, np.full_like(t, plane_value), z


def main() -> None:
    """Build the figure, verify every drawn curve, and save PNG plus Base64."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))

    x_grid, y_grid, z_grid = ellipsoid_wireframe(77, 61)
    grid_residual = float(np.max(np.abs(surface_residual(x_grid, y_grid, z_grid))))
    assert grid_residual < TOLERANCE, grid_residual
    ps.wireframe(ax, x_grid, y_grid, z_grid, stride=2)

    ex, ey, ez = trace_profile_ellipse(361)
    cx, cy, cz = trace_parallel_circle(0.0, 361)
    tx, ty, tz = trace_parallel_circle(3.0, 361)
    for name, (x, y, z) in (
        ("x=0 ellipse", (ex, ey, ez)),
        ("y=0 circle", (cx, cy, cz)),
        ("y=3 circle", (tx, ty, tz)),
    ):
        worst = float(np.max(np.abs(surface_residual(x, y, z))))
        assert worst < TOLERANCE, (name, worst)
    ps.curve(ax, ex, ey, ez, color=ps.TRACE_RED, linewidth=1.9)
    ps.curve(ax, cx, cy, cz, color=ps.TRACE_BLUE, linewidth=1.9)
    ps.curve(ax, tx, ty, tz, color=ps.TRACE_TEAL, linewidth=1.9)

    ps.fit_3d(ax, [(x_grid, y_grid, z_grid)], margin=0.14, zoom=1.52)
    ax.view_init(elev=24, azim=31)
    ps.axes_3d(ax)

    ps.point(ax, 0.0, 6.0, 0.0, text="$(0,\\ 6,\\ 0)$", dx=4, dy=-16, size=3.5)
    ps.point(ax, 0.0, -6.0, 0.0, text="$(0,\\ -6,\\ 0)$", dx=-46, dy=14, size=3.5)
    ps.label_3d(ax, 0.0, -3.2, 0.830, "$x=0$", dx=16, dy=8)
    ps.label_3d(ax, 0.0, 0.0, -1.0, "$y=0$", dx=8, dy=-26)
    ps.label_3d(ax, 0.0, 3.0, -0.866, "$y=3$", dx=8, dy=-26)

    png_path = os.path.join(HERE, "part1_figure1.png")
    ps.save(fig, png_path)

    with open(png_path, "rb") as handle:
        encoded = base64.b64encode(handle.read()).decode("ascii")
    with open(os.path.join(HERE, "part1_figure1.b64.txt"), "w", encoding="ascii") as handle:
        handle.write(encoded)
    print(f"saved {png_path} and its Base64 sidecar ({len(encoded)} base64 characters)")


if __name__ == "__main__":
    main()
