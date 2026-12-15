"""Draw the xz projection and the solid between the two paraboloids."""

import base64
import sys
from pathlib import Path

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps


def draw_axes(
    ax,
    signed_flags=(True, True, False),
    names=("x", "z", "y"),
    labelpad=11,
    reaches=None,
):
    """Draw coordinate axes through the origin with a separate sign choice for each axis."""
    limits = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    if reaches is None:
        reaches = [0.92 * max(abs(value) for value in pair) for pair in limits]
    else:
        reaches = [float(value) for value in reaches]
    origin_2d = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for index, (name, signed) in enumerate(zip(names, signed_flags)):
        tip = [0.0, 0.0, 0.0]
        tip[index] = reaches[index]
        tail = [0.0, 0.0, 0.0]
        if signed:
            tail[index] = -reaches[index]
        tip_2d = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot(
            [tail[0], tip[0]],
            [tail[1], tip[1]],
            [tail[2], tip[2]],
            color=ps.INK,
            lw=0.9,
            zorder=1,
        )
        vx = tip_2d[0] - origin_2d[0]
        vy = tip_2d[1] - origin_2d[1]
        norm = max(np.hypot(vx, vy), 1e-9)
        ax.annotate(
            "",
            xy=tip_2d,
            xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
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
            "$%s$" % name,
            xy=tip_2d,
            xytext=(labelpad * vx / norm, labelpad * vy / norm),
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=12,
            color=ps.INK,
            zorder=11,
        )


def label_with_leader(ax, x, y, z, text, offset, fontsize=9.5):
    """Place a label in open space and connect it to a surface point with a thin leader."""
    projected = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    ax.annotate(
        text,
        xy=projected,
        xytext=offset,
        textcoords="offset points",
        fontsize=fontsize,
        color=ps.INK,
        zorder=20,
        ha="left" if offset[0] >= 0 else "right",
        va="center",
        arrowprops=dict(
            arrowstyle="-",
            color="#555555",
            lw=0.65,
            shrinkA=2,
            shrinkB=2,
        ),
    )


def main():
    """Build the two-panel figure: orange disk projection and blue-violet 3D solid."""
    ps.style()
    figure = plt.figure(figsize=(6.4, 3.3))
    projection = figure.add_axes([0.02, 0.13, 0.30, 0.74])
    solid = figure.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    solid.set_axis_off()
    solid.computed_zorder = False

    x_values = np.linspace(-2.0, 2.0, 401)
    half_height = np.sqrt(np.maximum(0.0, 4.0 - x_values**2))
    ps.region_2d(projection, x_values, -half_height, half_height)
    angles_2d = np.linspace(0.0, 2.0 * np.pi, 361)
    projection.plot(
        2.0 * np.cos(angles_2d),
        2.0 * np.sin(angles_2d),
        color=ps.REGION_EDGE,
        lw=1.3,
        zorder=5,
    )
    ps.axes_2d(
        projection,
        (-2.8, 2.8),
        (-2.8, 2.8),
        xlabel="x",
        ylabel="z",
        xticks=(-2, 2),
        yticks=(-2, 2),
    )
    ps.region_label(projection, 0.42, 2.38, "$x^2+z^2=4$", fontsize=10.5)

    radii = np.linspace(0.0, 2.0, 73)
    angles = np.linspace(0.0, 2.0 * np.pi, 101)
    radius_grid, angle_grid = np.meshgrid(radii, angles, indexing="ij")
    x_grid = radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)
    lower_grid = radius_grid**2
    upper_grid = 8.0 - radius_grid**2

    ps.surface(
        solid,
        x_grid,
        z_grid,
        lower_grid,
        alpha=0.50,
        stride=4,
        linewidth=0.40,
        zorder=3,
    )
    ps.surface(
        solid,
        x_grid,
        z_grid,
        upper_grid,
        alpha=0.48,
        stride=4,
        linewidth=0.34,
        zorder=4,
    )

    rim_angles = np.linspace(0.0, 2.0 * np.pi, 361)
    rim_x = 2.0 * np.cos(rim_angles)
    rim_z = 2.0 * np.sin(rim_angles)
    rim_y = np.full_like(rim_angles, 4.0)
    assert np.max(np.abs(rim_y - (rim_x**2 + rim_z**2))) < 1e-12
    assert np.max(np.abs(rim_y - (8.0 - rim_x**2 - rim_z**2))) < 1e-12
    ps.curve(
        solid,
        rim_x,
        rim_z,
        rim_y,
        color="#2d38c9",
        linewidth=1.8,
        zorder=9,
    )

    # Projected disk x^2 + z^2 <= 4 in the plane y = 0, plus dashed rays
    # parallel to the y-axis from the intersection circle at y = 4.
    shadow_angles = np.linspace(0.0, 2.0 * np.pi, 241)
    shadow_corners = np.column_stack(
        [
            2.0 * np.cos(shadow_angles),
            2.0 * np.sin(shadow_angles),
            np.zeros_like(shadow_angles),
        ]
    )
    ps.plane(
        solid,
        shadow_corners,
        face=ps.REGION_FILL,
        alpha=0.20,
        edge=ps.REGION_EDGE,
        linewidth=1.6,
        zorder=11,
    )
    ray_angles = np.deg2rad([0.0, 72.0, 144.0, 216.0, 288.0])
    for ray_angle in ray_angles:
        ray_x = 2.0 * np.cos(ray_angle)
        ray_z = 2.0 * np.sin(ray_angle)
        solid.plot(
            [ray_x, ray_x],
            [ray_z, ray_z],
            [4.0, 0.0],
            color="#9a5a16",
            linewidth=0.95,
            linestyle=(0, (4.0, 2.6)),
            zorder=12,
        )
        solid.scatter(
            [ray_x],
            [ray_z],
            [0.0],
            color=ps.REGION_EDGE,
            s=5,
            depthshade=False,
            zorder=13,
        )

    ps.fit_3d(
        solid,
        [(x_grid, z_grid, lower_grid), (x_grid, z_grid, upper_grid)],
        margin=0.12,
        zoom=1.36,
    )
    solid.view_init(elev=18, azim=30)
    x_limit = max(abs(value) for value in solid.get_xlim())
    z_limit = max(abs(value) for value in solid.get_ylim())
    y_limit = max(abs(value) for value in solid.get_zlim())
    draw_axes(
        solid,
        signed_flags=(True, True, False),
        reaches=(0.92 * x_limit, 0.92 * z_limit, min(0.96 * y_limit, 8.45)),
    )
    solid.text2D(
        0.015,
        0.975,
        r"project along $y$ onto $xz$-plane",
        transform=solid.transAxes,
        fontsize=7.6,
        color="#8a4a12",
        ha="left",
        va="top",
        zorder=30,
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.78, "pad": 1.2},
    )

    ps.point(solid, 0.0, 0.0, 8.0, size=8)
    ps.label_3d(solid, 0.0, 0.0, 8.0, r"$(0,0,8)$", fontsize=9.0, dx=10, dy=0)
    label_with_leader(
        solid,
        0.0,
        1.40,
        8.0 - 1.40**2,
        r"$y=8-x^2-z^2$",
        offset=(54, 20),
        fontsize=9.5,
    )
    label_with_leader(
        solid,
        -1.15,
        1.00,
        1.15**2 + 1.00**2,
        r"$y=x^2+z^2$",
        offset=(44, -48),
        fontsize=9.5,
    )
    label_with_leader(
        solid,
        0.0,
        2.0,
        4.0,
        r"$y=4$",
        offset=(44, -8),
        fontsize=9.0,
    )

    output_path = Path("attempt/part1_figure1.png")
    ps.save(figure, str(output_path))
    encoded_image = base64.b64encode(output_path.read_bytes()).decode("ascii")
    output_path.with_suffix(".b64.txt").write_text(encoded_image + "\n", encoding="ascii")
    print("Saved:", output_path)
    print("Saved:", output_path.with_suffix(".b64.txt"))


if __name__ == "__main__":
    main()
