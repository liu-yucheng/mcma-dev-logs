"""Draw the solid enclosed by z = x^2 + y^2 and z = 5 - x^2 - y^2.

The exercise invokes a graphing device, so the panel copies the output of such a device: a
light box around the scene, tick labels on the three near edges, and two smooth shaded
paraboloids.  The small fonts and the box edge style are deliberate.
"""
import base64
import pathlib
import sys

import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

BOX_COLOR = "#b6b6b6"
RADIAL_MAXIMUM = float(np.sqrt(2.5))
BOX_HALF = 2.0
BOX_TOP = 5.0
TICK_VALUES = (-2, -1, 1, 2)
HEIGHT_VALUES = (1, 2, 3, 4, 5)


def draw_box(axes):
    """Draw the twelve light edges of the bounding box."""
    corners = [(-BOX_HALF, -BOX_HALF), (-BOX_HALF, BOX_HALF), (BOX_HALF, -BOX_HALF), (BOX_HALF, BOX_HALF)]
    for first, second in ((0, 1), (2, 3), (0, 2), (1, 3)):
        axes.plot([corners[first][0], corners[second][0]], [corners[first][1], corners[second][1]],
                  [0.0, 0.0], color=BOX_COLOR, lw=0.6, zorder=1)
        axes.plot([corners[first][0], corners[second][0]], [corners[first][1], corners[second][1]],
                  [BOX_TOP, BOX_TOP], color=BOX_COLOR, lw=0.6, zorder=1)
    for corner in corners:
        axes.plot([corner[0], corner[0]], [corner[1], corner[1]], [0.0, BOX_TOP],
                  color=BOX_COLOR, lw=0.6, zorder=1)


def place(axes, point, text, offset, horizontal="left", vertical="center", size=8):
    """Place a short label at a 3D point with a fixed pixel offset."""
    projected_x, projected_y, _ = proj3d.proj_transform(point[0], point[1], point[2], axes.get_proj())
    axes.annotate(text, xy=(projected_x, projected_y), xytext=offset, textcoords="offset points",
                  fontsize=size, color=figkit.INK, ha=horizontal, va=vertical, zorder=13)


def draw_ticks(axes):
    """Put tick marks and small numbers on the three near edges of the box."""
    small = 0.14
    for value in TICK_VALUES:
        axes.plot([value, value], [-BOX_HALF, -BOX_HALF], [0.0, small], color=figkit.INK, lw=0.6,
                  zorder=5)
        place(axes, (value, -BOX_HALF, 0.0), "%g" % value, (0, -8), "center", "top")
        axes.plot([BOX_HALF, BOX_HALF], [value, value], [0.0, small], color=figkit.INK, lw=0.6,
                  zorder=5)
        place(axes, (BOX_HALF, value, 0.0), "%g" % value, (7, -1), "left", "center")
    for value in HEIGHT_VALUES:
        axes.plot([BOX_HALF, BOX_HALF + small], [BOX_HALF, BOX_HALF], [value, value],
                  color=figkit.INK, lw=0.6, zorder=5)
        place(axes, (BOX_HALF, BOX_HALF, value), "%g" % value, (7, 0), "left", "center")
    place(axes, (0.0, -BOX_HALF, 0.0), "$x$", (0, -22), "center", "top", size=10)
    place(axes, (BOX_HALF, 0.0, 0.0), "$y$", (28, -6), "left", "center", size=10)
    place(axes, (BOX_HALF, BOX_HALF, BOX_TOP), "$z$", (7, 4), "left", "bottom", size=10)


def main() -> None:
    """Render the two paraboloids inside a boxed frame."""
    figkit.style()
    radial = np.linspace(0.0, RADIAL_MAXIMUM, 61)
    angle = np.linspace(0.0, 2.0 * np.pi, 121)
    radial_grid, angle_grid = np.meshgrid(radial, angle)
    x_grid = radial_grid * np.cos(angle_grid)
    y_grid = radial_grid * np.sin(angle_grid)
    lower_grid = x_grid ** 2 + y_grid ** 2
    upper_grid = 5.0 - lower_grid
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, lower_grid, alpha=0.45, stride=6)
    figkit.surface(axes, x_grid, y_grid, upper_grid, alpha=0.45, stride=6)
    rim = np.linspace(0.0, 2.0 * np.pi, 361)
    figkit.curve(axes, (RADIAL_MAXIMUM * np.cos(rim), RADIAL_MAXIMUM * np.sin(rim),
                        2.5 + 0.0 * rim), figkit.TRACE_RED, width=1.1)
    draw_box(axes)
    axes.set_xlim(-BOX_HALF, BOX_HALF)
    axes.set_ylim(-BOX_HALF, BOX_HALF)
    axes.set_zlim(0.0, BOX_TOP)
    axes.set_box_aspect((1.0, 1.0, 1.05))
    figkit.view(axes, 20, -60)
    draw_ticks(axes)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xz")
    figkit.save(figure, output)
    output.with_suffix(".b64.txt").write_text(
        base64.b64encode(output.read_bytes()).decode("ascii"), encoding="utf-8")
    print("wrote", output, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
