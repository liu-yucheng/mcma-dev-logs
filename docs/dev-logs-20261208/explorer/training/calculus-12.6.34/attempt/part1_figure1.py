"""Draw the elliptic paraboloid x = 4 (y - 2)^2 + (z - 2)^2.

The scene is rotated so that the axis of the paraboloid x is vertical on the page, which
is the usual way a textbook draws a bowl.  The map (x, y, z) -> (y, z, x) is a cyclic
permutation of the axes, so the frame stays right handed and every label stays attached
to its own coordinate.  The vertex at (0, 2, 2) is marked.
"""
import base64
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

LEVEL_MAXIMUM = 3.20
AXIS_RADIUS = 3.55
BOUND = 3.85
VERTEX = (2.0, 2.0, 0.0)
LABEL_OFFSETS = {"y": (12, -6), "z": (-16, 6), "x": (2, 11)}


def main() -> None:
    """Render the bowl and write the PNG file with its base64 text."""
    figkit.style()
    level = np.linspace(0.0, LEVEL_MAXIMUM, 61)
    angle = np.linspace(0.0, 2.0 * np.pi, 121)
    level_grid, angle_grid = np.meshgrid(level, angle)
    height = 2.0 + 0.5 * np.sqrt(level_grid) * np.cos(angle_grid)
    depth = 2.0 + np.sqrt(level_grid) * np.sin(angle_grid)
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, height, depth, level_grid, alpha=0.5, stride=4)
    axes.set_xlim(-BOUND, BOUND)
    axes.set_ylim(-BOUND, BOUND)
    axes.set_zlim(-BOUND, BOUND)
    figkit.view(axes, 18, -58)
    figkit.axes_3d(axes, AXIS_RADIUS, names=("y", "z", "x"), offsets=LABEL_OFFSETS)
    figkit.point(axes, VERTEX, label=None)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="yz")
    figkit.save(figure, output)
    output.with_suffix(".b64.txt").write_text(
        base64.b64encode(output.read_bytes()).decode("ascii"), encoding="utf-8")
    print("wrote", output, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
