"""Draw the projection disk and the solid bounded by a paraboloid and a plane."""
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit
from mpl_toolkits.mplot3d import proj3d

figkit.style()


def axis_ray(axes, start, tip, back, side, radius, name, offset):
    """Draw one coordinate axis with the house arrow head and its italic label."""
    start = np.array(start, float)
    tip = np.array(tip, float)
    back = np.array(back, float)
    side = np.array(side, float)
    axes.plot([start[0], tip[0]], [start[1], tip[1]], [start[2], tip[2]],
              color=figkit.INK, lw=0.9, zorder=8)
    for sign in (1.0, -1.0):
        corner = tip + back * radius * 0.13 + side * radius * 0.13 * 0.72 * sign
        axes.plot([tip[0], corner[0]], [tip[1], corner[1]], [tip[2], corner[2]],
                  color=figkit.INK, lw=0.9, zorder=9)
    tip_x, tip_y, _ = proj3d.proj_transform(tip[0], tip[1], tip[2], axes.get_proj())
    axes.annotate("$%s$" % name, xy=(tip_x, tip_y), xytext=offset, textcoords="offset points",
                  fontsize=11, color=figkit.INK, ha="center", va="center", zorder=12)


def left_panel(axes):
    """Draw the unit disk that is the projection of the solid onto the yz plane."""
    angle = np.linspace(0.0, 2.0 * np.pi, 400)
    axes.fill(np.cos(angle), np.sin(angle), color=figkit.color_for("body"), alpha=0.26,
              edgecolor=figkit.color_for("body"), linewidth=1.0, zorder=2)
    figkit.axes_2d(axes, (-1.95, 2.05), (-1.55, 1.95), "y", "z",
                   ticks={"x": (1,), "y": (1,)})
    axes.text(-0.10, -1.30, r"$y^2+z^2=1$", color=figkit.color_for("body"), fontsize=9,
              ha="right", va="top", style="italic")


def right_panel(axes):
    """Draw the paraboloid x = 4 y^2 + 4 z^2 capped by the plane x = 4."""
    radius = np.linspace(0.0, 1.0, 60)
    angle = np.linspace(0.0, 2.0 * np.pi, 90)
    radius_grid, angle_grid = np.meshgrid(radius, angle)
    x_grid = 4.0 * radius_grid**2
    y_grid = radius_grid * np.cos(angle_grid)
    z_grid = radius_grid * np.sin(angle_grid)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.50, stride=4)
    figkit.plane(axes, [(4.0, -1.22, -1.22), (4.0, 1.22, -1.22),
                        (4.0, 1.22, 1.22), (4.0, -1.22, 1.22)])
    ring = np.linspace(0.0, 2.0 * np.pi, 400)
    figkit.curve(axes, (np.full_like(ring, 4.0), np.cos(ring), np.sin(ring)), figkit.TRACE_RED)
    axis_ray(axes, (-0.9, 0, 0), (5.05, 0, 0), (-1, 0, 0), (0, 0, 1), 5.05, "x", (17, -11))
    axis_ray(axes, (0, -1.55, 0), (0, 1.62, 0), (0, -1, 0), (0, 0, 1), 1.62, "y", (12, -4))
    axis_ray(axes, (0, 0, -1.55), (0, 0, 1.62), (0, 0, -1), (1, 0, 0), 1.62, "z", (0, 10))
    axes.set_axis_off()
    axes.set_xlim(-0.9, 5.2)
    axes.set_ylim(-1.6, 1.6)
    axes.set_zlim(-1.6, 1.6)
    axes.set_box_aspect((1.85, 1.0, 1.0))
    figkit.view(axes, 17, -56)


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
    figure = figkit.plt.figure(figsize=(6.5, 2.9))
    left_panel(figure.add_axes([0.010, 0.10, 0.30, 0.82]))
    right_panel(figure.add_axes([0.325, -0.02, 0.68, 1.04], projection="3d"))
    target = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.save(figure, target)
    trim_margin(target)


if __name__ == "__main__":
    main()
