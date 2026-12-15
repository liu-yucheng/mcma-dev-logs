"""Draw the circular cylinder x^2 + z^2 = 1 with its circular directrix in red."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the tube, the directrix circle, and the three axes."""
    height = np.linspace(-0.95, 0.95, 40)
    angle = np.linspace(0.0, 2.0 * np.pi, 121)
    height_grid, angle_grid = np.meshgrid(height, angle)
    x_grid = np.cos(angle_grid)
    y_grid = height_grid
    z_grid = np.sin(angle_grid)

    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.45, stride=8)

    circle_angle = np.linspace(0.0, 2.0 * np.pi, 300)
    figkit.curve(axes, (np.cos(circle_angle), np.zeros_like(circle_angle),
                        np.sin(circle_angle)), figkit.TRACE_RED)

    axes.set_xlim(-1.9, 1.9)
    axes.set_ylim(-1.9, 1.9)
    axes.set_zlim(-1.7, 1.7)
    figkit.view(axes, 20, -40)
    figkit.axes_3d(axes, 1.8, offsets={"x": (9, -8), "y": (5, 11), "z": (1, 9)})
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"))


if __name__ == "__main__":
    main()
