"""Draw the hyperboloid of two sheets y^2 / 4 - x^2 / 4 - z^2 = 1.

The scene is rotated so that the transverse axis y is vertical on the page, which makes
the two sheets stand as an upper and a lower cup.  The map (x, y, z) -> (z, x, y) is a
cyclic permutation of the axes, so the frame stays right handed and every label stays
attached to its own coordinate.
"""
import base64
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

LIMIT = 1.55
AXIS_RADIUS = 4.30
LABEL_OFFSETS = {"z": (9, 7), "x": (-2, 13), "y": (2, 11)}


def main() -> None:
    """Render the two sheets and write the PNG file with its base64 text."""
    figkit.style()
    radial = np.linspace(0.0, LIMIT, 41)
    angle = np.linspace(0.0, 2.0 * np.pi, 121)
    radius_grid, angle_grid = np.meshgrid(radial, angle)
    x_grid = 2.0 * radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)
    height = 2.0 * np.sqrt(1.0 + radius_grid ** 2)
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    for sign in (1.0, -1.0):
        figkit.surface(axes, z_grid, x_grid, sign * height, alpha=0.5, stride=4)
    axes.set_xlim(-4.6, 4.6)
    axes.set_ylim(-4.6, 4.6)
    axes.set_zlim(-4.6, 4.6)
    figkit.view(axes, 20, -60)
    figkit.axes_3d(axes, AXIS_RADIUS, names=("z", "x", "y"), offsets=LABEL_OFFSETS)
    figkit.point(axes, (0.0, 0.0, 2.0), label=None)
    figkit.point(axes, (0.0, 0.0, -2.0), label=None)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xy")
    figkit.save(figure, output)
    output.with_suffix(".b64.txt").write_text(
        base64.b64encode(output.read_bytes()).decode("ascii"), encoding="utf-8")
    print("wrote", output, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
