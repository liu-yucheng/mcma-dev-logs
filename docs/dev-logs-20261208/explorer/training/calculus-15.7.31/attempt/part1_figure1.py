"""Draw the solid of exercise 15.7.31 and its three projections.

The solid is bounded by the parabolic cylinder y = x^2, the plane z = 0, and the plane
y + 2 z = 4, so x^2 <= y <= 4 and 0 <= z <= 2 - y/2. The y coordinate is drawn at half
scale, because it reaches 4 while x and z reach 2.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

Y_SCALE = 0.5


def add_three_dimensional_panel(figure, rectangle):
    """Add one 3D axes inside the shared figure, with the figkit empty scene style."""
    axes = figure.add_axes(rectangle, projection="3d")
    axes.set_axis_off()
    axes.set_box_aspect((1.0, 1.0, 0.95), zoom=1.35)
    axes.computed_zorder = False
    return axes


def draw_boundary_surfaces(axes):
    """Draw the sloping top, the parabolic wall, and the curve where they meet."""
    along_x = np.linspace(-2.0, 2.0, 60)
    along_y = np.linspace(0.0, 1.0, 40)
    x_grid, fraction = np.meshgrid(along_x, along_y)
    y_grid = x_grid ** 2 + fraction * (4.0 - x_grid ** 2)
    top = 2.0 - 0.5 * y_grid
    figkit.surface(axes, x_grid, Y_SCALE * y_grid, top, alpha=0.68, stride=4)
    along_height = np.linspace(0.0, 1.0, 30)
    wall_x, wall_h = np.meshgrid(along_x, along_height)
    wall_y = wall_x ** 2
    wall_z = wall_h * (2.0 - 0.5 * wall_y)
    figkit.surface(axes, wall_x, Y_SCALE * wall_y, wall_z, alpha=0.55, stride=4,
                   face=figkit.SURFACE_TEAL)
    base_curve = [(value, Y_SCALE * value ** 2, 0.0) for value in along_x[::-1]]
    figkit.plane(axes, [(2.0, Y_SCALE * 4.0, 0.0), (-2.0, Y_SCALE * 4.0, 0.0)] + base_curve[:-1],
                 alpha=0.34, color=figkit.PLANE_TAN)
    figkit.curve(axes, (along_x, Y_SCALE * along_x ** 2, 2.0 - 0.5 * along_x ** 2))
    figkit.point(axes, (0.0, 0.0, 2.0), "$(0,0,2)$", offset=(-0.95, 0.02, 0.24))
    axes.set_xlim(-2.40, 2.40)
    axes.set_ylim(-0.30, 2.45)
    axes.set_zlim(-0.30, 2.45)
    figkit.view(axes, 17, -70)
    figkit.axes_3d(axes, 2.25, offsets={"x": (12, -6), "y": (30, -18), "z": (14, 0)})


def draw_projection_xy(axes):
    """Draw the region x^2 <= y <= 4 in the xy-plane."""
    parameter = np.linspace(-2.0, 2.0, 200)
    figkit.region_2d(axes, parameter, parameter ** 2, np.full_like(parameter, 4.0))
    figkit.axes_2d(axes, (-2.6, 2.6), (-0.7, 4.8), ticks={"x": [-2, 2], "y": [4]})
    axes.text(-1.15, 3.05, "$D_1$", fontsize=11, ha="center", va="center")
    axes.text(0.85, 4.30, "$y=x^2$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_yz(axes):
    """Draw the triangle 0 <= z <= 2 - y/2 in the yz-plane."""
    parameter = np.linspace(0.0, 4.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), 2.0 - 0.5 * parameter)
    figkit.axes_2d(axes, (-0.8, 4.7), (-0.7, 3.0), x_label="y", y_label="z",
                   ticks={"x": [4], "y": [2]})
    axes.text(0.95, 0.55, "$D_2$", fontsize=11, ha="center", va="center")
    axes.text(1.95, 1.35, "$y+2z=4$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_xz(axes):
    """Draw the region 0 <= z <= 2 - x^2/2 in the xz-plane."""
    parameter = np.linspace(-2.0, 2.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), 2.0 - 0.5 * parameter ** 2)
    figkit.axes_2d(axes, (-2.6, 2.6), (-0.7, 3.0), x_label="x", y_label="z",
                   ticks={"x": [-2, 2], "y": [2]})
    axes.text(-1.15, 0.55, "$D_3$", fontsize=11, ha="center", va="center")
    axes.text(0.62, 2.45, "$z=2-x^2/2$", fontsize=9.5, color=figkit.color_for("body"))


def main() -> None:
    """Assemble the panel that the solution shows after the six orders are set up."""
    figure = figkit.plt.figure(figsize=(6.0, 4.9))
    scene = add_three_dimensional_panel(figure, [0.13, 0.34, 0.74, 0.64])
    draw_boundary_surfaces(scene)
    draw_projection_xy(figure.add_axes([0.02, 0.02, 0.29, 0.31]))
    draw_projection_yz(figure.add_axes([0.35, 0.02, 0.29, 0.31]))
    draw_projection_xz(figure.add_axes([0.68, 0.02, 0.29, 0.31]))
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=scene)


if __name__ == "__main__":
    main()
