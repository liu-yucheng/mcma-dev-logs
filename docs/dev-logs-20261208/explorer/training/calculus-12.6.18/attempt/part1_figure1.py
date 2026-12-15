"""Draw the hyperboloid of one sheet x^2 / 4 - y^2 + z^2 / 16 = 1 with its three traces.

The sketch compresses the z-direction, so that the waist ellipse and the two hyperbolas fit
one square panel at a readable size.
"""
import pathlib
import sys

import numpy as np
from PIL import Image

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

Z_SQUEEZE = 1.0
HEIGHT = 1.05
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
    """Render the wireframe hyperboloid and its three principal traces."""
    height = np.linspace(-HEIGHT, HEIGHT, 70)
    angle = np.linspace(0.0, 2.0 * np.pi, 170)
    height_grid, angle_grid = np.meshgrid(height, angle)
    scale = np.sqrt(1.0 + height_grid ** 2)
    x_grid = 2.0 * scale * np.cos(angle_grid)
    y_grid = height_grid
    z_grid = Z_SQUEEZE * 4.0 * scale * np.sin(angle_grid)

    figure, axes = figkit.empty_3d((6.4, 3.1))
    axes.set_position([0.00, 0.06, 0.46, 0.88])
    axes.set_box_aspect((1.0, 1.0, 1.0), zoom=1.28)
    figkit.surface(axes, x_grid, y_grid, z_grid, stride=4, alpha=0.60)

    closed = np.linspace(0.0, 2.0 * np.pi, 360)
    figkit.curve(axes, (2.0 * np.cos(closed), np.zeros_like(closed), 2.4 * np.sin(closed)),
                 figkit.TRACE_RED)
    branch = np.linspace(-HEIGHT, HEIGHT, 200)
    figkit.curve(axes, (np.zeros_like(branch), branch, 2.4 * np.sqrt(1.0 + branch ** 2)),
                 figkit.TRACE_BLUE)
    figkit.curve(axes, (np.zeros_like(branch), branch, -2.4 * np.sqrt(1.0 + branch ** 2)),
                 figkit.TRACE_BLUE)
    figkit.curve(axes, (2.0 * np.sqrt(1.0 + branch ** 2), branch, np.zeros_like(branch)),
                 figkit.TRACE_TEAL)
    figkit.curve(axes, (-2.0 * np.sqrt(1.0 + branch ** 2), branch, np.zeros_like(branch)),
                 figkit.TRACE_TEAL)

    axes.set_xlim(-4.0, 4.0)
    axes.set_ylim(-4.0, 4.0)
    axes.set_zlim(-4.0, 4.0)
    figkit.view(axes, 16, -130)
    figkit.axes_3d(axes, 3.75, offsets={"x": (14, -7), "y": (-17, -2), "z": (2, 11)})
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.56, 0.16, 0.36, 0.66], axes, plane="xy")
    figkit.save(figure, output, axes)
    trim_white_border(output)


if __name__ == "__main__":
    main()
