"""Draw the elliptic paraboloid y = 4 x^2 + 2 z^2 with its axis along the y-axis.

The sketch compresses the y-direction, the direction in which the bowl opens, so that the whole
patch fits one square panel.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

Y_SQUEEZE = 1.00
HALF_WIDTH = 0.52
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
    """Render the bowl as a filled surface with its mesh."""
    offset = np.linspace(-HALF_WIDTH, HALF_WIDTH, 70)
    x_grid, z_grid = np.meshgrid(offset, offset)
    y_grid = Y_SQUEEZE * (4.0 * x_grid ** 2 + 2.0 * z_grid ** 2)

    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    axes.set_box_aspect((1.0, 1.0, 1.0), zoom=1.28)
    figkit.wireframe(axes, x_grid, y_grid, z_grid, stride=6)

    axes.set_xlim(-3.3, 3.3)
    axes.set_ylim(-3.3, 3.3)
    axes.set_zlim(-3.3, 3.3)
    figkit.view(axes, 24, -66)
    figkit.axes_3d(axes, 2.78, offsets={"x": (14, -7), "y": (-17, -2), "z": (2, 11)})
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xz")
    figkit.save(figure, output, axes)
    trim_white_border(output)


if __name__ == "__main__":
    main()
