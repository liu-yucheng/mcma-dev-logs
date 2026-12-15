"""Draw the two panels that the cone exercise needs.

The left panel is the projection of the solid onto the xy-plane, a disk of
radius h.  The right panel is the solid itself: the cone wall `z = r`, the
top cap `z = h`, and the circle where the two meet.
"""

import pathlib
import sys

import numpy as np
from PIL import Image, ImageChops

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

HEIGHT = 1.0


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
    figure, solid_axes = figkit.empty_3d(figsize=(5.7, 2.16))
    solid_axes.set_position([0.35, -0.13, 0.65, 1.24])

    # Left panel: the disk that the solid projects onto.
    flat = figure.add_axes([0.02, 0.05, 0.31, 0.90])
    horizontal = np.linspace(-HEIGHT, HEIGHT, 400)
    upper = np.sqrt(np.maximum(HEIGHT**2 - horizontal**2, 0.0))
    figkit.region_2d(flat, horizontal, -upper, upper)
    figkit.axes_2d(flat, (-1.40 * HEIGHT, 1.40 * HEIGHT), (-1.40 * HEIGHT, 1.40 * HEIGHT))
    flat.text(0.26 * HEIGHT, 0.66 * HEIGHT, "$x^2+y^2=h^2$", color=figkit.color_for("body"),
              fontsize=9, ha="left", va="center")
    flat.text(-1.22 * HEIGHT, -1.20 * HEIGHT, "$D$", color=figkit.INK, fontsize=10,
              ha="center", va="center")

    # Right panel: the cone wall, the cap, and the rim where they meet.
    radial = np.linspace(0.0, HEIGHT, 44)
    angle = np.linspace(0.0, 2.0 * np.pi, 96)
    radial_grid, angle_grid = np.meshgrid(radial, angle)
    figkit.surface(solid_axes, radial_grid * np.cos(angle_grid), radial_grid * np.sin(angle_grid),
                   radial_grid, alpha=0.40, stride=4)
    cap_radial = np.linspace(0.0, HEIGHT, 18)
    cap_grid, cap_angle = np.meshgrid(cap_radial, angle)
    figkit.surface(solid_axes, cap_grid * np.cos(cap_angle), cap_grid * np.sin(cap_angle),
                   np.full_like(cap_grid, HEIGHT), alpha=0.30, stride=6)
    rim = np.linspace(0.0, 2.0 * np.pi, 240)
    figkit.curve(solid_axes, (HEIGHT * np.cos(rim), HEIGHT * np.sin(rim),
                              np.full_like(rim, HEIGHT)))

    radius = 1.26 * HEIGHT
    solid_axes.set_xlim(-radius, radius)
    solid_axes.set_ylim(-radius, radius)
    solid_axes.set_zlim(-0.86 * HEIGHT, 1.44 * HEIGHT)
    figkit.view(solid_axes, 20, -66)
    figkit.axes_3d(solid_axes, radius)
    figkit.note(solid_axes, (-1.10 * HEIGHT, 0.10 * HEIGHT, 1.02 * HEIGHT), "$z=h$",
                color=figkit.SURFACE_EDGE, size=9, ha="right")

    target = pathlib.Path(__file__).with_suffix(".png")
    figkit.flush_labels(solid_axes)
    figkit.save(figure, target)
    trim_margins(target)


if __name__ == "__main__":
    main()
