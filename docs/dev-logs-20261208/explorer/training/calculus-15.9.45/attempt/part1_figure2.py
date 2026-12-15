"""Redraw the bumpy sphere that illustrates the statement of exercise 15.9.45."""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()


def bumpy_surface(axes) -> None:
    """Draw rho = 1 + (1/5) sin(6 theta) sin(5 phi) with no frame."""
    theta = np.linspace(0.0, 2.0 * np.pi, 210)
    phi = np.linspace(0.0, np.pi, 130)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    rho = 1.0 + 0.2 * np.sin(6.0 * theta_grid) * np.sin(5.0 * phi_grid)
    figkit.surface(axes, rho * np.sin(phi_grid) * np.cos(theta_grid),
                   rho * np.sin(phi_grid) * np.sin(theta_grid), rho * np.cos(phi_grid),
                   alpha=0.82, stride=4, hues=figkit.HUE_RAMP)
    axes.set_xlim(-1.25, 1.25)
    axes.set_ylim(-1.25, 1.25)
    axes.set_zlim(-1.25, 1.25)
    figkit.view(axes, 18, -62)


def trim_white(path, pad=6):
    """Crop the surrounding white canvas so the solid fills its box."""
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
    """Render the statement illustration."""
    figure, axes = figkit.empty_3d((2.75, 2.7))
    axes.set_box_aspect((1, 1, 1))
    bumpy_surface(axes)
    output = pathlib.Path(__file__).with_name("part1_figure2.png")
    figkit.save(figure, output, require_projection=False)
    trim_white(output)


if __name__ == "__main__":
    main()
