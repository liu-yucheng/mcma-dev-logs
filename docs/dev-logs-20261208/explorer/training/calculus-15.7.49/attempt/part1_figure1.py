"""Draw the three panels for the solid under the plane z = y.

Left: the quarter disk that the solid projects onto.  Middle: the solid, with
the quarter cylinder wall, the floor, and the plane `z = y`.  Right: the same
solid seen along the x-axis, so the face x = 0 appears as the triangle
`0 <= y <= 1`, `0 <= z <= y`.
"""

import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit


def trim_margins(path: pathlib.Path, margin: int = 6) -> None:
    """Remove the white margin that the 3D axes leaves around the artwork."""
    image = Image.open(path).convert("RGB")
    box = ImageChops.difference(image, Image.new("RGB", image.size, (255, 255, 255))).getbbox()
    left, top, right, bottom = box
    box = (max(left - margin, 0), max(top - margin, 0),
           min(right + margin, image.width), min(bottom + margin, image.height))
    image.crop(box).save(path)


def draw_solid(axes, wall_alpha: float, plane_alpha: float, wire_color) -> None:
    """Draw the wall, the floor, the slanted top, and the meeting curve."""
    angle = np.linspace(0.0, np.pi / 2, 60)
    level = np.linspace(0.0, 1.0, 30)
    angle_grid, level_grid = np.meshgrid(angle, level)
    figkit.surface(axes, np.cos(angle_grid), np.sin(angle_grid),
                   level_grid * np.sin(angle_grid), alpha=wall_alpha, stride=4,
                   wire=wire_color)

    radius = np.linspace(0.0, 1.0, 18)
    radius_grid, angle_floor = np.meshgrid(radius, angle)
    figkit.surface(axes, radius_grid * np.cos(angle_floor), radius_grid * np.sin(angle_floor),
                   np.zeros_like(radius_grid), alpha=0.28, stride=3, wire=wire_color)

    figkit.surface(axes, radius_grid * np.cos(angle_floor), radius_grid * np.sin(angle_floor),
                   radius_grid * np.sin(angle_floor), alpha=plane_alpha, stride=3,
                   face=figkit.PLANE_FILL, wire="#6f6f6f")
    figkit.curve(axes, (np.cos(angle), np.sin(angle), np.sin(angle)))


def main() -> None:
    """Build the three panel figure and save it next to this script."""
    figkit.style()
    figure, middle = figkit.empty_3d(figsize=(5.9, 2.30))
    middle.set_position([0.245, 0.01, 0.385, 0.985])

    # Left panel: the quarter disk in the first quadrant.
    flat = figure.add_axes([0.004, 0.02, 0.235, 0.96])
    horizontal = np.linspace(0.0, 1.0, 300)
    figkit.region_2d(flat, horizontal, np.zeros_like(horizontal),
                     np.sqrt(np.maximum(1.0 - horizontal**2, 0.0)))
    figkit.axes_2d(flat, (-0.25, 1.45), (-0.25, 1.45), ticks={"x": [1], "y": [1]})
    flat.text(0.16, 0.80, "$x^2+y^2=1$", color=figkit.color_for("body"), fontsize=9,
              ha="left", va="center")
    flat.text(0.52, 0.30, "$D$", color=figkit.INK, fontsize=10, ha="center", va="center")

    # Middle panel: the solid in the first octant.
    draw_solid(middle, wall_alpha=0.44, plane_alpha=0.30, wire_color=figkit.SURFACE_WIRE)
    radius = 1.14
    middle.set_xlim(-radius, radius)
    middle.set_ylim(-radius, radius)
    middle.set_zlim(-0.72, 1.36)
    figkit.view(middle, 18, -64)
    figkit.axes_3d(middle, radius,
                   offsets={"x": (13, -5), "y": (19, 12), "z": (2, 10)})
    figkit.note(middle, (-1.02, 0.02, 1.16), "$z=y$", color=figkit.SURFACE_EDGE,
                size=9, ha="right")

    # Right panel: the cross section at x = 0, seen along the x-axis.
    section = figure.add_axes([0.625, 0.01, 0.385, 0.985], projection="3d")
    section.set_axis_off()
    section.set_box_aspect((1.0, 1.0, 0.9))
    draw_solid(section, wall_alpha=0.14, plane_alpha=0.0, wire_color="#b9b9b9")
    figkit.plane(section, [(0.0, 0.0, 0.0), (0.0, 1.0, 0.0), (0.0, 1.0, 1.0)],
                 alpha=0.55)
    figkit.curve(section, (np.zeros(2), np.array([0.0, 1.0]), np.array([0.0, 1.0])))
    figkit.curve(section, (np.zeros(2), np.array([0.0, 1.0]), np.array([0.0, 0.0])))
    section.set_xlim(-radius, radius)
    section.set_ylim(-radius, radius)
    section.set_zlim(-0.72, 1.36)
    figkit.view(section, 33, -52)
    figkit.axes_3d(section, radius)
    figkit.note(section, (-1.02, 0.10, 0.90), "$x=0$", color=figkit.INK, size=9, ha="right")

    target = pathlib.Path(__file__).with_suffix(".png")
    figkit.flush_labels(middle)
    figkit.flush_labels(section)
    figkit.save(figure, target)
    trim_margins(target)


if __name__ == "__main__":
    main()
