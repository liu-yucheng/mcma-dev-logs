"""Draw the projection disk and the solid enclosed by two paraboloids."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit
from mpl_toolkits.mplot3d import proj3d

figkit.style()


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
                fontsize=11, color=figkit.INK, ha="center", va="center", zorder=20)


def left_panel(axes):
    """Draw the disk x^2 + z^2 <= 4 that both paraboloids share."""
    angle = np.linspace(0.0, 2.0 * np.pi, 400)
    axes.fill(2.0 * np.cos(angle), 2.0 * np.sin(angle), color=figkit.color_for("body"), alpha=0.26,
              edgecolor=figkit.color_for("body"), linewidth=1.0, zorder=2)
    figkit.axes_2d(axes, (-3.3, 3.4), (-2.9, 3.0), "x", "z", ticks={"x": (2,), "y": (2,)})
    axes.text(-0.12, -2.32, r"$x^2+z^2=4$", color=figkit.color_for("body"), fontsize=9,
              ha="right", va="top", style="italic")


def right_panel(figure, axes):
    """Draw both paraboloids and the circle where they intersect.

    The vertical axis of the scene is the y axis, so every point is passed in the order
    (x, z, y) and the axis labels follow that order.
    """
    radius = np.linspace(0.0, 2.35, 70)
    angle = np.linspace(0.0, 2.0 * np.pi, 100)
    radius_grid, angle_grid = np.meshgrid(radius, angle)
    x_grid = radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)
    figkit.surface(axes, x_grid, z_grid, x_grid**2 + z_grid**2, alpha=0.42, stride=4)
    figkit.surface(axes, x_grid, z_grid, 8.0 - x_grid**2 - z_grid**2, alpha=0.42, stride=4)
    ring = np.linspace(0.0, 2.0 * np.pi, 400)
    figkit.curve(axes, (2.0 * np.cos(ring), 2.0 * np.sin(ring), np.full_like(ring, 4.0)),
                 figkit.TRACE_RED)
    axis_ray(axes, (0, 0, 0), (3.45, 0, 0), (-1, 0, 0), (0, 1, 0), 0.42)
    axis_ray(axes, (0, -2.9, 0), (0, 3.1, 0), (0, -1, 0), (1, 0, 0), 0.42)
    axis_ray(axes, (0, 0, -0.6), (0, 0, 9.8), (0, 0, -1), (1, 0, 0), 0.55)
    axes.set_axis_off()
    axes.set_xlim(-3.45, 3.45)
    axes.set_ylim(-3.0, 3.1)
    axes.set_zlim(-0.8, 9.8)
    axes.set_box_aspect((1.0, 1.0, 1.55))
    figkit.view(axes, 12, -58)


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
    """Render both panels of the figure into one PNG file."""
    figure = figkit.plt.figure(figsize=(6.5, 2.95))
    left_panel(figure.add_axes([0.005, 0.08, 0.30, 0.86]))
    axes = figure.add_axes([0.245, -0.06, 0.76, 1.12], projection="3d")
    right_panel(figure, axes)
    axis_label(figure, axes, (3.45, 0, 0), "x", (14, -2))
    axis_label(figure, axes, (0, 3.1, 0), "z", (10, -8))
    axis_label(figure, axes, (0, 0, 9.8), "y", (2, 12))
    target = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.save(figure, target)
    trim_margin(target)


if __name__ == "__main__":
    main()
