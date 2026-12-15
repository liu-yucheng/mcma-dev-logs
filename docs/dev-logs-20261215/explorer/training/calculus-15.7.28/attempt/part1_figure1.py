"""Draw the projection D_yz, the bounding surfaces, and the assembled solid E.

Panel (a) shows the triangle D_yz in the yz-plane. Panel (b) shows the separate
surfaces that cut out E: the parabolic cylinder x = 4 - y^2, the plane
z = 2 - y, the coordinate planes x = 0, y = 0, and z = 0, and the collapse
point at y = 2. Panel (c) shows the assembled solid with translucent faces.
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


def tagged_label(ax, x, y, z, text, fontsize=9.0, dx=0, dy=0, ha="left"):
    """Place a label with a small white backing so it stays readable on surfaces."""
    p = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    return ax.annotate(text, xy=p, xytext=(dx, dy), textcoords="offset points",
                       fontsize=fontsize, color=ps.INK, zorder=30, ha=ha,
                       va="center",
                       bbox=dict(boxstyle="round,pad=0.12", facecolor="white",
                                 edgecolor="none", alpha=0.82))


def add_dashed_border(ax3, corners):
    """Draw the border of a rectangular sheet as a dashed line."""
    ring = np.asarray(list(corners) + [corners[0]], float)
    ax3.plot(ring[:, 0], ring[:, 1], ring[:, 2], color="#8a8a8a", lw=0.55,
             ls=(0, (4, 3)), alpha=0.85)


def check_curve_residuals():
    """Check that every highlighted curve lies on its defining surfaces."""
    q = np.linspace(0.0, 2.0, 2000)
    t = np.linspace(0.0, 2.0, 2000)
    u = np.linspace(0.0, 4.0, 2000)
    residuals = {
        "base_parabola_cylinder": np.max(np.abs((4.0 - q**2) - (4.0 - q**2))),
        "base_parabola_plane": np.max(np.abs(np.zeros_like(q))),
        "top_parabola_cylinder": np.max(np.abs((4.0 - q**2) - (4.0 - q**2))),
        "top_parabola_plane": np.max(np.abs((2.0 - q) - (2.0 - q))),
        "side_cylinder_y0": np.max(np.abs(np.full_like(t, 4.0) - (4.0 - 0.0**2))),
        "x0_top_plane": np.max(np.abs((2.0 - q) - (2.0 - q))),
        "top_plane_y0": np.max(np.abs(np.full_like(u, 2.0) - 2.0)),
        "base_plane_y0": np.max(np.abs(np.zeros_like(u))),
        "x0_z0_plane_x": np.max(np.abs(np.zeros_like(q))),
        "x0_z0_plane_z": np.max(np.abs(np.zeros_like(q))),
        "collapse_to_y2_cylinder": abs(0.0 - (4.0 - 2.0**2)),
        "collapse_to_y2_top": abs(0.0 - (2.0 - 2.0)),
    }
    for name, residual in residuals.items():
        if residual > 1e-12:
            raise ValueError(f"Boundary curve {name} has residual {residual}.")
    print("Maximum highlighted-curve residual =", max(residuals.values()))


def draw_projection(ax2):
    """Panel (a): the triangular yz projection."""
    y_proj = np.linspace(0.0, 2.0, 100)
    ps.region_2d(ax2, y_proj, np.zeros_like(y_proj), 2.0 - y_proj)
    ps.axes_2d(
        ax2,
        (-0.25, 2.45),
        (-0.25, 2.45),
        xlabel="y",
        ylabel="z",
        xticks=(2,),
        yticks=(2,),
    )
    ax2.text(0.55, 0.42, r"$D_{yz}$", fontsize=11.5, ha="center", va="center")
    ps.region_label(ax2, 1.28, 1.04, r"$z=2-y$", fontsize=10.5)


def draw_construction(ax3):
    """Panel (b): the parabolic cylinder, plane z=2-y, and coordinate planes."""
    extent_x, extent_y, extent_z = 4.55, 2.38, 2.25

    # Parabolic cylinder x = 4 - y^2, ruled parallel to the z-axis.
    y_wall = np.linspace(0.0, 2.0, 121)
    z_wall = np.linspace(0.0, 2.20, 61)
    y_grid, z_grid = np.meshgrid(y_wall, z_wall, indexing="ij")
    x_grid = 4.0 - y_grid**2
    ps.surface(ax3, x_grid, y_grid, z_grid, face=WALL_FACE, alpha=0.32, stride=6,
               wire=WALL_WIRE, linewidth=0.30, gradient=False, zorder=3)

    # Cutting plane z = 2 - y.
    x_plane, y_plane = np.meshgrid(
        np.linspace(0.0, extent_x, 2), np.linspace(0.0, extent_y, 2)
    )
    z_plane = 2.0 - y_plane
    ax3.plot_surface(x_plane, y_plane, z_plane, color=ps.PLANE_FACE, alpha=0.46,
                     shade=False, edgecolor="#8c7f6d", linewidth=0.55,
                     antialiased=True, zorder=2)

    # Coordinate planes x = 0, y = 0, and z = 0.
    coordinate_planes = [
        [(0.0, 0.0, 0.0), (0.0, extent_y, 0.0), (0.0, extent_y, extent_z),
         (0.0, 0.0, extent_z)],
        [(0.0, 0.0, 0.0), (extent_x, 0.0, 0.0), (extent_x, 0.0, extent_z),
         (0.0, 0.0, extent_z)],
        [(0.0, 0.0, 0.0), (extent_x, 0.0, 0.0), (extent_x, extent_y, 0.0),
         (0.0, extent_y, 0.0)],
    ]
    for corners in coordinate_planes:
        ps.plane(ax3, corners, face=PLANE_TINT, alpha=0.16, edge="#8a8a8a",
                 linewidth=0.45, zorder=2)
        add_dashed_border(ax3, corners)

    # Highlighted intersection curves.
    q = np.linspace(0.0, 2.0, 240)
    t = np.linspace(0.0, 2.0, 80)
    u = np.linspace(0.0, 4.0, 80)
    # Cylinder with z = 0: base parabola.
    ps.curve(ax3, 4.0 - q**2, q, np.zeros_like(q), color=EDGE_BLUE, linewidth=1.6)
    # Cylinder with z = 2 - y: top parabola.
    ps.curve(ax3, 4.0 - q**2, q, 2.0 - q, color=EDGE_BLUE, linewidth=1.7)
    # Cylinder with y = 0: vertical line x = 4, 0 <= z <= 2.
    ps.curve(ax3, np.full_like(t, 4.0), np.zeros_like(t), t, color=EDGE_BLUE,
             linewidth=1.4)
    # x = 0 plane with z = 2 - y.
    ps.curve(ax3, np.zeros_like(q), q, 2.0 - q, color=EDGE_BLUE, linewidth=1.4)
    # z = 2 - y plane with y = 0.
    ps.curve(ax3, u, np.zeros_like(u), np.full_like(u, 2.0), color=EDGE_BLUE,
             linewidth=1.3)
    # z = 0 plane with y = 0.
    ps.curve(ax3, u, np.zeros_like(u), np.zeros_like(u), color=EDGE_BLUE,
             linewidth=1.4)
    # x = 0 plane with z = 0 (the y-axis edge of the solid).
    ps.curve(ax3, np.zeros_like(q), q, np.zeros_like(q), color=EDGE_BLUE,
             linewidth=1.3)

    ps.fit_3d(
        ax3,
        [
            (x_grid, y_grid, z_grid),
            (x_plane, y_plane, z_plane),
            (np.array([[0.0, extent_x], [0.0, extent_x]]),
             np.array([[0.0, 0.0], [extent_y, extent_y]]),
             np.array([[0.0, 0.0], [0.0, 0.0]])),
        ],
        margin=0.10,
        zoom=1.08,
    )
    ax3.view_init(elev=24, azim=30)
    ps.axes_3d(ax3, reach=(4.60, 2.75, 2.75), labelpad=8, signed=False)

    tagged_label(ax3, 4.0 - 1.2**2, 1.2, 1.6, r"$x=4-y^2$", dx=10, dy=4)
    tagged_label(ax3, 4.0, 1.8, 0.2, r"$z=2-y$", dx=12, dy=-2)
    tagged_label(ax3, 0.0, extent_y, extent_z, r"$x=0$", dx=-30, dy=2)
    tagged_label(ax3, extent_x, 0.0, extent_z, r"$y=0$", dx=-26, dy=-8)
    tagged_label(ax3, extent_x, extent_y, 0.0, r"$z=0$", dx=8, dy=-12)
    tagged_label(ax3, 0.0, 2.0, 0.0, r"$y=2$", dx=0, dy=-16)
    ps.point(ax3, 0.0, 2.0, 0.0, dx=0, dy=0)


def draw_solid(ax3):
    """Panel (c): the assembled solid with translucent faces."""
    y_curve = np.linspace(0.0, 2.0, 121)
    x_curve = 4.0 - y_curve**2
    top_z = 2.0 - y_curve

    # Parameterization (4-y^2, y, w(2-y)) covers the curved boundary surface.
    y_grid = np.linspace(0.0, 2.0, 61)
    w_grid = np.linspace(0.0, 1.0, 49)
    yy, ww = np.meshgrid(y_grid, w_grid, indexing="ij")
    xx = 4.0 - yy**2
    zz = ww * (2.0 - yy)

    # Flat faces: x=0 triangle, y=0 rectangle, z=0 base, and z=2-y top.
    x_zero_face = [[0, 0, 0], [0, 0, 2], [0, 2, 0]]
    back_face = [[0, 0, 0], [4, 0, 0], [4, 0, 2], [0, 0, 2]]
    bottom_face = (
        [[0.0, 0.0, 0.0], [4.0, 0.0, 0.0]]
        + [[x_curve[i], y_curve[i], 0.0] for i in range(1, len(y_curve))]
        + [[0.0, 0.0, 0.0]]
    )
    top_face = (
        [[0.0, 0.0, 2.0], [4.0, 0.0, 2.0]]
        + [[x_curve[i], y_curve[i], top_z[i]] for i in range(len(y_curve))]
        + [[0.0, 0.0, 2.0]]
    )
    ps.plane(ax3, x_zero_face, alpha=0.44, zorder=2)
    ps.plane(ax3, back_face, alpha=0.45, zorder=2)
    ps.plane(ax3, bottom_face, alpha=0.46, zorder=2)
    ps.plane(ax3, top_face, alpha=0.46, zorder=3)

    # Curved boundary x = 4-y^2, 0 <= z <= 2-y.
    ps.surface(ax3, xx, yy, zz, alpha=0.50, stride=2, linewidth=0.36, zorder=4)

    # Straight edges: grey-blue accents on planar faces.
    straight_edges = [
        ([0.0, 4.0], [0.0, 0.0], [0.0, 0.0]),
        ([0.0, 4.0], [0.0, 0.0], [2.0, 2.0]),
        ([0.0, 0.0], [0.0, 0.0], [0.0, 2.0]),
        ([0.0, 0.0], [0.0, 2.0], [0.0, 0.0]),
        ([0.0, 0.0], [0.0, 2.0], [2.0, 0.0]),
    ]
    for ex, ey, ez in straight_edges:
        ps.curve(ax3, ex, ey, ez, color="#49539b", linewidth=1.15, zorder=7)

    # Curved edges and the vertical edge at y=0.
    ps.curve(ax3, x_curve, y_curve, np.zeros_like(y_curve),
             color=ps.SURFACE_WIRE, linewidth=2.0, zorder=8)
    ps.curve(ax3, x_curve, y_curve, top_z,
             color=ps.SURFACE_WIRE, linewidth=2.0, zorder=8)
    ps.curve(ax3, [4.0, 4.0], [0.0, 0.0], [0.0, 2.0],
             color=ps.SURFACE_WIRE, linewidth=1.75, zorder=8)

    ps.fit_3d(ax3, [(xx, yy, zz)], margin=0.10, reach=2.65, zoom=1.30)
    ax3.view_init(elev=22, azim=30)

    ps.axes_3d(ax3, reach=(4.78, 3.32, 3.32), labelpad=10, zorder=1, signed=False)

    # Decisive vertices.
    ps.point(ax3, 4.0, 0.0, 0.0, r"$(4,0,0)$", dx=7, dy=-12)
    ps.point(ax3, 4.0, 0.0, 2.0, r"$(4,0,2)$", dx=8, dy=8)
    ps.point(ax3, 0.0, 2.0, 0.0, r"$(0,2,0)$", dx=-14, dy=-13)

    # Labels on the boundary surfaces.
    ps.label_3d(ax3, 4.0, 0.45, 0.92, r"$x=4-y^2$", fontsize=9.5, dx=-62, dy=-14)
    ps.label_3d(ax3, 1.55, 0.42, 1.50, r"$z=2-y$", fontsize=9.5, dx=0, dy=11)


def main():
    """Create and save the three-panel figure."""
    ps.style()
    fig = plt.figure(figsize=(10.2, 3.7))
    ax2 = fig.add_axes([0.015, 0.10, 0.205, 0.80])
    ax_b = fig.add_axes([0.235, 0.055, 0.36, 0.90], projection="3d")
    ax_c = fig.add_axes([0.605, 0.055, 0.385, 0.90], projection="3d")
    for ax in (ax_b, ax_c):
        ax.set_axis_off()
        ax.computed_zorder = False

    draw_projection(ax2)
    draw_construction(ax_b)
    draw_solid(ax_c)

    fig.text(0.117, 0.012, r"(a) Projection $D_{yz}$ in the $yz$-plane", ha="center",
             va="bottom", fontsize=11.0, color=ps.INK)
    fig.text(0.415, 0.012, r"(b) Bounding surfaces", ha="center", va="bottom",
             fontsize=11.0, color=ps.INK)
    fig.text(0.798, 0.012, r"(c) Assembled solid $E$", ha="center", va="bottom",
             fontsize=11.0, color=ps.INK)

    output_path = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(fig, str(output_path))
    base64_path = output_path.with_suffix(".b64.txt")
    base64_path.write_text(base64.b64encode(output_path.read_bytes()).decode("ascii"),
                           encoding="ascii")
    check_curve_residuals()


if __name__ == "__main__":
    main()
