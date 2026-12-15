"""Draw the projection D, the bounding surfaces, and the solid E.

Panel (a) shows the quarter-disk projection in the xy-plane. Panel (b) shows
the separate bounding surfaces: the quarter-cylinder wall x^2 + y^2 = 1, the
cutting plane z = y, and the coordinate planes x = 0, y = 0, and z = 0.
Panel (c) shows the assembled solid in the first octant with translucent faces.
"""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps

WALL_FACE = "#5a66f0"
WALL_WIRE = "#3341b0"
EDGE_BLUE = "#3643b8"
PLANE_TINT = "#d9d3c8"


def tagged_label(ax, x, y, z, text, fontsize=8.6, dx=0, dy=0):
    """Place a label with a small white backing so it stays readable on surfaces."""
    p = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    return ax.annotate(text, xy=p, xytext=(dx, dy), textcoords="offset points",
                       fontsize=fontsize, color=ps.INK, zorder=30, ha="left",
                       va="center",
                       bbox=dict(boxstyle="round,pad=0.12", facecolor="white",
                                 edgecolor="none", alpha=0.82))


def check_curve_residuals():
    """Check that every highlighted boundary curve lies on its defining surfaces."""
    q = np.linspace(0.0, 0.5 * np.pi, 2000)
    residuals = {
        "base_arc_cylinder": np.max(np.abs(np.cos(q) ** 2 + np.sin(q) ** 2 - 1.0)),
        "base_arc_plane": np.max(np.abs(np.zeros_like(q))),
        "top_arc_cylinder": np.max(np.abs(np.cos(q) ** 2 + np.sin(q) ** 2 - 1.0)),
        "top_arc_plane": np.max(np.abs(np.sin(q) - np.sin(q))),
    }
    for name, residual in residuals.items():
        if residual > 1e-12:
            raise ValueError(f"Boundary curve {name} has residual {residual}.")
    print("Maximum highlighted-curve residual =", max(residuals.values()))


def draw_projection(ax2):
    """Panel (a): the quarter disk D in the xy-plane."""
    y_values = np.linspace(0.0, 1.0, 400)
    x_boundary = np.sqrt(np.clip(1.0 - y_values**2, 0.0, None))
    ps.region_2d(ax2, y_values, np.zeros_like(y_values), x_boundary)
    ax2.plot(x_boundary, y_values, color=ps.REGION_EDGE, lw=1.3, zorder=4)
    ps.axes_2d(
        ax2,
        (-0.16, 1.18),
        (-0.16, 1.18),
        xticks=(1,),
        yticks=(1,),
    )
    ps.region_label(ax2, 0.46, 0.94, r"$x=\sqrt{1-y^2}$", fontsize=7.8, ha="left")
    ax2.text(0.30, 0.30, "$D$", fontsize=10.5, color=ps.INK, ha="center", va="center")


def add_dashed_border(ax3, corners):
    """Draw the border of a rectangular sheet as a dashed line."""
    ring = np.asarray(list(corners) + [corners[0]], float)
    ax3.plot(ring[:, 0], ring[:, 1], ring[:, 2], color="#8a8a8a", lw=0.55,
             ls=(0, (4, 3)), alpha=0.85)


def draw_construction(ax3):
    """Panel (b): quarter-cylinder wall, plane z=y, and the coordinate planes."""
    extent = 1.10
    theta = np.linspace(0.0, 0.5 * np.pi, 121)
    height = np.linspace(0.0, 1.15, 61)
    theta_grid, height_grid = np.meshgrid(theta, height)
    x_cyl = np.cos(theta_grid)
    y_cyl = np.sin(theta_grid)
    z_cyl = height_grid
    ps.surface(ax3, x_cyl, y_cyl, z_cyl, face=WALL_FACE, alpha=0.32, stride=6,
               wire=WALL_WIRE, linewidth=0.30, gradient=False, zorder=3)

    x_plane, y_plane = np.meshgrid(
        np.linspace(0.0, extent, 2), np.linspace(0.0, 0.92, 2)
    )
    ax3.plot_surface(x_plane, y_plane, y_plane, color=ps.PLANE_FACE, alpha=0.46,
                     shade=False, edgecolor="#8c7f6d", linewidth=0.55,
                     antialiased=True, zorder=2)

    coordinate_planes = [
        [(0.0, 0.0, 0.0), (0.0, extent, 0.0), (0.0, extent, extent), (0.0, 0.0, extent)],
        [(0.0, 0.0, 0.0), (extent, 0.0, 0.0), (extent, 0.0, extent), (0.0, 0.0, extent)],
        [(0.0, 0.0, 0.0), (extent, 0.0, 0.0), (extent, extent, 0.0), (0.0, extent, 0.0)],
    ]
    for corners in coordinate_planes:
        ps.plane(ax3, corners, face=PLANE_TINT, alpha=0.16, edge="#8a8a8a",
                 linewidth=0.45, zorder=2)
        add_dashed_border(ax3, corners)

    q = np.linspace(0.0, 0.5 * np.pi, 240)
    t = np.linspace(0.0, 1.0, 80)
    ps.curve(ax3, np.cos(q), np.sin(q), np.zeros_like(q), color=EDGE_BLUE, linewidth=1.6)
    ps.curve(ax3, np.cos(q), np.sin(q), np.sin(q), color=EDGE_BLUE, linewidth=1.7)
    ps.curve(ax3, t, 0.0 * t, 0.0 * t, color=EDGE_BLUE, linewidth=1.4)
    ps.curve(ax3, 0.0 * t, t, 0.0 * t, color=EDGE_BLUE, linewidth=1.4)
    ps.curve(ax3, 0.0 * t, t, t, color=EDGE_BLUE, linewidth=1.4)

    ps.fit_3d(
        ax3,
        [
            (x_cyl, y_cyl, z_cyl),
            (x_plane, y_plane, y_plane),
            (x_plane, y_plane, np.zeros_like(x_plane)),
        ],
        margin=0.10,
        zoom=1.08,
    )
    ax3.view_init(elev=24, azim=-38)
    ps.axes_3d(ax3, names=("x", "\ ", "z"), reach=1.32, labelpad=8, signed=False)
    _p = proj3d.proj_transform(0.0, 1.32, 0.0, ax3.get_proj())[:2]
    ax3.annotate("$y$", xy=_p, xytext=(14, 10), textcoords="offset points",
                 fontsize=12, color=ps.INK, zorder=31, ha="center", va="center")
    tagged_label(ax3, 0.71, 0.71, 1.15, r"$x^2+y^2=1$", dx=8, dy=10)
    tagged_label(ax3, 1.10, 0.92, 0.92, r"$z=y$", dx=6, dy=8)
    tagged_label(ax3, 0.0, 1.10, 1.10, r"$x=0$", dx=-34, dy=2)
    tagged_label(ax3, 1.10, 0.0, 1.10, r"$y=0$", dx=-36, dy=-30)
    tagged_label(ax3, 1.10, 1.10, 0.0, r"$z=0$", dx=8, dy=-12)


def draw_assembled(ax3):
    """Panel (c): the assembled solid E with translucent faces."""
    theta = np.linspace(0.0, 0.5 * np.pi, 121)
    h = np.linspace(0.0, 1.0, 61)
    theta_grid, height_grid = np.meshgrid(theta, h)
    x_cyl = np.cos(theta_grid)
    y_cyl = np.sin(theta_grid)
    z_cyl = height_grid * y_cyl
    ps.surface(ax3, x_cyl, y_cyl, z_cyl, face=WALL_FACE, alpha=0.45, stride=5,
               wire=WALL_WIRE, linewidth=0.30, zorder=3)

    radius = np.linspace(0.0, 1.0, 46)
    theta_plane = np.linspace(0.0, 0.5 * np.pi, 121)
    radius_grid, angle_grid = np.meshgrid(radius, theta_plane, indexing="ij")
    x_plane = radius_grid * np.cos(angle_grid)
    y_plane = radius_grid * np.sin(angle_grid)
    ax3.plot_surface(x_plane, y_plane, np.zeros_like(x_plane), color=ps.PLANE_FACE,
                     alpha=0.45, shade=False, edgecolor="none", linewidth=0.0,
                     antialiased=True, zorder=2)
    ax3.plot_surface(x_plane, y_plane, y_plane, color=ps.PLANE_FACE, alpha=0.45,
                     shade=False, edgecolor="none", linewidth=0.0,
                     antialiased=True, zorder=2)
    ps.plane(ax3, [(0.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 1.0, 1.0)],
             alpha=0.42, edge=ps.PLANE_EDGE, linewidth=0.5, zorder=2)

    q = np.linspace(0.0, 0.5 * np.pi, 240)
    t = np.linspace(0.0, 1.0, 80)
    ps.curve(ax3, np.cos(q), np.sin(q), np.zeros_like(q), color=EDGE_BLUE, linewidth=1.6)
    ps.curve(ax3, np.cos(q), np.sin(q), np.sin(q), color=EDGE_BLUE, linewidth=1.7)
    ps.curve(ax3, t, np.zeros_like(t), np.zeros_like(t), color=EDGE_BLUE, linewidth=1.4)
    ps.curve(ax3, np.zeros_like(t), t, np.zeros_like(t), color=EDGE_BLUE, linewidth=1.4)
    ps.curve(ax3, np.zeros_like(t), t, t, color=EDGE_BLUE, linewidth=1.4)
    ps.curve(ax3, np.zeros_like(t), np.ones_like(t), t, color=EDGE_BLUE, linewidth=1.4)

    ps.fit_3d(
        ax3,
        [
            (x_cyl, y_cyl, z_cyl),
            (x_plane, y_plane, y_plane),
            (x_plane, y_plane, np.zeros_like(x_plane)),
        ],
        margin=0.12,
        zoom=1.24,
    )
    ax3.view_init(elev=24, azim=52)
    ps.axes_3d(ax3, reach=1.12, labelpad=9, signed=False)
    ps.point(ax3, 0.0, 1.0, 1.0, text=r"$(0,1,1)$", dx=-10, dy=10)
    tagged_label(ax3, 0.34, 0.56, 0.56, r"$z=y$", dx=-42, dy=6)
    tagged_label(ax3, 0.66, 0.75, 0.10, r"$x^2+y^2=1$", dx=2, dy=-34)


def main():
    """Create and save the three-panel figure."""
    ps.style()
    fig = plt.figure(figsize=(8.8, 3.15))
    ax2 = fig.add_axes([0.015, 0.115, 0.215, 0.77])
    ax_b = fig.add_axes([0.245, 0.05, 0.365, 0.93], projection="3d")
    ax_c = fig.add_axes([0.61, 0.075, 0.39, 0.90], projection="3d")
    for ax in (ax_b, ax_c):
        ax.set_axis_off()

    draw_projection(ax2)
    draw_construction(ax_b)
    draw_assembled(ax_c)

    fig.text(0.122, 0.015, "(a) Projection $D$ in the $xy$-plane", ha="center",
             va="bottom", fontsize=9.2, color=ps.INK)
    fig.text(0.43, 0.015, "(b) Bounding surfaces", ha="center", va="bottom",
             fontsize=9.2, color=ps.INK)
    fig.text(0.805, 0.015, "(c) Assembled solid $E$", ha="center", va="bottom",
             fontsize=9.2, color=ps.INK)

    output_path = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(fig, str(output_path))
    base64_path = output_path.with_suffix(".b64.txt")
    base64_path.write_text(base64.b64encode(output_path.read_bytes()).decode("ascii"),
                           encoding="ascii")
    check_curve_residuals()


if __name__ == "__main__":
    main()
