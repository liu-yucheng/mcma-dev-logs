"""Draw the planar projection and the three-dimensional solid E."""

import base64
from pathlib import Path
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, "attempt")
import plot_style as ps

# Camera for the right panel. The elevated view from the negative x side and the
# negative y side keeps the base D visible, separates the x and y axes, and shows
# the curved wall, the roof, and the wall x = 1 as distinct faces.
CAMERA = {
    "elev": 32.0,
    "azim": -110.0,
    "aspect": (1.35, 1.35, 0.90),
    "zoom": 1.28,
}


def draw_projection(ax2):
    """Draw the base region D in the xy-plane."""
    x_values = np.linspace(0.0, 1.0, 400)
    lower = np.zeros_like(x_values)
    upper = np.sqrt(x_values)
    ps.region_2d(ax2, x_values, lower, upper)
    ax2.plot([1.0, 1.0], [0.0, 1.0], color=ps.REGION_EDGE, lw=1.3, zorder=4)
    ps.axes_2d(
        ax2,
        (-0.12, 1.30),
        (-0.12, 1.18),
        xlabel="x",
        ylabel="y",
        xticks=(1,),
        yticks=(1,),
    )
    ps.region_label(ax2, 0.27, 0.93, r"$y=\sqrt{x}$", fontsize=9.5)
    ps.region_label(ax2, 1.04, 0.55, r"$x=1$", fontsize=9.5)
    ax2.text(0.60, 0.27, r"$D$", color=ps.INK, fontsize=11, style="italic")


def build_geometry():
    """Return polygon and surface arrays for the solid E."""
    curve_x = np.linspace(0.0, 1.0, 70)
    bottom_polygon = np.vstack(
        [
            np.column_stack([curve_x, np.zeros_like(curve_x), np.zeros_like(curve_x)]),
            np.column_stack([np.ones(2), np.linspace(0.02, 1.0, 2), np.zeros(2)]),
            np.column_stack(
                [curve_x[::-1][:-1], np.sqrt(curve_x[::-1][:-1]), np.zeros_like(curve_x[:-1])]
            ),
        ]
    )
    top_polygon = np.vstack(
        [
            np.column_stack([curve_x, np.zeros_like(curve_x), 1.0 + curve_x]),
            np.column_stack(
                [
                    np.ones(2),
                    np.linspace(0.02, 1.0, 2),
                    2.0 + np.linspace(0.02, 1.0, 2),
                ]
            ),
            np.column_stack(
                [
                    curve_x[::-1][:-1],
                    np.sqrt(curve_x[::-1][:-1]),
                    1.0 + curve_x[::-1][:-1] + np.sqrt(curve_x[::-1][:-1]),
                ]
            ),
        ]
    )

    parameter = np.linspace(0.0, 1.0, 36)
    height_parameter = np.linspace(0.0, 1.0, 36)
    t_grid, height_grid = np.meshgrid(parameter, height_parameter, indexing="ij")
    wall_x = t_grid**2
    wall_y = t_grid
    wall_z = height_grid * (1.0 + t_grid + t_grid**2)

    front_wall = np.array(
        [[0.0, 0.0, 0.0], [1.0, 0.0, 0.0], [1.0, 0.0, 2.0], [0.0, 0.0, 1.0]]
    )
    right_wall = np.array(
        [[1.0, 0.0, 0.0], [1.0, 1.0, 0.0], [1.0, 1.0, 3.0], [1.0, 0.0, 2.0]]
    )
    return bottom_polygon, top_polygon, wall_x, wall_y, wall_z, front_wall, right_wall


def _camera_direction(camera):
    """Return the unit vector from the origin toward the camera."""
    elev = np.deg2rad(camera["elev"])
    azim = np.deg2rad(camera["azim"])
    return np.array(
        [
            np.cos(elev) * np.cos(azim),
            np.cos(elev) * np.sin(azim),
            np.sin(elev),
        ]
    )


def draw_solid(ax3, geometry, camera):
    """Draw the solid E with translucent faces ordered from far to near."""
    bottom_polygon, top_polygon, wall_x, wall_y, wall_z, front_wall, right_wall = geometry
    edge_color = "#3643b8"

    faces = {
        "bottom": (bottom_polygon, 0.44),
        "front": (front_wall, 0.42),
        "right": (right_wall, 0.50),
        "top": (top_polygon, 0.44),
    }
    centroids = {
        name: np.asarray(polygon, float).mean(axis=0)
        for name, (polygon, _) in faces.items()
    }
    centroids["curved"] = np.array([wall_x.mean(), wall_y.mean(), wall_z.mean()])
    direction = _camera_direction(camera)
    order = sorted(centroids, key=lambda name: float(np.dot(centroids[name], direction)))

    for rank, name in enumerate(order):
        zorder = 2.0 + 0.1 * rank
        if name == "curved":
            ps.surface(
                ax3,
                wall_x,
                wall_y,
                wall_z,
                face=ps.SURFACE_FACE,
                alpha=0.50,
                stride=4,
                wire="#2a37a8",
                linewidth=0.32,
                zorder=zorder,
            )
        else:
            polygon, alpha = faces[name]
            ps.plane(
                ax3,
                polygon,
                face=ps.PLANE_FACE,
                alpha=alpha,
                edge=ps.PLANE_EDGE,
                linewidth=0.5,
                zorder=zorder,
            )

    x_values = np.linspace(0.0, 1.0, 240)
    y_values = np.linspace(0.0, 1.0, 160)
    z_values = np.linspace(0.0, 1.0, 80)

    ps.curve(ax3, x_values, 0.0 * x_values, 0.0 * x_values, color=edge_color, linewidth=1.35)
    ps.curve(ax3, np.ones_like(y_values), y_values, 0.0 * y_values, color=edge_color, linewidth=1.35)
    ps.curve(ax3, x_values, np.sqrt(x_values), 0.0 * x_values, color=edge_color, linewidth=1.6)

    ps.curve(ax3, 0.0 * z_values, 0.0 * z_values, z_values, color=edge_color, linewidth=1.25)
    ps.curve(ax3, np.ones_like(z_values), 0.0 * z_values, 2.0 * z_values, color=edge_color, linewidth=1.25)
    ps.curve(ax3, np.ones_like(z_values), np.ones_like(z_values), 3.0 * z_values,
             color=edge_color, linewidth=1.25)

    ps.curve(ax3, x_values, 0.0 * x_values, 1.0 + x_values, color=edge_color, linewidth=1.35)
    ps.curve(ax3, np.ones_like(y_values), y_values, 2.0 + y_values, color=edge_color, linewidth=1.35)
    ps.curve(
        ax3,
        y_values**2,
        y_values,
        1.0 + y_values + y_values**2,
        color=edge_color,
        linewidth=1.7,
    )


def main():
    """Create the figure and write its PNG and Base64 files."""
    ps.style()
    fig = plt.figure(figsize=(6.4, 3.2))
    ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    ax3 = fig.add_axes([0.36, 0.00, 0.64, 1.00], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False

    draw_projection(ax2)
    geometry = build_geometry()
    draw_solid(ax3, geometry, CAMERA)

    bottom_polygon, top_polygon, wall_x, wall_y, wall_z, _, _ = geometry
    ps.fit_3d(
        ax3,
        [
            (bottom_polygon[:, 0], bottom_polygon[:, 1], bottom_polygon[:, 2]),
            (top_polygon[:, 0], top_polygon[:, 1], top_polygon[:, 2]),
            (wall_x, wall_y, wall_z),
        ],
        margin=0.10,
        zoom=CAMERA["zoom"],
    )
    ax3.set_box_aspect(CAMERA["aspect"], zoom=CAMERA["zoom"])
    ax3.view_init(elev=CAMERA["elev"], azim=CAMERA["azim"])
    ps.axes_3d(ax3, zorder=1, signed=False)
    ps.point(ax3, 1.0, 0.0, 0.0, text=r"$(1,0,0)$", dx=5, dy=-9)
    ps.point(ax3, 1.0, 0.0, 2.0, text=r"$(1,0,2)$", dx=5, dy=2)
    ps.point(ax3, 1.0, 1.0, 3.0, text=r"$(1,1,3)$", dx=-46, dy=8)
    ps.label_3d(ax3, 1.00, 0.50, 2.50, r"$z=1+x+y$", fontsize=9.5, dx=10, dy=12)
    ps.label_3d(ax3, 0.16, 0.40, 1.56, r"$x=y^2$", fontsize=9.5, dx=-28, dy=0)

    output_path = Path("attempt/part1_figure1.png")
    ps.save(fig, str(output_path), pad=12)
    base64_path = output_path.with_suffix(".b64.txt")
    base64_path.write_text(base64.b64encode(output_path.read_bytes()).decode("ascii"), encoding="ascii")


if __name__ == "__main__":
    main()
