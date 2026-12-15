"""Draw the elliptic paraboloid x = y^2 + 4 z^2 with one trace in each coordinate plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the paraboloid with its three traces."""
    radius = np.linspace(0.0, 1.0, 61)
    angle = np.linspace(0.0, 2.0 * np.pi, 97)
    radius_grid, angle_grid = np.meshgrid(radius, angle)
    y_grid = radius_grid * np.cos(angle_grid)
    z_grid = 0.5 * radius_grid * np.sin(angle_grid)
    x_grid = radius_grid ** 2

    figure, axes = figkit.empty_3d((6.4, 3.1))
    figkit.surface(axes, x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    # Trace in the plane x = 1, an ellipse with semi-axes 1 and 1/2.
    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(axes, (np.ones_like(trace_angle), np.cos(trace_angle),
                        0.5 * np.sin(trace_angle)), figkit.TRACE_RED)

    # Trace in the plane y = 0, the parabola x = 4 z^2.
    height = np.linspace(-0.5, 0.5, 160)
    figkit.curve(axes, (4.0 * height ** 2, np.zeros_like(height), height), figkit.TRACE_BLUE)

    # Trace in the plane z = 0, the parabola x = y^2.
    spread = np.linspace(-1.0, 1.0, 160)
    figkit.curve(axes, (spread ** 2, spread, np.zeros_like(spread)), figkit.TRACE_TEAL)

    figkit.axes_3d(axes, 1.34, offsets={"x": (12, -7), "y": (8, 12), "z": (5, 7)})
    axes.set_xlim(-0.42, 1.42)
    axes.set_ylim(-1.42, 1.42)
    axes.set_zlim(-0.88, 0.88)
    axes.set_box_aspect((1.84, 2.84, 1.76))
    figkit.view(axes, 14, -72)
    axes.set_position([0.00, 0.06, 0.46, 0.88])   # keep the 3D panel clear of the projection
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="yz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes)


if __name__ == "__main__":
    main()
