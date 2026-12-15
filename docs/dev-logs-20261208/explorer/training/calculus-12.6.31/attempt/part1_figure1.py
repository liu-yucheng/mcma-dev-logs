"""Draw the hyperbolic paraboloid y = z^2 - x^2 / 2.

The scene is rotated so that the saddle axis y is vertical on the page, which is the
usual way a textbook draws a hyperbolic paraboloid.  The map (x, y, z) -> (z, x, y)
is a cyclic permutation of the axes, so it keeps the frame right handed, and the three
axis labels stay attached to their own coordinates.
"""
import base64
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

HALF_SPAN = 1.30
AXIS_RADIUS = 1.95
LABEL_OFFSETS = {"z": (9, 7), "x": (-2, 13), "y": (2, 11)}


def main() -> None:
    """Render the saddle surface and write the PNG file with its base64 text."""
    figkit.style()
    lateral = np.linspace(-HALF_SPAN, HALF_SPAN, 61)
    depth = np.linspace(-HALF_SPAN, HALF_SPAN, 61)
    x_grid, z_grid = np.meshgrid(lateral, depth)
    y_grid = z_grid ** 2 - 0.5 * x_grid ** 2
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, z_grid, x_grid, y_grid, alpha=0.5, stride=6)
    figkit.point(axes, (0.0, 0.0, 0.0), label=None)
    axes.set_xlim(-2.1, 2.1)
    axes.set_ylim(-2.1, 2.1)
    axes.set_zlim(-2.1, 2.1)
    figkit.view(axes, 20, -72)
    figkit.axes_3d(axes, AXIS_RADIUS, names=("z", "x", "y"), offsets=LABEL_OFFSETS)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xy")
    figkit.save(figure, output)
    output.with_suffix(".b64.txt").write_text(
        base64.b64encode(output.read_bytes()).decode("ascii"), encoding="utf-8")
    print("wrote", output, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
