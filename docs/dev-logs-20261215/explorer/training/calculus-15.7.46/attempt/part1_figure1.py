"""Draw the projection and the three-dimensional solid cone.

The left panel shows the projection disk in the xy-plane.
The right panel shows the cone with its curved blue-violet surface and
translucent tan top face.
"""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps


def draw_mixed_axes(ax, names=("x", "y", "z"), reach=None, labelpad=11, line_zorder=1):
    """Draw signed x and y axes and a positive-only z axis."""
    limits = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    if reach is None:
        reaches = [0.92 * max(abs(value) for value in pair) for pair in limits]
    else:
        reaches = list(reach)

    origin = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    signs = (((1.0, -1.0), 0), ((1.0, -1.0), 1), ((1.0, 0.0), 2))
    for (positive_sign, negative_sign), axis_index in signs:
        reach_value = reaches[axis_index]
        positive_tip = [0.0, 0.0, 0.0]
        positive_tip[axis_index] = positive_sign * reach_value
        if negative_sign:
            negative_tail = [0.0, 0.0, 0.0]
            negative_tail[axis_index] = negative_sign * reach_value
            ax.plot(
                [negative_tail[0], 0.0],
                [negative_tail[1], 0.0],
                [negative_tail[2], 0.0],
                color=ps.INK,
                lw=0.9,
                zorder=line_zorder,
            )
        ax.plot(
            [0.0, positive_tip[0]],
            [0.0, positive_tip[1]],
            [0.0, positive_tip[2]],
            color=ps.INK,
            lw=0.9,
            zorder=line_zorder,
        )
        tip_2d = proj3d.proj_transform(*positive_tip, ax.get_proj())[:2]
        vx, vy = tip_2d[0] - origin[0], tip_2d[1] - origin[1]
        norm = max(np.hypot(vx, vy), 1e-9)
        ax.annotate(
            "",
            xy=tip_2d,
            xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
            textcoords="offset points",
            arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95, mutation_scale=8, shrinkA=0, shrinkB=0),
            zorder=20,
        )
        ax.annotate(
            "$%s$" % names[axis_index],
            xy=tip_2d,
            xytext=(labelpad * vx / norm, labelpad * vy / norm),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=12,
            color=ps.INK,
            zorder=21,
        )


def main() -> None:
    """Build, save, and encode the projection-and-solid figure."""
    ps.style()
    height = 1.0

    fig = plt.figure(figsize=(6.4, 3.2))
    ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False

    xs = np.linspace(-height, height, 600)
    half_width = np.sqrt(np.maximum(height**2 - xs**2, 0.0))
    ps.region_2d(ax2, xs, -half_width, half_width)
    ps.axes_2d(
        ax2,
        (-1.32 * height, 1.32 * height),
        (-1.32 * height, 1.32 * height),
        xticks=(-height, height),
        yticks=(-height, height),
    )
    ps.region_label(ax2, -1.29 * height, 1.15 * height, "$x^2+y^2=h^2$", fontsize=8.0)
    ax2.text(0.47 * height, -0.47 * height, "$D$", fontsize=11, ha="center", va="center", color=ps.INK)

    theta = np.linspace(0.0, 2.0 * np.pi, 59)
    z_values = np.linspace(0.0, height, 35)
    theta_grid, z_grid = np.meshgrid(theta, z_values)
    cone_x = z_grid * np.cos(theta_grid)
    cone_y = z_grid * np.sin(theta_grid)
    cone_z = z_grid
    ps.surface(ax3, cone_x, cone_y, cone_z, alpha=0.52, stride=2)

    rim_theta = np.linspace(0.0, 2.0 * np.pi, 241)
    rim = np.column_stack((height * np.cos(rim_theta), height * np.sin(rim_theta), np.full_like(rim_theta, height)))
    ps.plane(ax3, rim[:-1], face=ps.PLANE_FACE, alpha=0.48, edge="none", zorder=5)
    ps.curve(ax3, rim[:, 0], rim[:, 1], rim[:, 2], color=ps.SURFACE_WIRE, linewidth=1.8, zorder=9)

    # Projected disk x^2 + y^2 <= h^2 in the plane z = 0, plus dashed vertical
    # rays from the top rim at z = h down to the projection plane.
    shadow_theta = np.linspace(0.0, 2.0 * np.pi, 241)
    shadow_corners = np.column_stack(
        (
            height * np.cos(shadow_theta),
            height * np.sin(shadow_theta),
            np.zeros_like(shadow_theta),
        )
    )
    ps.plane(
        ax3,
        shadow_corners,
        face=ps.REGION_FILL,
        alpha=0.20,
        edge=ps.REGION_EDGE,
        linewidth=1.6,
        zorder=11,
    )
    ray_angles = np.deg2rad([30.0, 85.0, 145.0, 210.0, 280.0])
    for ray_angle in ray_angles:
        ray_x = height * np.cos(ray_angle)
        ray_y = height * np.sin(ray_angle)
        ax3.plot(
            [ray_x, ray_x],
            [ray_y, ray_y],
            [height, 0.0],
            color="#9a5a16",
            linewidth=0.95,
            linestyle=(0, (4.0, 2.6)),
            zorder=12,
        )
        ax3.scatter(
            [ray_x],
            [ray_y],
            [0.0],
            color=ps.REGION_EDGE,
            s=5,
            depthshade=False,
            zorder=13,
        )

    ps.fit_3d(ax3, [(cone_x, cone_y, cone_z), (rim[:, 0], rim[:, 1], rim[:, 2])], margin=0.12, zoom=1.38)
    ax3.view_init(elev=22, azim=30)
    draw_mixed_axes(ax3, line_zorder=1)
    ax3.text2D(
        0.015,
        0.975,
        r"project along $z$ onto $xy$-plane",
        transform=ax3.transAxes,
        fontsize=7.6,
        color="#8a4a12",
        ha="left",
        va="top",
        zorder=30,
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.78, "pad": 1.2},
    )

    ax3.scatter([height], [0.0], [height], color=ps.INK, s=5, depthshade=False, zorder=15)
    ps.label_3d(ax3, height, 0.0, height, "(h,0,h)", fontsize=8.8, dx=-27, dy=-9)
    ps.label_3d(ax3, 0.0, 0.70 * height, height, "$z=h$", fontsize=9.5, dx=-26, dy=9)

    output_png = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(fig, str(output_png))
    base64_text = base64.b64encode(output_png.read_bytes()).decode("ascii")
    (output_png.with_suffix(".b64.txt")).write_text(base64_text + "\n", encoding="ascii")
    print("saved", output_png)


if __name__ == "__main__":
    main()
