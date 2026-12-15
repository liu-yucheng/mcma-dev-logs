"""Draw the elliptic cone 9 x^2 - y^2 + z^2 = 0 with one trace in each coordinate plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render both nappes of the cone with its three traces."""
    height = np.linspace(0.0, 1.0, 61)
    angle = np.linspace(0.0, 2.0 * np.pi, 97)
    height_grid, angle_grid = np.meshgrid(height, angle)
    x_grid = height_grid * np.cos(angle_grid) / 3.0
    z_grid = height_grid * np.sin(angle_grid)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    for sign in (1.0, -1.0):
        figkit.surface(axes, x_grid, sign * height_grid, z_grid, stride=4, alpha=0.60)

    # Trace in the plane y = 9/10, an ellipse with semi-axes 3/10 and 9/10.
    trace_angle = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(axes, (0.3 * np.cos(trace_angle), 0.9 * np.ones_like(trace_angle),
                        0.9 * np.sin(trace_angle)), figkit.TRACE_RED)

    # Trace in the plane x = 0, the pair of rulings y = +- z.
    line = np.linspace(-0.92, 0.92, 160)
    figkit.curve(axes, (np.zeros_like(line), line, line), figkit.TRACE_BLUE)
    figkit.curve(axes, (np.zeros_like(line), line, -line), figkit.TRACE_BLUE)

    figkit.axes_3d(axes, 1.25, offsets={"x": (14, -6), "y": (12, 2), "z": (4, 9)})
    axes.set_xlim(-0.5, 0.5)
    axes.set_ylim(-1.3, 1.3)
    axes.set_zlim(-1.0, 1.0)
    axes.set_box_aspect((1.0, 2.6, 2.0))
    figkit.view(axes, 18, -42)
    axes.set_position([0.00, 0.06, 0.46, 0.88])   # keep the 3D panel clear of the projection
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"), axes)


if __name__ == "__main__":
    main()
