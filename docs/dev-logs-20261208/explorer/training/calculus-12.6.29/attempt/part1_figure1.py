"""Draw the elliptic cone x^2 + z^2 / 9 = y^2 with its axis along the y-axis.

The sketch compresses the z-direction, so that the elliptic cross section and the two nappes fit
one square panel.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

Z_SQUEEZE = 1.0 / 3.0
HALF_HEIGHT = 1.3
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
    """Render the two nappes of the cone as one filled surface."""
    height = np.linspace(-HALF_HEIGHT, HALF_HEIGHT, 55)
    angle = np.linspace(0.0, 2.0 * np.pi, 140)
    height_grid, angle_grid = np.meshgrid(height, angle)
    x_grid = height_grid * np.cos(angle_grid)
    y_grid = height_grid
    z_grid = 3.0 * Z_SQUEEZE * height_grid * np.sin(angle_grid)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    axes.set_position([0.00, 0.06, 0.46, 0.88])
    axes.set_box_aspect((1.0, 1.0, 1.0), zoom=1.28)
    for sign in (1.0, -1.0):
        figkit.surface(axes, sign * x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    axes.set_xlim(-2.15, 2.15)
    axes.set_ylim(-2.15, 2.15)
    axes.set_zlim(-2.15, 2.15)
    figkit.view(axes, 15, -160)
    figkit.axes_3d(axes, 1.92, offsets={"x": (30, -22), "y": (-17, 2), "z": (2, 11)})
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xz")
    figkit.save(figure, output, axes)
    trim_white_border(output)


if __name__ == "__main__":
    main()
