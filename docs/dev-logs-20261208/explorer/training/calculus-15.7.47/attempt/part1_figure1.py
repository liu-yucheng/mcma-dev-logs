"""Draw the two panels for the parabolic cylinder solid.

The left panel is the projection on the xy-plane: the region between the
parabola `y = x^2` and the line `y = 1`.  The right panel is the solid itself:
the parabolic wall, the floor `z = 0`, the roof `y + z = 1`, and the red curve
where the wall meets the roof.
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


def main() -> None:
    """Build the two panel figure and save it next to this script."""
    figkit.style()
    figure, solid_axes = figkit.empty_3d(figsize=(5.7, 2.42))
    solid_axes.set_position([0.33, -0.14, 0.67, 1.28])

    # Left panel: the parabolic region in the xy-plane.
    flat = figure.add_axes([0.03, 0.06, 0.30, 0.88])
    horizontal = np.linspace(-1.0, 1.0, 400)
    figkit.region_2d(flat, horizontal, horizontal**2, np.ones_like(horizontal))
    figkit.axes_2d(flat, (-1.60, 1.60), (-0.45, 1.45),
                   ticks={"x": [-1, 1], "y": [1]})
    flat.text(-0.62, 0.80, "$y=x^2$", color=figkit.color_for("body"), fontsize=9,
              ha="left", va="center")
    flat.text(-1.34, 0.30, "$D$", color=figkit.INK, fontsize=10, ha="center", va="center")

    # Right panel: the wall, the floor, the roof, and the meeting curve.
    across = np.linspace(-1.0, 1.0, 60)
    height = np.linspace(0.0, 1.0, 40)
    across_grid, height_grid = np.meshgrid(across, height)
    wall_top = 1.0 - across_grid**2
    figkit.surface(solid_axes, across_grid, across_grid**2, height_grid * wall_top,
                   alpha=0.40, stride=5)

    depth = np.linspace(0.0, 1.0, 16)
    across_floor, depth_grid = np.meshgrid(across, depth)
    floor_height = across_floor**2 + depth_grid * (1.0 - across_floor**2)
    figkit.surface(solid_axes, across_floor, floor_height, np.zeros_like(floor_height),
                   alpha=0.30, stride=3)

    row = np.linspace(0.0, 1.0, 16)
    across_roof, row_grid = np.meshgrid(across, row)
    roof_y = across_roof**2 + row_grid * (1.0 - across_roof**2)
    figkit.surface(solid_axes, across_roof, roof_y, 1.0 - roof_y, alpha=0.42, stride=3,
                   face=figkit.PLANE_FILL, wire="#6f6f6f")
    figkit.curve(solid_axes, (across, across**2, 1.0 - across**2))

    radius = 1.30
    solid_axes.set_xlim(-radius, radius)
    solid_axes.set_ylim(-radius, radius)
    solid_axes.set_zlim(-radius, radius)
    figkit.view(solid_axes, 24, -58)
    figkit.axes_3d(solid_axes, radius,
                   offsets={"x": (13, -6), "y": (17, 9), "z": (1, 10)})
    figkit.note(solid_axes, (-1.15, 0.10, 1.05), "$z=1-y$", color=figkit.SURFACE_EDGE,
                size=9, ha="right")
    figkit.note(solid_axes, (-1.10, 0.95, 0.15), "$y=x^2$", color=figkit.SURFACE_EDGE,
                size=9, ha="right")

    target = pathlib.Path(__file__).with_suffix(".png")
    figkit.flush_labels(solid_axes)
    figkit.save(figure, target)
    trim_margins(target)


if __name__ == "__main__":
    main()
