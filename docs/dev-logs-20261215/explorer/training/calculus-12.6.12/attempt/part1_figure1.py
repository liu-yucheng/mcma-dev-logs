"""Draw a trace-based sketch of the elliptic cone 9x^2 - y^2 + z^2 = 0."""

import sys

sys.path.insert(0, "attempt")

import numpy as np

import plot_style as ps


def surface_grid(limit: float = 2.6, height_count: int = 61, angle_count: int = 61):
    """Return a pale wireframe grid for both nappes of the cone."""
    heights = np.linspace(-limit, limit, height_count)
    angles = np.linspace(0.0, 2.0 * np.pi, angle_count)
    height_grid, angle_grid = np.meshgrid(heights, angles, indexing="ij")
    radius = np.abs(height_grid)
    x_values = (radius / 3.0) * np.cos(angle_grid)
    y_values = height_grid
    z_values = radius * np.sin(angle_grid)
    return x_values, y_values, z_values


def main() -> None:
    """Build and save the single trace-based surface figure."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1), rect=(0.02, 0.02, 0.96, 0.96))
    x_values, y_values, z_values = surface_grid()
    ps.wireframe(ax, x_values, y_values, z_values, color=ps.WIRE_GRAY,
                 stride=2, linewidth=0.42)

    angles = np.linspace(0.0, 2.0 * np.pi, 721)
    ellipse_x = (2.0 / 3.0) * np.cos(angles)
    ellipse_y = np.full_like(angles, 2.0)
    ellipse_z = 2.0 * np.sin(angles)
    ps.curve(ax, ellipse_x, ellipse_y, ellipse_z, color=ps.TRACE_RED,
             linewidth=1.9, zorder=9)

    parameter = np.linspace(-2.35, 2.35, 601)
    ps.curve(ax, np.zeros_like(parameter), parameter, parameter,
             color=ps.TRACE_BLUE, linewidth=1.8, zorder=9)
    ps.curve(ax, np.zeros_like(parameter), parameter, -parameter,
             color=ps.TRACE_BLUE, linewidth=1.8, zorder=9)

    parameter = np.linspace(-0.78, 0.78, 601)
    ps.curve(ax, parameter, 3.0 * parameter, np.zeros_like(parameter),
             color=ps.TRACE_TEAL, linewidth=1.8, zorder=9)
    ps.curve(ax, parameter, -3.0 * parameter, np.zeros_like(parameter),
             color=ps.TRACE_TEAL, linewidth=1.8, zorder=9)

    ps.fit_3d(ax, [(x_values, y_values, z_values)], margin=0.12)
    ax.view_init(elev=24, azim=34)
    ps.axes_3d(ax, labelpad=11, zorder=12)
    ps.point(ax, 0.0, 0.0, 0.0, text="$O$", dx=-9, dy=-9, size=4.0)
    ps.save(fig, "attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
