"""Draw the hyperbolic paraboloid y = z^2 - x^2 with the traces in its coordinate planes.

The sketch compresses the y-direction, which is the direction of the saddle, so that the two
parabolas and the pair of straight lines fit one square panel.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

Y_SQUEEZE = 1.00
HALF_WIDTH = 1.32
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
    """Render the wireframe saddle and the traces in the planes x = 0, y = 0, z = 0."""
    offset = np.linspace(-HALF_WIDTH, HALF_WIDTH, 61)
    x_grid, z_grid = np.meshgrid(offset, offset)
    y_grid = Y_SQUEEZE * (z_grid ** 2 - x_grid ** 2)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    axes.set_position([0.00, 0.06, 0.46, 0.88])
    axes.set_box_aspect((1.0, 1.0, 1.0), zoom=1.30)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.5, stride=4)

    track = np.linspace(-HALF_WIDTH, HALF_WIDTH, 240)
    figkit.curve(axes, (track, -Y_SQUEEZE * track ** 2, np.zeros_like(track)), figkit.TRACE_BLUE)
    figkit.curve(axes, (np.zeros_like(track), Y_SQUEEZE * track ** 2, track), figkit.TRACE_RED)
    figkit.curve(axes, (track, np.zeros_like(track), track), figkit.TRACE_TEAL)
    figkit.curve(axes, (track, np.zeros_like(track), -track), figkit.TRACE_TEAL)

    axes.set_xlim(-1.78, 1.78)
    axes.set_ylim(-1.78, 1.78)
    axes.set_zlim(-1.78, 1.78)
    figkit.view(axes, 26, -128)
    figkit.axes_3d(axes, 1.52, offsets={"x": (14, -7), "y": (-17, -2), "z": (2, 11)})
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xy")
    figkit.save(figure, output, axes)
    trim_white_border(output)


if __name__ == "__main__":
    main()
