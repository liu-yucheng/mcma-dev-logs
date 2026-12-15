"""Draw the hyperboloid of two sheets -x^2 + 4 y^2 - z^2 = 4 with one trace in each coordinate plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render both sheets with the three traces."""
    height = np.linspace(1.0, 1.75, 41)
    angle = np.linspace(0.0, 2.0 * np.pi, 97)
    height_grid, angle_grid = np.meshgrid(height, angle)
    radius_grid = 2.0 * np.sqrt(height_grid ** 2 - 1.0)
    x_grid = radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    for sign in (1.0, -1.0):
        figkit.surface(axes, x_grid, sign * height_grid, z_grid, stride=4, alpha=0.60)

    # Trace in the plane y = sqrt(2), the circle x^2 + z^2 = 4.
    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(axes, (2.0 * np.cos(trace_angle), np.sqrt(2.0) * np.ones_like(trace_angle),
                        2.0 * np.sin(trace_angle)), figkit.TRACE_RED)

    # Traces in the planes x = 0 and z = 0, the two branches of 4 y^2 - z^2 = 4.
    along = np.linspace(-2.4, 2.4, 200)
    branch = np.sqrt(1.0 + along ** 2 / 4.0)
    figkit.curve(axes, (np.zeros_like(along), branch, along), figkit.TRACE_BLUE)
    figkit.curve(axes, (np.zeros_like(along), -branch, along), figkit.TRACE_BLUE)
    figkit.curve(axes, (along, branch, np.zeros_like(along)), figkit.TRACE_TEAL)
    figkit.curve(axes, (along, -branch, np.zeros_like(along)), figkit.TRACE_TEAL)

    figkit.axes_3d(axes, 3.0, offsets={"x": (14, -8), "y": (12, 10), "z": (7, 10)})
    axes.set_xlim(-3.0, 3.0)
    axes.set_ylim(-2.1, 2.1)
    axes.set_zlim(-3.0, 3.0)
    axes.set_box_aspect((6.0, 4.2, 6.0))
    figkit.view(axes, 32, -56)
    axes.set_position([0.00, 0.06, 0.46, 0.88])   # keep the 3D panel clear of the projection
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes)


if __name__ == "__main__":
    main()
