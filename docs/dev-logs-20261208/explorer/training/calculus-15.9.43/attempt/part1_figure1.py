"""Draw the silo of exercise 15.9.43 in one computer algebra panel."""

import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

figkit.style()

BOX = ((-4.0, 4.0), (-4.0, 4.0), (-0.8, 14.4))
LIMITS = ((-5.0, 5.0), (-5.0, 5.0), (-1.9, 15.6))
TICKS = {"x": (-3.0, 3.0), "y": (-3.0, 3.0), "z": (0.0, 5.0, 10.0)}
BOX_COLOR = "#8a8a8a"
RADIUS = 3.0
HEIGHT = 10.0


def drawing_box(axes, limits, ticks) -> None:
    """Draw the twelve edges of a box frame with tick marks on the near edges."""
    (x_low, x_high), (y_low, y_high), (z_low, z_high) = limits
    for x_value in (x_low, x_high):
        for y_value in (y_low, y_high):
            axes.plot([x_value, x_value], [y_value, y_value], [z_low, z_high],
                      color=BOX_COLOR, lw=0.55, zorder=1)
    for z_value in (z_low, z_high):
        axes.plot([x_low, x_high], [y_low, y_low], [z_value, z_value], color=BOX_COLOR, lw=0.55, zorder=1)
        axes.plot([x_low, x_high], [y_high, y_high], [z_value, z_value], color=BOX_COLOR, lw=0.55, zorder=1)
        axes.plot([x_low, x_low], [y_low, y_high], [z_value, z_value], color=BOX_COLOR, lw=0.55, zorder=1)
        axes.plot([x_high, x_high], [y_low, y_high], [z_value, z_value], color=BOX_COLOR, lw=0.55, zorder=1)
    step_x = 0.035 * (x_high - x_low)
    step_y = 0.035 * (y_high - y_low)
    near_x = x_high if np.cos(np.deg2rad(axes.azim)) > 0 else x_low
    near_y = y_high if np.sin(np.deg2rad(axes.azim)) > 0 else y_low
    sign_x = 1.0 if near_x == x_high else -1.0
    sign_y = 1.0 if near_y == y_high else -1.0
    for value in ticks["x"]:
        axes.plot([value, value], [near_y, near_y + 2.0 * step_y * sign_y], [z_low, z_low],
                  color=BOX_COLOR, lw=0.7, zorder=2)
        axes.text(value, near_y + 2.6 * step_y * sign_y, z_low, "%g" % value,
                  fontsize=8.5, ha="center", va="top", zorder=12)
    for value in ticks["y"]:
        axes.plot([near_x, near_x + 2.0 * step_x * sign_x], [value, value], [z_low, z_low],
                  color=BOX_COLOR, lw=0.7, zorder=2)
        axes.text(near_x + 3.0 * step_x * sign_x, value, z_low, "%g" % value,
                  fontsize=8.5, ha="left" if sign_x > 0 else "right", va="center", zorder=12)
    far_x = x_low if near_x == x_high else x_high
    for value in ticks["z"]:
        axes.plot([far_x, far_x - 2.0 * step_x * sign_x], [near_y, near_y], [value, value],
                  color=BOX_COLOR, lw=0.7, zorder=2)
        axes.text(far_x - 2.6 * step_x * sign_x, near_y, value, "%g" % value,
                  fontsize=8.5, ha="right" if sign_x > 0 else "left", va="center", zorder=12)


def silo_panel(axes) -> None:
    """Draw the cylinder and the hemisphere that sits on top of it."""
    angle = np.linspace(0.0, 2.0 * np.pi, 90)
    level = np.linspace(0.0, HEIGHT, 55)
    angle_grid, level_grid = np.meshgrid(angle, level)
    figkit.surface(axes, RADIUS * np.cos(angle_grid), RADIUS * np.sin(angle_grid), level_grid,
                   alpha=0.85, stride=4, hues=figkit.HUE_RAMP)
    polar = np.linspace(0.0, np.pi / 2.0, 34)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 90)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    figkit.surface(axes,
                   RADIUS * np.sin(polar_grid) * np.cos(azimuth_grid),
                   RADIUS * np.sin(polar_grid) * np.sin(azimuth_grid),
                   HEIGHT + RADIUS * np.cos(polar_grid),
                   alpha=0.85, stride=4, hues=figkit.HUE_RAMP)
    ring = [(RADIUS * np.cos(value), RADIUS * np.sin(value), 0.0)
            for value in np.linspace(-np.pi, np.pi, 120)]
    figkit.plane(axes, ring, alpha=0.42, color=figkit.SURFACE_FACE, edge=figkit.SURFACE_WIRE)
    rim = np.linspace(-np.pi, np.pi, 240)
    figkit.curve(axes, (RADIUS * np.cos(rim), RADIUS * np.sin(rim), np.full_like(rim, HEIGHT)),
                 figkit.SURFACE_WIRE, width=0.9)
    axes.set_xlim(*LIMITS[0])
    axes.set_ylim(*LIMITS[1])
    axes.set_zlim(*LIMITS[2])
    figkit.view(axes, 14, -58)
    drawing_box(axes, BOX, TICKS)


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
    """Render the panel."""
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    axes.set_box_aspect((1, 1, 1.55))
    silo_panel(axes)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xz")
    figkit.save(figure, output)
    trim_white(output)


if __name__ == "__main__":
    main()
