"""Draw the two panels for the solid under the paraboloid z = 1 - x^2 - y^2.

Left: the unit disk that the solid projects onto.  Right: the solid itself,
capped by the paraboloid and closed by the disk in the plane z = 0.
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
    figure, solid_axes = figkit.empty_3d(figsize=(5.6, 2.42))
    solid_axes.set_position([0.34, -0.10, 0.66, 1.20])

    # Left panel: the unit disk.
    flat = figure.add_axes([0.02, 0.06, 0.30, 0.88])
    horizontal = np.linspace(-1.0, 1.0, 400)
    upper = np.sqrt(np.maximum(1.0 - horizontal**2, 0.0))
    figkit.region_2d(flat, horizontal, -upper, upper)
    figkit.axes_2d(flat, (-1.35, 1.35), (-1.35, 1.35), ticks={"x": [1], "y": [1]})
    flat.text(0.06, -1.16, "$x^2+y^2=1$", color=figkit.color_for("body"), fontsize=9,
              ha="left", va="center")
    flat.text(0.42, 0.42, "$D$", color=figkit.INK, fontsize=10, ha="center", va="center")

    # Right panel: the dome and the floor.
    radius = np.linspace(0.0, 1.0, 34)
    angle = np.linspace(0.0, 2.0 * np.pi, 96)
    radius_grid, angle_grid = np.meshgrid(radius, angle)
    figkit.surface(solid_axes, radius_grid * np.cos(angle_grid), radius_grid * np.sin(angle_grid),
                   1.0 - radius_grid**2, alpha=0.34, stride=4)
    figkit.surface(solid_axes, radius_grid * np.cos(angle_grid), radius_grid * np.sin(angle_grid),
                   np.zeros_like(radius_grid), alpha=0.28, stride=4)
    figkit.curve(solid_axes, (np.cos(angle), np.sin(angle), np.zeros_like(angle)))

    reach = 1.42
    solid_axes.set_xlim(-reach, reach)
    solid_axes.set_ylim(-reach, reach)
    solid_axes.set_zlim(-0.62, 1.42)
    figkit.view(solid_axes, 18, -64)
    figkit.axes_3d(solid_axes, reach,
                   offsets={"x": (13, -6), "y": (17, 8), "z": (2, 10)})
    figkit.note(solid_axes, (0.55, 0.62, 1.16), "$z=1-x^2-y^2$", color=figkit.SURFACE_EDGE,
                size=9, ha="left")
    figkit.note(solid_axes, (-0.80, -0.78, 0.0), "$z=0$", color=figkit.SURFACE_EDGE,
                size=9, ha="right")

    target = pathlib.Path(__file__).with_suffix(".png")
    figkit.flush_labels(solid_axes)
    figkit.save(figure, target)
    trim_margins(target)


if __name__ == "__main__":
    main()
