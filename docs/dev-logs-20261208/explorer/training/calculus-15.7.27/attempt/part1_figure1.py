"""Draw the projection, the boundary planes, and the solid of the iterated integral."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit
from mpl_toolkits.mplot3d import proj3d

figkit.style()

ORIGIN = (0.0, 0.0, 0.0)
RIGHT = (1.0, 0.0, 0.0)
FAR = (0.0, 2.0, 0.0)
HIGH = (0.0, 0.0, 1.0)
RIDGE = (1.0, 2.0, 0.0)

FACES = (
    (ORIGIN, RIGHT, HIGH),
    (ORIGIN, RIGHT, RIDGE, FAR),
    (ORIGIN, FAR, HIGH),
    (RIGHT, RIDGE, HIGH),
    (FAR, RIDGE, HIGH),
)


def axis_ray(axes, start, tip, back, side, head):
    """Draw one coordinate axis with a two stroke arrow head of the given length."""
    start = np.array(start, float)
    tip = np.array(tip, float)
    back = np.array(back, float)
    side = np.array(side, float)
    axes.plot([start[0], tip[0]], [start[1], tip[1]], [start[2], tip[2]],
              color=figkit.INK, lw=0.9, zorder=8)
    for sign in (1.0, -1.0):
        corner = tip + back * head + side * head * 0.72 * sign
        axes.plot([tip[0], corner[0]], [tip[1], corner[1]], [tip[2], corner[2]],
                  color=figkit.INK, lw=0.9, zorder=9)


def axis_label(figure, axes, tip, name, offset):
    """Place an italic axis label at a pixel offset from the projected axis tip."""
    figure.canvas.draw()
    projected = proj3d.proj_transform(tip[0], tip[1], tip[2], axes.get_proj())
    display = axes.transData.transform(projected[:2]) + np.array(offset) * figure.dpi / 72.0
    fraction = axes.transAxes.inverted().transform(display)
    axes.text2D(fraction[0], fraction[1], "$%s$" % name, transform=axes.transAxes,
                fontsize=10, color=figkit.INK, ha="center", va="center", zorder=20)


def frame(axes):
    """Set the limits, the box shape, and the camera of one 3D panel."""
    axes.set_axis_off()
    axes.patch.set_visible(False)
    axes.set_xlim(-0.22, 1.30)
    axes.set_ylim(-0.32, 2.32)
    axes.set_zlim(-0.18, 1.30)
    axes.set_box_aspect((1.0, 1.30, 1.15))
    figkit.view(axes, 20, -58)
    axis_ray(axes, (-0.22, 0, 0), (1.30, 0, 0), (-1, 0, 0), (0, 0, 1), 0.15)
    axis_ray(axes, (0, -0.32, 0), (0, 2.30, 0), (0, -1, 0), (0, 0, 1), 0.21)
    axis_ray(axes, (0, 0, -0.18), (0, 0, 1.28), (0, 0, -1), (1, 0, 0), 0.15)


def left_panel(axes):
    """Draw the triangle that the outer and middle limits describe in the xz plane."""
    axes.fill([0.0, 1.0, 0.0], [0.0, 0.0, 1.0], color=figkit.color_for("body"), alpha=0.26,
              edgecolor=figkit.color_for("body"), linewidth=1.0, zorder=2)
    figkit.axes_2d(axes, (-0.45, 1.58), (-0.40, 1.52), "x", "z", ticks={"x": (1,), "y": (1,)})
    axes.text(0.52, 0.54, r"$x+z=1$", color=figkit.color_for("body"), fontsize=10,
              ha="center", va="center", style="italic")


def surfaces_panel(axes):
    """Draw the five boundary planes as outlines and mark where the slanted planes meet."""
    for corners in FACES:
        closed = list(corners) + [corners[0]]
        axes.plot([p[0] for p in closed], [p[1] for p in closed], [p[2] for p in closed],
                  color="#9c9c9c", lw=0.55, zorder=3)
    figkit.curve(axes, (np.array([0.0, 1.0]), np.array([0.0, 2.0]), np.array([1.0, 0.0])),
                 figkit.TRACE_RED, width=1.1)
    frame(axes)


def solid_panel(axes):
    """Draw the solid with its five faces."""
    for corners in FACES:
        figkit.plane(axes, corners, alpha=0.42, color=figkit.SURFACE_FACE,
                     edge=figkit.SURFACE_WIRE)
    figkit.curve(axes, (np.array([0.0, 1.0]), np.array([0.0, 2.0]), np.array([1.0, 0.0])),
                 figkit.TRACE_RED, width=1.1)
    frame(axes)


def trim_margin(path, margin=8):
    """Crop the white margin that surrounds the drawn panels."""
    from PIL import Image, ImageChops

    image = Image.open(path).convert("RGB")
    background = Image.new("RGB", image.size, (255, 255, 255))
    box = ImageChops.difference(image, background).getbbox()
    left, top, right, bottom = box
    image.crop((max(0, left - margin), max(0, top - margin),
                min(image.width, right + margin), min(image.height, bottom + margin))).save(path)


def main() -> None:
    """Render the three panels of the figure into one PNG file."""
    figure = figkit.plt.figure(figsize=(6.4, 2.90))
    left_panel(figure.add_axes([0.005, 0.16, 0.200, 0.68]))
    surfaces_axes = figure.add_axes([0.200, -0.04, 0.395, 1.08], projection="3d")
    surfaces_panel(surfaces_axes)
    solid_axes = figure.add_axes([0.595, -0.04, 0.395, 1.08], projection="3d")
    solid_panel(solid_axes)
    for axes in (surfaces_axes, solid_axes):
        axis_label(figure, axes, (1.30, 0, 0), "x", (11, -3))
        axis_label(figure, axes, (0, 2.30, 0), "y", (10, -5))
        axis_label(figure, axes, (0, 0, 1.28), "z", (1, 9))
    target = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.save(figure, target)
    trim_margin(target)


if __name__ == "__main__":
    main()
