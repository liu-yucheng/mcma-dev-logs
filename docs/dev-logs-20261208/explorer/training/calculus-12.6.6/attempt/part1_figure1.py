"""Draw the parabolic cylinder y = z^2 with its parabolic trace in red."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def main() -> None:
    """Render the parabolic sheet, the trace parabola, and the three axes."""
    across = np.linspace(-1.30, 1.30, 40)
    along = np.linspace(-1.28, 1.28, 121)
    across_grid, along_grid = np.meshgrid(across, along)
    x_grid = across_grid
    y_grid = along_grid**2
    z_grid = along_grid

    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.45, stride=8)

    trace_z = np.linspace(-1.28, 1.28, 300)
    figkit.curve(axes, (np.zeros_like(trace_z), trace_z**2, trace_z), figkit.TRACE_RED)

    axes.set_xlim(-1.95, 1.95)
    axes.set_ylim(-1.55, 2.35)
    axes.set_zlim(-1.75, 1.75)
    figkit.view(axes, 17, -60)
    figkit.axes_3d(axes, 2.05, offsets={"x": (8, -9), "y": (6, 9), "z": (1, 9)})
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="yz")
    figkit.save(figure, pathlib.Path(__file__).with_name("part1_figure1.png"))


if __name__ == "__main__":
    main()
