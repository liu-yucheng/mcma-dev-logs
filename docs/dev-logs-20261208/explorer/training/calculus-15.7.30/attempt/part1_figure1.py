"""Draw the cylinder of exercise 15.7.30 and its three projections.

The solid is the part of the cylinder y^2 + z^2 = 9 between the planes x = -2 and x = 2.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

RADIUS = 3.0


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
    """Draw the lateral surface of the cylinder and the two circles that end it."""
    along_x = np.linspace(-2.0, 2.0, 20)
    angle = np.linspace(0.0, 2.0 * np.pi, 100)
    x_grid, angle_grid = np.meshgrid(along_x, angle)
    figkit.surface(axes, x_grid, RADIUS * np.cos(angle_grid), RADIUS * np.sin(angle_grid),
                   alpha=0.40, stride=3)
    for end in (-2.0, 2.0):
        figkit.curve(axes, (np.full_like(angle, end), RADIUS * np.cos(angle),
                            RADIUS * np.sin(angle)))
    axes.set_xlim(-3.4, 3.4)
    axes.set_ylim(-3.4, 3.4)
    axes.set_zlim(-3.4, 3.4)
    figkit.view(axes, 17, -58)
    figkit.axes_3d(axes, 3.25, offsets={"x": (10, -6), "y": (12, -4), "z": (-8, 2)})


def draw_projection_xy(axes):
    """Draw the rectangle that the cylinder casts on the xy-plane."""
    fill_polygon(axes, [-2.0, 2.0, 2.0, -2.0, -2.0], [-3.0, -3.0, 3.0, 3.0, -3.0])
    figkit.axes_2d(axes, (-4.4, 4.4), (-4.4, 4.4), ticks={"x": [-2, 2], "y": [-3, 3]})
    axes.text(-1.15, 1.65, "$D_1$", fontsize=11, ha="center", va="center")


def draw_projection_yz(axes):
    """Draw the disk that the cylinder casts on the yz-plane."""
    angle = np.linspace(0.0, 2.0 * np.pi, 240)
    fill_polygon(axes, RADIUS * np.cos(angle), RADIUS * np.sin(angle))
    figkit.axes_2d(axes, (-4.4, 4.4), (-4.4, 4.4), x_label="y", y_label="z",
                   ticks={"x": [-3, 3], "y": [-3, 3]})
    axes.text(-1.35, 1.35, "$D_2$", fontsize=11, ha="center", va="center")
    axes.text(1.55, 3.00, "$y^2+z^2=9$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_xz(axes):
    """Draw the rectangle that the cylinder casts on the xz-plane."""
    fill_polygon(axes, [-2.0, 2.0, 2.0, -2.0, -2.0], [-3.0, -3.0, 3.0, 3.0, -3.0])
    figkit.axes_2d(axes, (-4.4, 4.4), (-4.4, 4.4), x_label="x", y_label="z",
                   ticks={"x": [-2, 2], "y": [-3, 3]})
    axes.text(-1.15, 1.65, "$D_3$", fontsize=11, ha="center", va="center")


def main() -> None:
    """Assemble the panel that the solution shows after the six orders are set up."""
    figure = figkit.plt.figure(figsize=(6.0, 4.9))
    scene = add_three_dimensional_panel(figure, [0.14, 0.34, 0.72, 0.64])
    draw_boundary_surfaces(scene)
    draw_projection_xy(figure.add_axes([0.02, 0.02, 0.29, 0.31]))
    draw_projection_yz(figure.add_axes([0.35, 0.02, 0.29, 0.31]))
    draw_projection_xz(figure.add_axes([0.68, 0.02, 0.29, 0.31]))
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=scene)


if __name__ == "__main__":
    main()
