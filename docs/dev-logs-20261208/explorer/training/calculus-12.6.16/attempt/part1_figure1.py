"""Draw the elliptic paraboloid 4 x^2 + 9 y^2 + z = 0 with one trace in each coordinate plane."""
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
    x_grid = 0.5 * radius_grid * np.cos(angle_grid)
    y_grid = radius_grid * np.sin(angle_grid) / 3.0
    z_grid = -radius_grid ** 2

    figure, axes = figkit.empty_3d((6.4, 3.1))
    figkit.surface(axes, x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    # Trace in the plane z = -1, the ellipse 4 x^2 + 9 y^2 = 1.
    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(axes, (0.5 * np.cos(trace_angle), np.sin(trace_angle) / 3.0,
                        -np.ones_like(trace_angle)), figkit.TRACE_RED)

    # Trace in the plane y = 0, the parabola z = -4 x^2.
    spread = np.linspace(-0.5, 0.5, 160)
    figkit.curve(axes, (spread, np.zeros_like(spread), -4.0 * spread ** 2), figkit.TRACE_BLUE)

    # Trace in the plane x = 0, the parabola z = -9 y^2.
    narrow = np.linspace(-1.0 / 3.0, 1.0 / 3.0, 160)
    figkit.curve(axes, (np.zeros_like(narrow), narrow, -9.0 * narrow ** 2), figkit.TRACE_TEAL)

    figkit.axes_3d(axes, 1.35, offsets={"x": (15, -6), "y": (16, 2), "z": (4, 8)})
    axes.set_xlim(-0.72, 0.72)
    axes.set_ylim(-0.5, 0.5)
    axes.set_zlim(-1.32, 1.32)
    axes.set_box_aspect((1.44, 1.0, 2.64))
    figkit.view(axes, 20, -64)
    axes.set_position([0.00, 0.06, 0.46, 0.88])   # keep the 3D panel clear of the projection
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xy")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes)


if __name__ == "__main__":
    main()
