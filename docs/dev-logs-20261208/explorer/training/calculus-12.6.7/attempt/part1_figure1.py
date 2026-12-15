"""Draw the hyperbolic cylinder x y = 1 with its two branches and its trace in red."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

NEAR = 0.44
FAR = 2.00


def main() -> None:
    """Render the two sheets, the hyperbola at z = 0, and the three axes."""
    height = np.linspace(-1.70, 1.70, 38)
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])

    curve_x = np.concatenate([np.linspace(NEAR, FAR, 120), -np.linspace(NEAR, FAR, 120)])
    curve_y = 1.0 / curve_x
    for sign in (1.0, -1.0):
        span = np.linspace(NEAR, FAR, 120)
        sheet_x = sign * span
        sheet_y = 1.0 / sheet_x
        x_grid, z_grid = np.meshgrid(sheet_x, height)
        y_grid = np.broadcast_to(sheet_y, x_grid.shape)
        figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.45, stride=8)

    figkit.curve(axes, (curve_x, curve_y, np.zeros_like(curve_x)), figkit.TRACE_RED)

    axes.set_xlim(-2.72, 2.72)
    axes.set_ylim(-2.72, 2.72)
    axes.set_zlim(-1.95, 1.95)
    figkit.view(axes, 22, -20)
    figkit.axes_3d(axes, 2.60, offsets={"x": (9, -9), "y": (8, 4), "z": (1, 9)})
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"))


if __name__ == "__main__":
    main()
