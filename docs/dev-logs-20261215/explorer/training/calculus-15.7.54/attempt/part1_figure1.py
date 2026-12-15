"""Draw the projection D and the solid E enclosed by the paraboloid and z = 0."""

import sys

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.colors import to_rgba
from matplotlib.patches import Circle
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import plot_style as ps


def draw_mixed_axes(ax: plt.Axes) -> None:
    """Draw signed x and y axes and the positive z half-axis through the origin."""
    origin_xy = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    specifications = [
        ((1.16, 0.0, 0.0), (-1.16, 0.0, 0.0), "x"),
        ((0.0, 1.16, 0.0), (0.0, -1.16, 0.0), "y"),
        ((0.0, 0.0, 1.30), (0.0, 0.0, 0.0), "z"),
    ]
    for tip, tail, name in specifications:
        tip_xy = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot(
            [tail[0], tip[0]],
            [tail[1], tip[1]],
            [tail[2], tip[2]],
            color=ps.INK,
            lw=0.9,
            zorder=1,
        )
        direction_x = tip_xy[0] - origin_xy[0]
        direction_y = tip_xy[1] - origin_xy[1]
        length = max(np.hypot(direction_x, direction_y), 1e-9)
        ax.annotate(
            "",
            xy=tip_xy,
            xytext=(-13.0 * direction_x / length, -13.0 * direction_y / length),
            textcoords="offset points",
            arrowprops=dict(
                arrowstyle="-|>",
                color=ps.INK,
                lw=0.95,
                mutation_scale=8,
                shrinkA=0,
                shrinkB=0,
            ),
            zorder=2,
        )
        ax.annotate(
            f"${name}$",
            xy=tip_xy,
            xytext=(11.0 * direction_x / length, 11.0 * direction_y / length),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=12,
            color=ps.INK,
            zorder=30,
        )


def draw_base_disk(ax: plt.Axes) -> None:
    """Fill the circular base z = 0 with translucent tan facets."""
    count = 120
    angles = np.linspace(0.0, 2.0 * np.pi, count + 1)
    triangles = []
    for index in range(count):
        triangles.append(
            [
                (0.0, 0.0, 0.0),
                (np.cos(angles[index]), np.sin(angles[index]), 0.0),
                (np.cos(angles[index + 1]), np.sin(angles[index + 1]), 0.0),
            ]
        )
    collection = Poly3DCollection(
        triangles,
        facecolors=[to_rgba(ps.PLANE_FACE, 0.45)] * count,
        edgecolors="none",
        linewidths=0.0,
        zorder=2,
    )
    ax.add_collection3d(collection)


def main() -> None:
    """Create the two-panel figure and save it with the reference style."""
    ps.style()
    fig = plt.figure(figsize=(6.4, 3.3))
    axis_2d = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    axis_3d = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    axis_3d.set_axis_off()
    axis_3d.computed_zorder = False

    # Left panel: the projection D is the unit disk in the xy-plane.
    projection = Circle(
        (0.0, 0.0),
        1.0,
        facecolor=ps.REGION_FILL,
        edgecolor=ps.REGION_EDGE,
        linewidth=1.3,
        zorder=2,
    )
    axis_2d.add_patch(projection)
    ps.axes_2d(
        axis_2d,
        (-1.38, 1.38),
        (-1.38, 1.38),
        xticks=(-1, 1),
        yticks=(-1, 1),
    )
    ps.region_label(
        axis_2d,
        -1.28,
        1.17,
        r"$x^2+y^2=1$",
        fontsize=9.5,
        ha="left",
    )
    ps.region_label(
        axis_2d,
        -0.55,
        0.52,
        r"$D$",
        fontsize=11,
        ha="center",
    )

    # Right panel: the solid E lies above the base disk and below the paraboloid.
    radii = np.linspace(0.0, 1.0, 41)
    angles = np.linspace(0.0, 2.0 * np.pi, 49)
    radius_grid, angle_grid = np.meshgrid(radii, angles)
    x_grid = radius_grid * np.cos(angle_grid)
    y_grid = radius_grid * np.sin(angle_grid)
    z_grid = 1.0 - radius_grid**2
    assert np.max(np.abs(z_grid[:, -1])) < 1e-14

    draw_base_disk(axis_3d)
    ps.surface(
        axis_3d,
        x_grid,
        y_grid,
        z_grid,
        alpha=0.45,
        stride=2,
        linewidth=0.36,
        zorder=3,
    )

    boundary_angles = np.linspace(0.0, 2.0 * np.pi, 400)
    boundary_x = np.cos(boundary_angles)
    boundary_y = np.sin(boundary_angles)
    boundary_z = np.zeros_like(boundary_angles)
    boundary_residual = np.abs(1.0 - boundary_x**2 - boundary_y**2 - boundary_z)
    assert np.max(boundary_residual) < 1e-14
    ps.curve(
        axis_3d,
        boundary_x,
        boundary_y,
        boundary_z,
        color="#2a35d6",
        linewidth=1.6,
        zorder=8,
    )

    ps.fit_3d(axis_3d, [(x_grid, y_grid, z_grid)], margin=0.10, reach=1.22)
    axis_3d.view_init(elev=22, azim=30)
    draw_mixed_axes(axis_3d)
    ps.point(axis_3d, 0.0, 0.0, 1.0, text=r"$(0,0,1)$", dx=10, dy=7, size=3.0)
    ps.label_3d(
        axis_3d,
        0.866,
        0.500,
        0.0,
        r"$z=0$",
        fontsize=9.5,
        dx=-8,
        dy=-14,
        zorder=25,
    )
    ps.label_3d(
        axis_3d,
        0.68,
        0.78,
        1.40,
        r"$z=1-x^2-y^2$",
        fontsize=9.5,
        dx=26,
        dy=0,
        zorder=25,
    )

    ps.save(fig, "attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
