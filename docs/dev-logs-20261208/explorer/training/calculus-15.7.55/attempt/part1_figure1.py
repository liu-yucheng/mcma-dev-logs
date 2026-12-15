"""Draw the maximal region of the triple integral: ellipse panel and ellipsoid panel."""

import pathlib
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

SEMI_MINOR = 1.0 / np.sqrt(2.0)


def ellipse_panel(axes) -> None:
    """Fill the trace x^2 + 2 y^2 = 1 that the solid cuts in the plane z = 0."""
    x_values = np.linspace(-1.0, 1.0, 400)
    upper = np.sqrt(np.clip((1.0 - x_values ** 2) / 2.0, 0.0, None))
    figkit.region_2d(axes, x_values, -upper, upper)
    figkit.axes_2d(axes, (-1.38, 1.44), (-1.05, 1.05), ticks={"x": [-1.0, 1.0]})
    axes.plot([-0.04, 0.04], [SEMI_MINOR, SEMI_MINOR], color=figkit.INK, lw=0.9)
    axes.text(0.09, SEMI_MINOR + 0.02, r"$1/\sqrt{2}$", ha="left", va="bottom", fontsize=10)
    axes.text(-1.31, -0.94, r"$x^2+2y^2=1,\ z=0$", color=figkit.color_for("body"), fontsize=10,
              ha="left", va="center")


def ellipsoid_panel(axes) -> None:
    """Draw the solid ellipsoid x^2 + 2 y^2 + 3 z^2 = 1 with its equator."""
    polar = np.linspace(0.0, np.pi, 90)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 130)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_grid = np.sin(polar_grid) * np.cos(azimuth_grid)
    y_grid = np.sin(polar_grid) * np.sin(azimuth_grid) / np.sqrt(2.0)
    z_grid = np.cos(polar_grid) / np.sqrt(3.0)
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.5, stride=5)
    angle = np.linspace(0.0, 2.0 * np.pi, 260)
    equator = (np.cos(angle), np.sin(angle) / np.sqrt(2.0), np.zeros_like(angle))
    residual = equator[0] ** 2 + 2 * equator[1] ** 2 + 3 * equator[2] ** 2 - 1.0
    assert np.max(np.abs(residual)) < 1e-12, "the equator must lie on the ellipsoid"
    figkit.curve(axes, equator, figkit.TRACE_RED, width=1.2)
    figkit.axes_3d(axes, 1.10, offsets={"x": (13, -6), "y": (16, 2), "z": (4, 9)})
    axes.set_xlim(-1.18, 1.18)
    axes.set_ylim(-1.18, 1.18)
    axes.set_zlim(-1.18, 1.18)
    figkit.view(axes, 26, -52)


def trim_white(path, pad=6):
    """Crop the surrounding white canvas so the panel fills its box."""
    from PIL import Image, ImageChops
    image = Image.open(path).convert("RGB")
    background = Image.new("RGB", image.size, (255, 255, 255))
    box = ImageChops.difference(image, background).getbbox()
    left = max(box[0] - pad, 0)
    top = max(box[1] - pad, 0)
    right = min(box[2] + pad, image.width)
    bottom = min(box[3] + pad, image.height)
    image.crop((left, top, right, bottom)).save(path)


def main() -> None:
    """Assemble the two panel figure."""
    figure = plt.figure(figsize=(6.3, 2.30))
    ellipse_panel(figure.add_axes([0.02, 0.10, 0.34, 0.80]))
    right = figure.add_axes([0.40, 0.02, 0.48, 0.96], projection="3d")
    right.set_axis_off()
    right.set_box_aspect((1, 1, 1))
    ellipsoid_panel(right)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.save(figure, output)
    trim_white(output)


if __name__ == "__main__":
    main()
