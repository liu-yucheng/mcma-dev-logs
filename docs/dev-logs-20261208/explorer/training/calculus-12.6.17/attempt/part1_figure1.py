"""Draw the ellipsoid x^2 + y^2 / 36 + z^2 = 1 with one trace in each coordinate plane.

The sketch compresses the long y-direction, as the reference sketches do, so that the
object and its three traces fit one square panel.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

HALF_LENGTH_Y = 2.6
WHITE_MARGIN = 8


def trim_white_border(path: pathlib.Path) -> None:
    """Cut the empty white border that the square 3D panel leaves around the scene."""
    image = Image.open(path).convert("RGB")
    pixels = np.asarray(image)
    ink = (pixels < 250).any(axis=2)
    rows, columns = np.where(ink)
    box = (int(columns.min()) - WHITE_MARGIN, int(rows.min()) - WHITE_MARGIN,
           int(columns.max()) + WHITE_MARGIN, int(rows.max()) + WHITE_MARGIN)
    image.crop(box).save(path)


def main() -> None:
    """Render the wireframe ellipsoid and its three principal traces."""
    polar = np.linspace(0.0, np.pi, 130)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 150)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_grid = np.sin(polar_grid) * np.cos(azimuth_grid)
    y_grid = HALF_LENGTH_Y * np.cos(polar_grid)
    z_grid = np.sin(polar_grid) * np.sin(azimuth_grid)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    axes.set_position([0.00, 0.06, 0.46, 0.88])
    axes.set_box_aspect((1.0, 1.0, 1.0), zoom=1.30)
    figkit.surface(axes, x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    angle = np.linspace(0.0, 2.0 * np.pi, 360)
    figkit.curve(axes, (np.zeros_like(angle), HALF_LENGTH_Y * np.cos(angle), np.sin(angle)),
                 figkit.TRACE_RED)
    figkit.curve(axes, (np.cos(angle), np.zeros_like(angle), np.sin(angle)), figkit.TRACE_BLUE)
    figkit.curve(axes, (np.cos(angle), HALF_LENGTH_Y * np.sin(angle), np.zeros_like(angle)),
                 figkit.TRACE_TEAL)

    axes.set_xlim(-3.1, 3.1)
    axes.set_ylim(-3.1, 3.1)
    axes.set_zlim(-3.1, 3.1)
    figkit.view(axes, 15, -130)
    figkit.axes_3d(axes, 2.95, offsets={"x": (14, -7), "y": (-17, -2), "z": (2, 11)})
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xy")
    figkit.save(figure, output, axes)
    trim_white_border(output)


if __name__ == "__main__":
    main()
