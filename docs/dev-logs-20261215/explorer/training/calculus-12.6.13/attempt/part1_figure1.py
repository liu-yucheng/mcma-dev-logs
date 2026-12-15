"""Draw the trace-based sketch of the surface x^2 = y^2 + 4 z^2.

The figure uses one 3D panel. A pale wireframe shows the double cone. Three
highlighted traces, one from each coordinate direction, show its geometry:
the blue ellipse x = 1.5, the teal hyperbola y = 2, and the red hyperbola z = 1.
"""

from __future__ import annotations

import base64
import sys
from pathlib import Path

import numpy as np

ATTEMPT_DIRECTORY = Path(__file__).resolve().parent
sys.path.insert(0, str(ATTEMPT_DIRECTORY))

import plot_style as ps  # noqa: E402


def write_base64_text(image_path: Path, text_path: Path) -> None:
    """Write the Base64 encoding of an image to a text file."""
    encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
    text_path.write_text(encoded + "\n", encoding="ascii", newline="\n")


def assert_on_surface(x_values: np.ndarray, y_values: np.ndarray,
                      z_values: np.ndarray, label: str) -> None:
    """Check that every point of a highlighted trace satisfies the equation."""
    residual = x_values**2 - y_values**2 - 4.0 * z_values**2
    worst_error = float(np.max(np.abs(residual)))
    print(f"Trace {label}: largest residual = {worst_error:.3e}")
    if worst_error > 1e-10:
        raise AssertionError(f"Trace {label} is not on the surface.")


def main() -> None:
    """Build, save, and inspect the trace-based cone figure."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))

    # Two-nappe wireframe: x = s, y = s cos(theta), z = (s/2) sin(theta).
    scale_values = np.linspace(-3.5, 3.5, 61)
    angle_values = np.linspace(0.0, 2.0 * np.pi, 73)
    scale_grid, angle_grid = np.meshgrid(scale_values, angle_values, indexing="ij")
    x_wire = scale_grid
    y_wire = scale_grid * np.cos(angle_grid)
    z_wire = 0.5 * scale_grid * np.sin(angle_grid)
    ps.wireframe(ax, x_wire, y_wire, z_wire, stride=2)

    # One trace from the family x = constant: the ellipse x = 3/2.
    ellipse_angle = np.linspace(0.0, 2.0 * np.pi, 361)
    x_ellipse = np.full_like(ellipse_angle, 1.5)
    y_ellipse = 1.5 * np.cos(ellipse_angle)
    z_ellipse = 0.75 * np.sin(ellipse_angle)
    assert_on_surface(x_ellipse, y_ellipse, z_ellipse, "x = 3/2")
    ps.curve(ax, x_ellipse, y_ellipse, z_ellipse,
             color=ps.TRACE_BLUE, linewidth=1.9, zorder=10)

    # One trace from the family y = constant: the hyperbola y = 2.
    y_hyperbola_parameter = np.linspace(-1.35, 1.35, 241)
    for sign in (-1.0, 1.0):
        x_hyperbola = sign * 2.0 * np.sqrt(1.0 + y_hyperbola_parameter**2)
        y_hyperbola = np.full_like(y_hyperbola_parameter, 2.0)
        z_hyperbola = y_hyperbola_parameter
        assert_on_surface(x_hyperbola, y_hyperbola, z_hyperbola, f"y = 2, sign {sign:+.0f}")
        ps.curve(ax, x_hyperbola, y_hyperbola, z_hyperbola,
                 color=ps.TRACE_TEAL, linewidth=1.9, zorder=10)

    # One trace from the family z = constant: the hyperbola z = 1.
    z_hyperbola_parameter = np.linspace(-2.3, 2.3, 241)
    for sign in (-1.0, 1.0):
        x_hyperbola = sign * np.sqrt(4.0 + z_hyperbola_parameter**2)
        y_hyperbola = z_hyperbola_parameter
        z_hyperbola = np.full_like(z_hyperbola_parameter, 1.0)
        assert_on_surface(x_hyperbola, y_hyperbola, z_hyperbola, f"z = 1, sign {sign:+.0f}")
        ps.curve(ax, x_hyperbola, y_hyperbola, z_hyperbola,
                 color=ps.TRACE_RED, linewidth=1.9, zorder=10)

    # Equal box aspect and isotropic limits keep the elliptical sections true.
    ps.fit_3d(
        ax,
        [
            (x_wire, y_wire, z_wire),
            (x_ellipse, y_ellipse, z_ellipse),
        ],
        margin=0.10,
        zoom=1.30,
    )
    ax.view_init(elev=26, azim=54)
    ps.axes_3d(ax)

    image_path = ATTEMPT_DIRECTORY / "part1_figure1.png"
    base64_path = ATTEMPT_DIRECTORY / "part1_figure1.b64.txt"
    ps.save(fig, str(image_path), pad=12)
    write_base64_text(image_path, base64_path)
    print("Saved", image_path)
    print("Saved", base64_path)


if __name__ == "__main__":
    main()
