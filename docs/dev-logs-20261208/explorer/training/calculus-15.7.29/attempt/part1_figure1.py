"""Draw the elliptic paraboloid of exercise 15.7.29 and its three projections.

The solid is 0 <= y <= 4 - x^2 - 4 z^2. The y coordinate is drawn at half scale, because
it reaches 4 while x reaches 2 and z reaches 1.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

VERTICAL_SCALE = 0.5


def add_three_dimensional_panel(figure, rectangle):
    """Add one 3D axes inside the shared figure, with the figkit empty scene style."""
    axes = figure.add_axes(rectangle, projection="3d")
    axes.set_axis_off()
    axes.set_box_aspect((1.0, 1.0, 0.95), zoom=1.35)
    axes.computed_zorder = False
    return axes


def fill_polygon(axes, x_values, y_values):
    """Fill a closed polygon with the house region colors."""
    axes.fill(x_values, y_values, color=figkit.color_for("body"), alpha=0.26, zorder=2)
    axes.plot(x_values, y_values, color=figkit.color_for("body"), linewidth=1.0, zorder=3)


def draw_boundary_surfaces(axes):
    """Draw the paraboloid cap, its rim, and the plane y = 0."""
    radial = np.linspace(0.0, 1.0, 40)
    angle = np.linspace(0.0, 2.0 * np.pi, 90)
    radius_grid, angle_grid = np.meshgrid(radial, angle)
    x_grid = 2.0 * radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)
    y_grid = VERTICAL_SCALE * (4.0 - x_grid ** 2 - 4.0 * z_grid ** 2)
    rim_x = 2.0 * np.cos(angle)
    rim_z = np.sin(angle)
    figkit.plane(axes, list(zip(rim_x, np.zeros_like(rim_x), rim_z)), alpha=0.20)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.5, stride=3)
    figkit.curve(axes, (rim_x, np.zeros_like(rim_x), rim_z))
    figkit.point(axes, (0.0, 2.0, 0.0), "$(0,4,0)$", offset=(-0.62, 0.42, 0.28))
    axes.set_xlim(-2.45, 2.45)
    axes.set_ylim(-0.40, 2.45)
    axes.set_zlim(-1.80, 2.30)
    figkit.view(axes, 18, -130)
    figkit.axes_3d(axes, 2.20, offsets={"x": (12, -6), "y": (-24, -4), "z": (2, 10)})


def draw_projection_xy(axes):
    """Draw the region 0 <= y <= 4 - x^2 in the xy-plane."""
    parameter = np.linspace(-2.0, 2.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), 4.0 - parameter ** 2)
    figkit.axes_2d(axes, (-2.6, 2.6), (-0.7, 5.1), ticks={"x": [-2, 2], "y": [4]})
    axes.text(-1.05, 1.15, "$D_1$", fontsize=11, ha="center", va="center")
    axes.text(0.95, 4.05, "$y=4-x^2$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_yz(axes):
    """Draw the region 0 <= y <= 4 - 4 z^2 in the yz-plane."""
    parameter = np.linspace(-1.0, 1.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), 4.0 - 4.0 * parameter ** 2)
    figkit.axes_2d(axes, (-1.7, 1.7), (-0.7, 5.1), x_label="z", y_label="y",
                   ticks={"x": [-1, 1], "y": [4]})
    axes.text(-0.42, 1.05, "$D_2$", fontsize=11, ha="center", va="center")
    axes.text(0.30, 4.15, "$y=4-4z^2$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_xz(axes):
    """Draw the ellipse x^2 + 4 z^2 <= 4 in the xz-plane."""
    angle = np.linspace(0.0, 2.0 * np.pi, 240)
    fill_polygon(axes, 2.0 * np.cos(angle), np.sin(angle))
    figkit.axes_2d(axes, (-2.6, 2.6), (-1.7, 1.6), x_label="x", y_label="z",
                   ticks={"x": [-2, 2]})
    axes.text(0.0, 0.0, "$D_3$", fontsize=11, ha="center", va="center")
    axes.text(0.22, 1.18, "$x^2+4z^2=4$", fontsize=9.5, color=figkit.color_for("body"))


def main() -> None:
    """Assemble the panel that the solution shows after the six orders are set up."""
    figure = figkit.plt.figure(figsize=(6.0, 4.8))
    scene = add_three_dimensional_panel(figure, [0.13, 0.35, 0.74, 0.63])
    draw_boundary_surfaces(scene)
    draw_projection_xy(figure.add_axes([0.02, 0.02, 0.28, 0.31]))
    draw_projection_yz(figure.add_axes([0.35, 0.02, 0.28, 0.31]))
    draw_projection_xz(figure.add_axes([0.66, 0.02, 0.32, 0.31]))
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=scene)


if __name__ == "__main__":
    main()
