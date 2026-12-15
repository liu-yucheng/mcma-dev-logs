"""Draw the ellipsoid x^2 + (y - 2)^2 / 4 + (z - 3)^2 = 1.

The three axis ranges are equal, so the picture keeps the true ratio of the semi-axes
1 : 2 : 1.  The centre of the ellipsoid is marked and labelled, because the whole point
of the reduction is that the centre is (0, 2, 3) and not the origin.
"""
import base64
import pathlib
import sys

import numpy as np

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[2] / "toolkit"))
import figkit

CENTRE = (0.0, 2.0, 3.0)
AXIS_RADIUS = 2.60
LOWER = -2.50
UPPER = 4.05


def main() -> None:
    """Render the displaced ellipsoid and write the PNG file with its base64 text."""
    figkit.style()
    polar = np.linspace(0.0, np.pi, 61)
    azimuth = np.linspace(0.0, 2.0 * np.pi, 121)
    polar_grid, azimuth_grid = np.meshgrid(polar, azimuth)
    x_grid = np.sin(polar_grid) * np.cos(azimuth_grid) + CENTRE[0]
    y_grid = 2.0 * np.sin(polar_grid) * np.sin(azimuth_grid) + CENTRE[1]
    z_grid = np.cos(polar_grid) + CENTRE[2]
    figure, axes = figkit.empty_3d((6.4, 3.2))
    axes.set_position([0.00, 0.05, 0.50, 0.90])
    figkit.surface(axes, x_grid, y_grid, z_grid, alpha=0.5, stride=4)
    axes.set_xlim(LOWER, UPPER)
    axes.set_ylim(LOWER, UPPER)
    axes.set_zlim(LOWER, UPPER)
    figkit.view(axes, 16, -58)
    figkit.axes_3d(axes, AXIS_RADIUS, offsets={"x": (12, -6), "y": (12, -4), "z": (-15, 3)})
    figkit.point(axes, CENTRE, label=None)
    figkit.note(axes, (-2.10, 0.20, 1.05), "$(0,2,3)$", size=9)
    output = pathlib.Path(__file__).with_name("part1_figure1.png")
    figkit.add_projection(figure, [0.60, 0.14, 0.38, 0.70], axes, plane="xy")
    figkit.save(figure, output)
    output.with_suffix(".b64.txt").write_text(
        base64.b64encode(output.read_bytes()).decode("ascii"), encoding="utf-8")
    print("wrote", output, output.stat().st_size, "bytes")


if __name__ == "__main__":
    main()
