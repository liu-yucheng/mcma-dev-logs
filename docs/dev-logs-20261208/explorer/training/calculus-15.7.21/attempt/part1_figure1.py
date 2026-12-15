"""Draw the parabolic region and the solid under the plane y + z = 1."""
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
    """Draw the region x^2 <= y <= 1 in the xy plane."""
    xs = np.linspace(-1.0, 1.0, 300)
    figkit.region_2d(axes, xs, xs**2, np.ones_like(xs))
    figkit.axes_2d(axes, (-1.45, 1.55), (-0.38, 1.42), "x", "y",
                   ticks={"x": (-1, 1), "y": (1,)})
    axes.text(-1.26, 0.42, r"$y=x^2$", color=figkit.color_for("body"), fontsize=9,
              ha="left", va="center", style="italic")


def right_panel(figure, axes):
    """Draw the cylinder y = x^2, the floor z = 0, and the top y + z = 1."""
    across = np.linspace(-1.0, 1.0, 70)
    depth = np.linspace(0.0, 1.0, 40)
    across_grid, depth_grid = np.meshgrid(across, depth)
    wall_z = depth_grid * (1.0 - across_grid**2)
    figkit.surface(axes, across_grid, across_grid**2, wall_z, alpha=0.45, stride=4)
    floor_z = np.zeros_like(across_grid)
    figkit.surface(axes, across_grid, across_grid**2 + depth_grid * (1.0 - across_grid**2),
                   floor_z, alpha=0.35, stride=4, face=figkit.PLANE_FILL, wire="#6f6f6f")
    top_y = across_grid**2 + depth_grid * (1.0 - across_grid**2)
    figkit.surface(axes, across_grid, top_y, 1.0 - top_y, alpha=0.38, stride=4,
                   face=figkit.PLANE_FILL, wire="#6f6f6f")
    branch = np.linspace(-1.0, 1.0, 300)
    figkit.curve(axes, (branch, branch**2, 1.0 - branch**2), figkit.TRACE_RED)
    figkit.curve(axes, (branch, branch**2, np.zeros_like(branch)), figkit.TRACE_RED, width=1.1)
    axis_ray(axes, (-1.28, 0, 0), (1.30, 0, 0), (-1, 0, 0), (0, 0, 1), 0.17)
    axis_ray(axes, (0, -0.55, 0), (0, 1.42, 0), (0, -1, 0), (0, 0, 1), 0.17)
    axis_ray(axes, (0, 0, -0.30), (0, 0, 1.26), (0, 0, -1), (1, 0, 0), 0.17)
    axes.set_axis_off()
    axes.set_xlim(-1.32, 1.34)
    axes.set_ylim(-0.62, 1.46)
    axes.set_zlim(-0.34, 1.30)
    axes.set_box_aspect((1.0, 0.92, 0.90))
    figkit.view(axes, 22, -50)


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
    figure = figkit.plt.figure(figsize=(6.6, 2.35))
    left_panel(figure.add_axes([0.010, 0.13, 0.30, 0.72]))
    axes = figure.add_axes([0.300, -0.07, 0.71, 1.14], projection="3d")
    right_panel(figure, axes)
    axis_label(figure, axes, (1.30, 0, 0), "x", (13, -4))
    axis_label(figure, axes, (0, 1.42, 0), "y", (13, -2))
    axis_label(figure, axes, (0, 0, 1.26), "z", (2, 11))
    target = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.save(figure, target)
    trim_margin(target)


if __name__ == "__main__":
    main()
