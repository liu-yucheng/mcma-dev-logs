"""Draw the trace-based identification figure for -x**2 + 4*y**2 - z**2 = 4.

The figure shows a pale wireframe of the two-sheeted hyperboloid about the y-axis.
It highlights one circular trace in the plane y = 3/2 (red), the trace in the plane
x = 0 (blue), and the trace in the plane z = 0 (teal).
"""

import sys

import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, "attempt")
import plot_style as ps  # noqa: E402


def surface_grids(radius_max=2.8, radius_count=41, angle_count=57):
    """Return the wireframe grids (X, Y, Z) for the upper and lower sheets.

    The parametrization is x = r cos(theta), z = r sin(theta),
    y = +/- sqrt(1 + r**2/4), for 0 <= r <= radius_max and 0 <= theta <= 2 pi.
    """
    r = np.linspace(0.0, radius_max, radius_count)
    theta = np.linspace(0.0, 2.0 * np.pi, angle_count)
    rr, tt = np.meshgrid(r, theta, indexing="ij")
    xx = rr * np.cos(tt)
    zz = rr * np.sin(tt)
    sheet = np.sqrt(1.0 + rr**2 / 4.0)
    return (xx, sheet, zz), (xx, -sheet, zz)


def circle_trace(height):
    """Return the circular trace x**2 + z**2 = 4(height**2 - 1) in plane y = height."""
    radius = 2.0 * np.sqrt(height**2 - 1.0)
    theta = np.linspace(0.0, 2.0 * np.pi, 361)
    x = radius * np.cos(theta)
    z = radius * np.sin(theta)
    y = np.full_like(theta, height)
    return x, y, z


def plane_x_zero_trace(y_max, count=241):
    """Return the four arcs of 4y**2 - z**2 = 4 in the plane x = 0."""
    y_abs = np.linspace(1.0, y_max, count)
    arcs = []
    for y_sign in (1.0, -1.0):
        for z_sign in (1.0, -1.0):
            y = y_sign * y_abs
            z = z_sign * 2.0 * np.sqrt(y_abs**2 - 1.0)
            arcs.append((np.zeros_like(y_abs), y, z))
    return arcs


def plane_z_zero_trace(y_max, count=241):
    """Return the four arcs of 4y**2 - x**2 = 4 in the plane z = 0."""
    y_abs = np.linspace(1.0, y_max, count)
    arcs = []
    for y_sign in (1.0, -1.0):
        for x_sign in (1.0, -1.0):
            y = y_sign * y_abs
            x = x_sign * 2.0 * np.sqrt(y_abs**2 - 1.0)
            arcs.append((x, y, np.zeros_like(y_abs)))
    return arcs


def callout(ax, point_xyz, text, offset_points, ha="left", va="center"):
    """Place a coordinate label in open space and connect it with a thin leader line."""
    px, py = proj3d.proj_transform(*point_xyz, ax.get_proj())[:2]
    return ax.annotate(
        text,
        xy=(px, py),
        xytext=offset_points,
        textcoords="offset points",
        ha=ha,
        va=va,
        fontsize=9,
        color=ps.INK,
        zorder=20,
        arrowprops=dict(arrowstyle="-", color="#8a8a8a", lw=0.6,
                        shrinkA=3, shrinkB=4),
    )


def main():
    """Build, check, and save the trace figure."""
    ps.style()
    radius_max = 2.8
    upper, lower = surface_grids(radius_max=radius_max)
    y_max = float(np.sqrt(1.0 + radius_max**2 / 4.0))

    # Every wireframe point must satisfy the surface equation.
    for X, Y, Z in (upper, lower):
        residual = -X**2 + 4.0 * Y**2 - Z**2 - 4.0
        assert float(np.max(np.abs(residual))) < 1e-9

    fig, ax = ps.figure_3d((3.5, 3.2))
    ps.wireframe(ax, *upper, color=ps.WIRE_GRAY, stride=2, linewidth=0.42)
    ps.wireframe(ax, *lower, color=ps.WIRE_GRAY, stride=2, linewidth=0.42)

    # Red circular trace at y = 3/2.
    cx, cy, cz = circle_trace(1.5)
    circle_residual = -cx**2 + 4.0 * cy**2 - cz**2 - 4.0
    assert float(np.max(np.abs(circle_residual))) < 1e-9
    ps.curve(ax, cx, cy, cz, color=ps.TRACE_RED, linewidth=1.9)

    # Blue hyperbolic trace in the plane x = 0.
    for bx, by, bz in plane_x_zero_trace(y_max):
        residual = -bx**2 + 4.0 * by**2 - bz**2 - 4.0
        assert float(np.max(np.abs(residual))) < 1e-8
        ps.curve(ax, bx, by, bz, color=ps.TRACE_BLUE, linewidth=1.8)

    # Teal hyperbolic trace in the plane z = 0.
    for tx, ty, tz in plane_z_zero_trace(y_max):
        residual = -tx**2 + 4.0 * ty**2 - tz**2 - 4.0
        assert float(np.max(np.abs(residual))) < 1e-8
        ps.curve(ax, tx, ty, tz, color=ps.TRACE_TEAL, linewidth=1.8)

    arrays = [upper, lower]
    ps.fit_3d(ax, arrays, margin=0.11, zoom=1.38)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=12, signed=True)

    # Decisive vertices of the two sheets, with callouts in open white space.
    ax.scatter([0.0], [1.0], [0.0], color=ps.INK, s=13, depthshade=False, zorder=15)
    ax.scatter([0.0], [-1.0], [0.0], color=ps.INK, s=13, depthshade=False, zorder=15)
    callout(ax, (0.0, 1.0, 0.0), "$(0,1,0)$", (32, -33), ha="left")
    callout(ax, (0.0, -1.0, 0.0), "$(0,-1,0)$", (-59, 26), ha="left")

    ps.save(fig, "attempt/part1_figure1.png")
    print("saved attempt/part1_figure1.png")
    print("surface y_max:", y_max)
    print("red circle radius:", 2.0 * np.sqrt(1.5**2 - 1.0))


if __name__ == "__main__":
    main()
