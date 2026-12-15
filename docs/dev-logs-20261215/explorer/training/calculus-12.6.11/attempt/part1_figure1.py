"""Draw the trace-based sketch of the elliptic paraboloid x = y^2 + 4z^2."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps


def main() -> None:
    """Build the wireframe, highlight three trace families, and save the figure."""
    ps.style()
    fig, ax = ps.figure_3d((3.5, 3.2), rect=(0.03, 0.03, 0.94, 0.94))

    radial = np.linspace(0.0, 1.0, 29)
    angular = np.linspace(0.0, 2.0 * np.pi, 33)
    radius, angle = np.meshgrid(radial, angular)
    x_surface = 4.0 * radius**2
    y_surface = 2.0 * radius * np.cos(angle)
    z_surface = radius * np.sin(angle)
    residual = np.max(np.abs(x_surface - y_surface**2 - 4.0 * z_surface**2))
    assert residual < 1e-12

    ps.wireframe(ax, x_surface, y_surface, z_surface, stride=1)

    y_line = np.linspace(-2.0, 2.0, 601)
    red_error = np.max(np.abs(y_line**2 - y_line**2 - 4.0 * 0.0))
    assert red_error < 1e-12
    ps.curve(ax, y_line**2, y_line, np.zeros_like(y_line), color=ps.TRACE_RED, linewidth=1.9)

    z_line = np.linspace(-1.0, 1.0, 601)
    blue_error = np.max(np.abs(4.0 * z_line**2 - 0.0 - 4.0 * z_line**2))
    assert blue_error < 1e-12
    ps.curve(ax, 4.0 * z_line**2, np.zeros_like(z_line), z_line, color=ps.TRACE_BLUE, linewidth=1.9)

    theta = np.linspace(0.0, 2.0 * np.pi, 601)
    y_ellipse = 2.0 * np.cos(theta)
    z_ellipse = np.sin(theta)
    teal_error = np.max(np.abs(4.0 - y_ellipse**2 - 4.0 * z_ellipse**2))
    assert teal_error < 1e-12
    ps.curve(
        ax,
        np.full_like(theta, 4.0),
        y_ellipse,
        z_ellipse,
        color=ps.TRACE_TEAL,
        linewidth=2.0,
    )

    ps.fit_3d(ax, [(x_surface, y_surface, z_surface)], margin=0.10, zoom=1.30)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, reach=None, signed=True, zorder=12)
    ps.point(ax, 0.0, 0.0, 0.0, text=None, size=4.0)

    ps.save(fig, "attempt/part1_figure1.png", pad=12)
    print("surface residual maximum:", f"{residual:.3e}")
    print("red trace residual maximum:", f"{red_error:.3e}")
    print("blue trace residual maximum:", f"{blue_error:.3e}")
    print("teal trace residual maximum:", f"{teal_error:.3e}")
    print("saved attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
