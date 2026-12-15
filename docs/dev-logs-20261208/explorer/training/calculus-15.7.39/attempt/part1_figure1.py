"""Draw the region of exercise 15.7.39 and the solid that stands on it."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

# The vertical coordinate is drawn at less than half scale, so that a solid three
# units tall and one unit wide still fits beside a square panel of its base.
VERTICAL_SCALE = 0.45


def add_three_dimensional_panel(figure, rectangle):
    """Add one 3D axes inside the shared figure, with the figkit empty scene style."""
    axes = figure.add_axes(rectangle, projection="3d")
    axes.set_axis_off()
    axes.set_box_aspect((1.0, 1.0, 0.95), zoom=1.40)
    axes.computed_zorder = False
    return axes


def draw_projection_xy(axes):
    """Draw the region between the curve y = sqrt(x) and the axes."""
    parameter = np.linspace(0.0, 1.0, 220)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), np.sqrt(parameter))
    figkit.axes_2d(axes, (-0.28, 1.45), (-0.30, 1.52), ticks={"x": [1], "y": [1]})
    axes.text(0.20, 0.42, "$D$", fontsize=11, ha="center", va="center")
    axes.text(0.23, 0.99, "$y=\sqrt{x}$", fontsize=9.5, color=figkit.color_for("body"))
    axes.text(1.03, 0.55, "$x=1$", fontsize=9.5, color=figkit.color_for("body"))


def draw_solid(axes):
    """Draw the ceiling z = 1 + x + y, the two walls, and the floor."""
    along = np.linspace(0.0, 1.0, 50)
    along_x, along_y = np.meshgrid(along, along)
    x_grid = along_x
    y_grid = along_y * np.sqrt(along_x)
    z_grid = VERTICAL_SCALE * (1.0 + x_grid + y_grid)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.55, stride=4)

    height = np.linspace(0.0, 1.0, 10)
    wall_step = np.linspace(0.0, 1.0, 16)
    wall_y, wall_height = np.meshgrid(wall_step, height)
    figkit.surface(axes, np.ones_like(wall_y), wall_y,
                   wall_height * VERTICAL_SCALE * (2.0 + wall_y),
                   alpha=0.30, stride=1, face=figkit.PLANE_FILL, wire="#8a8a8a")

    wall_x, wall_height = np.meshgrid(wall_step, height)
    root = np.sqrt(wall_x)
    figkit.surface(axes, wall_x, root,
                   wall_height * VERTICAL_SCALE * (1.0 + wall_x + root),
                   alpha=0.30, stride=1, face=figkit.PLANE_FILL, wire="#8a8a8a")

    figkit.plane(axes, [(0.0, 0.0, 0.0), (1.0, 0.0, 0.0)] +
                 [(1.0 - value, np.sqrt(1.0 - value), 0.0) for value in along], alpha=0.18)

    edge = np.linspace(0.0, 1.0, 160)
    figkit.curve(axes, (np.ones_like(edge), edge, VERTICAL_SCALE * (2.0 + edge)))
    figkit.curve(axes, (edge, np.sqrt(edge), VERTICAL_SCALE * (1.0 + edge + np.sqrt(edge))))
    figkit.point(axes, (1.0, 1.0, VERTICAL_SCALE * 3.0), "$(1,1,3)$", offset=(-0.44, 0.00, -0.03))
    figkit.note(axes, (0.06, 0.55, VERTICAL_SCALE * 2.55), "$z=1+x+y$", size=9.5)

    axes.set_xlim(-0.20, 1.36)
    axes.set_ylim(-0.20, 1.36)
    axes.set_zlim(-0.16, 1.30)
    figkit.view(axes, 20, -62)
    figkit.axes_3d(axes, 1.30, offsets={"x": (12, -6), "y": (12, -4), "z": (2, 10)})


def main() -> None:
    """Assemble the two panels that the solution shows."""
    figure = figkit.plt.figure(figsize=(6.0, 2.9))
    draw_projection_xy(figure.add_axes([0.02, 0.04, 0.34, 0.92]))
    scene = add_three_dimensional_panel(figure, [0.34, 0.02, 0.64, 0.96])
    draw_solid(scene)
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=scene)


if __name__ == "__main__":
    main()
