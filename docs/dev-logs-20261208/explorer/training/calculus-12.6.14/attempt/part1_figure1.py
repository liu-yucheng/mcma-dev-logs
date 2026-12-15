"""Draw the ellipsoid 25 x^2 + 4 y^2 + z^2 = 100 with one trace in each coordinate plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

VERTICAL_SQUASH = 2.2


def main() -> None:
    """Render the ellipsoid with its three elliptical traces."""
    polar = np.linspace(0.0, np.pi, 49)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 97)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_grid = 2.0 * np.sin(polar_grid) * np.cos(azimuth_grid)
    y_grid = 5.0 * np.sin(polar_grid) * np.sin(azimuth_grid)
    z_grid = 10.0 * np.cos(polar_grid) / VERTICAL_SQUASH

    figure, axes = figkit.empty_3d((6.4, 3.1))
    figkit.surface(axes, x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    empty = np.zeros_like(trace_angle)
    # Trace in the plane z = 0, the ellipse x^2/4 + y^2/25 = 1.
    figkit.curve(axes, (2.0 * np.cos(trace_angle), 5.0 * np.sin(trace_angle), empty),
                 figkit.TRACE_RED)
    # Trace in the plane y = 0, the ellipse x^2/4 + z^2/100 = 1.
    figkit.curve(axes, (2.0 * np.cos(trace_angle), empty,
                        10.0 * np.sin(trace_angle) / VERTICAL_SQUASH), figkit.TRACE_BLUE)
    # Trace in the plane x = 0, the ellipse y^2/25 + z^2/100 = 1.
    figkit.curve(axes, (empty, 5.0 * np.cos(trace_angle),
                        10.0 * np.sin(trace_angle) / VERTICAL_SQUASH), figkit.TRACE_TEAL)

    figkit.axes_3d(axes, 5.8, offsets={"x": (15, -8), "y": (13, -4), "z": (4, 10)})
    axes.set_xlim(-2.8, 2.8)
    axes.set_ylim(-6.2, 6.2)
    axes.set_zlim(-5.6, 5.6)
    axes.set_box_aspect((2.8, 6.2, 5.6))
    figkit.view(axes, 12, -62)
    axes.set_position([0.00, 0.06, 0.46, 0.88])   # keep the 3D panel clear of the projection
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xy")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes)


if __name__ == "__main__":
    main()
