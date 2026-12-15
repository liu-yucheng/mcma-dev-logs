"""Draw the elliptic cone with one trace in each coordinate plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the cone x^2 = y^2 + 4 z^2 with highlighted traces."""
    radial = np.linspace(0.04, 1.0, 120)
    angle = np.linspace(0.0, 2.0 * np.pi, 130)
    radius_grid, angle_grid = np.meshgrid(radial, angle)
    y_grid = radius_grid * np.cos(angle_grid)
    z_grid = 0.5 * radius_grid * np.sin(angle_grid)
    figure, axes = figkit.empty_3d((6.4, 3.1))
    axes.set_position([0.00, 0.06, 0.46, 0.88])
    for sign in (1.0, -1.0):
        figkit.surface(axes, sign * radius_grid, y_grid, z_grid, stride=4, alpha=0.60)
    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(axes, (np.ones_like(trace_angle), np.cos(trace_angle),
                        0.5 * np.sin(trace_angle)), figkit.TRACE_RED)
    line = np.linspace(-1.3, 1.3, 140)
    figkit.curve(axes, (line, line, np.zeros_like(line)), figkit.TRACE_BLUE)
    figkit.curve(axes, (line, 0.0 * line, 0.5 * line), figkit.TRACE_TEAL)
    figkit.axes_3d(axes, 1.30)
    axes.set_xlim(-1.5, 1.5)
    axes.set_ylim(-1.5, 1.5)
    axes.set_zlim(-1.1, 1.1)
    figkit.view(axes, 16, -66)
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="yz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes=axes)


if __name__ == "__main__":
    main()
