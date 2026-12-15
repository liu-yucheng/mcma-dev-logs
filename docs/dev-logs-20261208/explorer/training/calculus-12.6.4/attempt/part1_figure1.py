"""Draw the elliptic cylinder 4 x^2 + y^2 = 4 with its elliptic directrix in red."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the elliptic tube, the directrix ellipse, and the three axes."""
    height = np.linspace(-1.90, 1.90, 48)
    angle = np.linspace(0.0, 2.0 * np.pi, 121)
    height_grid, angle_grid = np.meshgrid(height, angle)
    x_grid = np.cos(angle_grid)
    y_grid = 2.0 * np.sin(angle_grid)
    z_grid = height_grid

    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.45, stride=8)

    ellipse_angle = np.linspace(0.0, 2.0 * np.pi, 300)
    figkit.curve(axes, (np.cos(ellipse_angle), 2.0 * np.sin(ellipse_angle),
                        np.zeros_like(ellipse_angle)), figkit.TRACE_RED)

    axes.set_xlim(-2.45, 2.45)
    axes.set_ylim(-2.45, 2.45)
    axes.set_zlim(-2.45, 2.45)
    figkit.view(axes, 18, -38)
    figkit.axes_3d(axes, 2.35, offsets={"x": (8, -8), "y": (7, 5), "z": (1, 9)})
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xy")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"))


if __name__ == "__main__":
    main()
