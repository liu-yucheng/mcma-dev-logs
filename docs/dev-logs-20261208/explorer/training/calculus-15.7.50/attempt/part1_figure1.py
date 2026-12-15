"""Draw the two panels for the wedge inside the cylinder y^2 + z^2 = 9.

Left: the quarter disk in the yz-plane that the solid projects onto.  Right:
the solid itself, with the quarter cylinder wall, the face x = 0, the floor
z = 0, and the plane y = 3x that closes the wedge.
"""

import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

RADIUS = 3.0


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
    figure, solid_axes = figkit.empty_3d(figsize=(5.8, 2.42))
    solid_axes.set_position([0.34, -0.10, 0.66, 1.20])

    # Left panel: the quarter disk in the yz-plane.
    flat = figure.add_axes([0.02, 0.06, 0.30, 0.88])
    vertical = np.linspace(0.0, RADIUS, 300)
    figkit.region_2d(flat, vertical, np.zeros_like(vertical),
                     np.sqrt(np.maximum(RADIUS**2 - vertical**2, 0.0)))
    figkit.axes_2d(flat, (-0.7, 4.3), (-0.7, 4.3), x_label="y", y_label="z",
                   ticks={"x": [3], "y": [3]})
    flat.text(0.85, 3.05, "$y^2+z^2=9$", color=figkit.color_for("body"), fontsize=9,
              ha="left", va="center")

    # Right panel: the solid.
    angle = np.linspace(0.0, np.pi / 2, 60)
    across = np.linspace(0.0, 1.0, 14)
    wall_angle, wall_across = np.meshgrid(angle, across)
    figkit.surface(solid_axes, RADIUS * wall_across * np.cos(wall_angle),
                   RADIUS * np.cos(wall_angle), RADIUS * np.sin(wall_angle),
                   alpha=0.38, stride=4)

    radius = np.linspace(0.0, RADIUS, 16)
    cap_radius, cap_angle = np.meshgrid(radius, angle)
    figkit.surface(solid_axes, np.zeros_like(cap_radius),
                   cap_radius * np.cos(cap_angle), cap_radius * np.sin(cap_angle),
                   alpha=0.30, stride=3)

    figkit.surface(solid_axes, cap_radius * np.cos(cap_angle) / 3.0,
                   cap_radius * np.cos(cap_angle), cap_radius * np.sin(cap_angle),
                   alpha=0.40, stride=3, face=figkit.PLANE_FILL, wire="#6f6f6f")

    floor_across = np.linspace(0.0, 1.0, 12)
    depth = np.linspace(0.0, RADIUS, 14)
    floor_across, floor_depth = np.meshgrid(floor_across, depth)
    figkit.surface(solid_axes, floor_across * floor_depth / 3.0, floor_depth,
                   np.zeros_like(floor_depth), alpha=0.26, stride=3)

    figkit.curve(solid_axes, (np.cos(angle), RADIUS * np.cos(angle), RADIUS * np.sin(angle)))

    reach = 3.6
    solid_axes.set_xlim(-reach, reach)
    solid_axes.set_ylim(-reach, reach)
    solid_axes.set_zlim(-reach, reach)
    figkit.view(solid_axes, 19, -58)
    figkit.axes_3d(solid_axes, reach)
    figkit.note(solid_axes, (-2.9, 2.2, 0.9), "$y=3x$", color=figkit.SURFACE_EDGE,
                size=9, ha="right")

    target = pathlib.Path(__file__).with_suffix(".png")
    figkit.flush_labels(solid_axes)
    figkit.save(figure, target)
    trim_margins(target)


if __name__ == "__main__":
    main()
