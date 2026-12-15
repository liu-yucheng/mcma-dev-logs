"""Draw the yz projection and the solid between the paraboloid and the plane."""

import base64
import sys
from pathlib import Path

import matplotlib.patheffects as path_effects
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps


def draw_solid_axes(ax: plt.Axes) -> None:
    """Draw the positive x half-axis and the signed y and z axes."""
    x_limits = ax.get_xlim()
    y_limits = ax.get_ylim()
    z_limits = ax.get_zlim()
    reaches = [
        0.95 * max(abs(value) for value in x_limits),
        0.94 * max(abs(value) for value in y_limits),
        0.94 * max(abs(value) for value in z_limits),
    ]
    origin_2d = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    specifications = [
        ((reaches[0], 0.0, 0.0), (0.0, 0.0, 0.0), "x"),
        ((0.0, reaches[1], 0.0), (0.0, -reaches[1], 0.0), "y"),
        ((0.0, 0.0, reaches[2]), (0.0, 0.0, -reaches[2]), "z"),
    ]
    for tip, tail, name in specifications:
        tip_2d = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        if name == "x":
            # The segment inside the solid lies behind the faces.
            ax.plot([tail[0], 4.0], [tail[1], 0.0], [tail[2], 0.0],
                    color=ps.INK, linewidth=0.9, zorder=1.5)
            ax.plot([4.0, tip[0]], [0.0, tip[1]], [0.0, tip[2]],
                    color=ps.INK, linewidth=0.9, zorder=12)
        else:
            ax.plot(
                [tail[0], tip[0]],
                [tail[1], tip[1]],
                [tail[2], tip[2]],
                color=ps.INK,
                linewidth=0.9,
                zorder=1.4,
            )
        direction_x = tip_2d[0] - origin_2d[0]
        direction_y = tip_2d[1] - origin_2d[1]
        length = max(float(np.hypot(direction_x, direction_y)), 1.0e-9)
        ax.annotate(
            "",
            xy=tip_2d,
            xytext=(-13.0 * direction_x / length, -13.0 * direction_y / length),
            textcoords="offset points",
            arrowprops={
                "arrowstyle": "-|>",
                "color": ps.INK,
                "lw": 0.95,
                "mutation_scale": 8,
                "shrinkA": 0,
                "shrinkB": 0,
            },
            zorder=14,
        )
        if name == "x":
            label_offset = (30.0 * direction_x / length, 30.0 * direction_y / length)
        else:
            label_offset = (11.0 * direction_x / length, 11.0 * direction_y / length)
        label = ax.annotate(
            f"${name}$",
            xy=tip_2d,
            xytext=label_offset,
            textcoords="offset points",
            ha="center",
            va="center",
            fontsize=12,
            color=ps.INK,
            zorder=15,
        )
        label.set_path_effects(
            [path_effects.withStroke(linewidth=2.6, foreground="white")]
        )


def main() -> None:
    """Create the two-panel figure, its Base64 text, and inspectable metadata."""
    ps.style()
    figure = plt.figure(figsize=(6.4, 3.2))
    projection_axes = figure.add_axes([0.02, 0.13, 0.30, 0.74])
    solid_axes = figure.add_axes([0.36, 0.00, 0.60, 1.00], projection="3d")
    solid_axes.set_axis_off()
    solid_axes.computed_zorder = False

    # Projection D: the unit disk y^2 + z^2 <= 1 in the yz-plane.
    projection_y = np.linspace(-1.0, 1.0, 401)
    half_height = np.sqrt(np.maximum(0.0, 1.0 - projection_y**2))
    projection_axes.fill_between(
        projection_y,
        -half_height,
        half_height,
        facecolor=ps.REGION_FILL,
        edgecolor=ps.REGION_EDGE,
        linewidth=1.3,
        zorder=2,
    )
    ps.axes_2d(
        projection_axes,
        (-1.42, 1.42),
        (-1.42, 1.42),
        xlabel="y",
        ylabel="z",
        xticks=(-1, 1),
        yticks=(-1, 1),
    )
    ps.region_label(
        projection_axes,
        0.24,
        1.17,
        r"$y^2+z^2=1$",
        fontsize=9.5,
        ha="left",
    )

    # Curved boundary: the paraboloid x = 4 y^2 + 4 z^2, 0 <= r <= 1.
    radii = np.linspace(0.0, 1.0, 55)
    angles = np.linspace(0.0, 2.0 * np.pi, 65)
    radius_grid, angle_grid = np.meshgrid(radii, angles, indexing="ij")
    paraboloid_x = 4.0 * radius_grid**2
    paraboloid_y = radius_grid * np.cos(angle_grid)
    paraboloid_z = radius_grid * np.sin(angle_grid)
    ps.surface(
        solid_axes,
        paraboloid_x,
        paraboloid_y,
        paraboloid_z,
        alpha=0.52,
        stride=2,
        zorder=3,
    )

    # Flat boundary: the disk y^2 + z^2 <= 1 in the plane x = 4.
    disk_angles = np.linspace(0.0, 2.0 * np.pi, 121)
    disk_corners = np.column_stack(
        [np.full_like(disk_angles, 4.0), np.cos(disk_angles), np.sin(disk_angles)]
    )
    ps.plane(solid_axes, disk_corners, alpha=0.45, zorder=6)

    # Projected disk y^2 + z^2 <= 1 in the plane x = 0, plus dashed rays
    # parallel to the x-axis from the rim at x = 4 to the projection plane.
    shadow_angles = np.linspace(0.0, 2.0 * np.pi, 181)
    shadow_corners = np.column_stack(
        [
            np.zeros_like(shadow_angles),
            np.cos(shadow_angles),
            np.sin(shadow_angles),
        ]
    )
    # The projection sits on the plane x = 0, behind the solid for this camera.
    # Its fill, ring, and rays therefore take zorders below the paraboloid so the
    # translucent surface occludes them, and they show through only faintly.
    ps.plane(
        solid_axes,
        shadow_corners,
        face=ps.REGION_FILL,
        alpha=0.22,
        edge="none",
        linewidth=0.0,
        zorder=1.0,
    )
    ps.curve(
        solid_axes,
        np.append(shadow_corners[:, 0], shadow_corners[0, 0]),
        np.append(shadow_corners[:, 1], shadow_corners[0, 1]),
        np.append(shadow_corners[:, 2], shadow_corners[0, 2]),
        color=ps.REGION_EDGE,
        linewidth=1.7,
        zorder=1.6,
    )
    ray_angles = np.deg2rad([0.0, 72.0, 144.0, 216.0, 288.0])
    for ray_angle in ray_angles:
        ray_y = np.cos(ray_angle)
        ray_z = np.sin(ray_angle)
        solid_axes.plot(
            [4.0, 0.0],
            [ray_y, ray_y],
            [ray_z, ray_z],
            color="#9a5a16",
            linewidth=0.95,
            linestyle=(0, (4.0, 2.6)),
            zorder=2.0,
        )
        solid_axes.scatter(
            [0.0],
            [ray_y],
            [ray_z],
            color=ps.REGION_EDGE,
            s=5,
            depthshade=False,
            zorder=1.7,
        )

    # Intersection of the two surfaces: x = 4, y^2 + z^2 = 1.
    rim_angles = np.linspace(0.0, 2.0 * np.pi, 361)
    rim_x = np.full_like(rim_angles, 4.0)
    rim_y = np.cos(rim_angles)
    rim_z = np.sin(rim_angles)
    ps.curve(
        solid_axes,
        rim_x,
        rim_y,
        rim_z,
        color=ps.SURFACE_FACE,
        linewidth=1.9,
        zorder=10,
    )

    ps.fit_3d(
        solid_axes,
        [
            (paraboloid_x, paraboloid_y, paraboloid_z),
            (rim_x, rim_y, rim_z),
            (np.array([4.0]), np.array([0.0]), np.array([0.0])),
        ],
        margin=0.10,
        zoom=1.30,
    )
    solid_axes.view_init(elev=22, azim=31)
    draw_solid_axes(solid_axes)
    solid_axes.text2D(
        0.015,
        0.975,
        r"project along $x$ onto $yz$-plane",
        transform=solid_axes.transAxes,
        fontsize=7.6,
        color="#8a4a12",
        ha="left",
        va="top",
        zorder=30,
        bbox={"facecolor": "white", "edgecolor": "none", "alpha": 0.78, "pad": 1.2},
    )

    output_path = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(figure, str(output_path))
    base64_text = base64.b64encode(output_path.read_bytes()).decode("ascii")
    output_path.with_suffix(".b64.txt").write_text(base64_text + "\n", encoding="ascii")

    from PIL import Image

    with Image.open(output_path) as image:
        print("Saved:", output_path)
        print("Dimensions:", image.size)
    print("Saved:", output_path.with_suffix(".b64.txt"))


if __name__ == "__main__":
    main()
