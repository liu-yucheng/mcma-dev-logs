"""Draw the boundary surfaces of the solid of exercise 15.7.28 and its three projections.

The integral reads dx dz dy, so the solid is 0 <= x <= 4 - y^2, 0 <= z <= 2 - y,
0 <= y <= 2. The x coordinate is drawn at half scale, because it reaches 4 while y and z
reach 2, and the sketch then fills a square panel.
"""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

HORIZONTAL_SCALE = 0.5


def add_three_dimensional_panel(figure, rectangle):
    """Add one 3D axes inside the shared figure, with the figkit empty scene style."""
    axes = figure.add_axes(rectangle, projection="3d")
    axes.set_axis_off()
    axes.set_box_aspect((1.0, 1.0, 0.95), zoom=1.35)
    axes.computed_zorder = False
    return axes


def draw_boundary_surfaces(axes):
    """Draw the parabolic curtain, the slanted wall, and the curve where they meet."""
    step = np.linspace(0.0, 1.0, 60)
    along_z, along_y = np.meshgrid(step, step)
    y_grid = 2.0 * along_y
    z_grid = along_z * (2.0 - y_grid)
    x_grid = HORIZONTAL_SCALE * (4.0 - y_grid ** 2)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.5, stride=4)
    meet = np.linspace(0.0, 1.0, 80)
    meeting_curve = [(HORIZONTAL_SCALE * (4.0 - 4.0 * value ** 2), 2.0 * value,
                      2.0 - 2.0 * value) for value in meet]
    base = [(0.0, 0.0, 0.0)] + [(point[0], point[1], 0.0) for point in meeting_curve]
    figkit.plane(axes, base, alpha=0.18)
    wall = [(0.0, 0.0, 2.0)] + meeting_curve + [(0.0, 2.0, 0.0)]
    figkit.plane(axes, wall, alpha=0.40)
    points = np.array(meeting_curve)
    figkit.curve(axes, (points[:, 0], points[:, 1], points[:, 2]))
    figkit.point(axes, (2.0, 0.0, 2.0), "$(4,0,2)$", offset=(0.05, 0.10, 0.05))
    figkit.point(axes, (0.0, 2.0, 0.0), "$(0,2,0)$", offset=(-0.55, 0.05, 0.05))
    axes.set_xlim(-0.30, 2.55)
    axes.set_ylim(-0.30, 2.55)
    axes.set_zlim(-0.20, 2.60)
    figkit.view(axes, 19, -62)
    figkit.axes_3d(axes, 2.45, offsets={"x": (12, -6), "y": (10, -24), "z": (2, 10)})


def draw_projection_xy(axes):
    """Draw the parabolic region that the solid casts on the xy-plane."""
    parameter = np.linspace(0.0, 4.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), np.sqrt(4.0 - parameter))
    figkit.axes_2d(axes, (-0.7, 5.0), (-0.7, 2.7), ticks={"x": [4], "y": [2]})
    axes.text(1.30, 0.42, "$D_1$", fontsize=11, ha="center", va="center")
    axes.text(2.55, 1.50, "$x=4-y^2$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_yz(axes):
    """Draw the triangle that the solid casts on the yz-plane."""
    parameter = np.linspace(0.0, 2.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), 2.0 - parameter)
    figkit.axes_2d(axes, (-0.55, 2.7), (-0.55, 2.7), x_label="y", y_label="z",
                   ticks={"x": [2], "y": [2]})
    axes.text(0.72, 0.62, "$D_2$", fontsize=11, ha="center", va="center")
    axes.text(0.95, 1.22, "$y+z=2$", fontsize=9.5, color=figkit.color_for("body"))


def draw_projection_xz(axes):
    """Draw the rectangle that the solid casts on the xz-plane."""
    parameter = np.linspace(0.0, 4.0, 200)
    figkit.region_2d(axes, parameter, np.zeros_like(parameter), np.full_like(parameter, 2.0))
    figkit.axes_2d(axes, (-0.7, 5.0), (-0.6, 2.7), x_label="x", y_label="z",
                   ticks={"x": [4], "y": [2]})
    axes.text(2.0, 1.05, "$D_3$", fontsize=11, ha="center", va="center")


def main() -> None:
    """Assemble the panel that the solution shows after the limits are read."""
    figure = figkit.plt.figure(figsize=(6.0, 4.7))
    scene = add_three_dimensional_panel(figure, [0.14, 0.36, 0.72, 0.62])
    draw_boundary_surfaces(scene)
    draw_projection_xy(figure.add_axes([0.02, 0.02, 0.28, 0.30]))
    draw_projection_yz(figure.add_axes([0.35, 0.02, 0.28, 0.30]))
    draw_projection_xz(figure.add_axes([0.68, 0.02, 0.28, 0.30]))
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=scene)


if __name__ == "__main__":
    main()
