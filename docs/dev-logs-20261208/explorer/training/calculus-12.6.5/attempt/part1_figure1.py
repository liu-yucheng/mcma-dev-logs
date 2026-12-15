"""Draw the parabolic cylinder z = 1 - y^2 with its parabolic trace in red."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the parabolic sheet, the trace parabola, and the three axes."""
    across = np.linspace(-1.30, 1.30, 40)
    along = np.linspace(-1.52, 1.52, 121)
    across_grid, along_grid = np.meshgrid(across, along)
    x_grid = across_grid
    y_grid = along_grid
    z_grid = 1.0 - along_grid**2

    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.45, stride=8)

    trace_y = np.linspace(-1.52, 1.52, 300)
    figkit.curve(axes, (np.zeros_like(trace_y), trace_y, 1.0 - trace_y**2), figkit.TRACE_RED)

    axes.set_xlim(-1.78, 1.78)
    axes.set_ylim(-1.78, 1.78)
    axes.set_zlim(-1.62, 1.62)
    figkit.view(axes, 20, -115)
    figkit.axes_3d(axes, 1.75, offsets={"x": (7, -7), "y": (-2, -13), "z": (1, 9)})
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xy")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"))


if __name__ == "__main__":
    main()
