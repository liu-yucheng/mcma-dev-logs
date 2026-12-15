"""Draw the solid y^2 + z^2 <= 9, 0 <= x <= y/3 in the first octant."""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def main():
    """Render the xy-projection and the solid with its bounding surfaces."""
    plot_style.style()
    figure = plt.figure(figsize=(6.6, 3.3))

    # Left panel: the triangular projection onto the xy-plane.
    plane = tools.add_panel_2d(figure, [0.02, 0.10, 0.36, 0.80], (-0.35, 1.45), (-0.5, 3.5),
                               x_label="$x$", y_label="$y$",
                               ticks={"x": [(1, "1")], "y": [(3, "3")]})
    x_line = np.linspace(0.0, 1.0, 20)
    tools.fill_region(plane, x_line, 3 * x_line, np.full_like(x_line, 3.0))
    plane.plot([0.0, 1.0], [0.0, 3.0], color=tools.REGION_EDGE, linewidth=1.1, zorder=3)
    plane.plot([0.0, 0.0], [0.0, 3.0], color=plot_style.INK, linewidth=1.0, zorder=3)
    plane.plot([0.0, 1.0], [3.0, 3.0], color=plot_style.INK, linewidth=1.0, zorder=3)
    plane.annotate("$y=3x$", xy=(0.55, 1.9), xytext=(-4, 6), textcoords="offset points",
                   color=tools.REGION_EDGE, fontsize=9.5, ha="left")
    plane.text(0.08, 0.18, "$D$", fontsize=11, color=plot_style.INK)

    # Right panel: the solid.
    axes = figure.add_axes([0.40, 0.02, 0.60, 0.96], projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    axes.patch.set_alpha(0.0)

    theta = np.linspace(0.0, np.pi / 2, 80)
    x_step = np.linspace(0.0, 1.0, 24)
    theta_grid, x_grid = np.meshgrid(theta, x_step)
    y_grid = 3 * np.cos(theta_grid)
    z_grid = 3 * np.sin(theta_grid)
    x_scaled = x_grid * (y_grid / 3.0)
    tools.shaded_surface(axes, x_scaled, y_grid, z_grid, alpha=0.30, stride=4,
                         line_width=0.3)

    # Wall y = 3x.
    y_wall = np.linspace(0.0, 3.0, 70)
    z_wall = np.linspace(0.0, 3.0, 60)
    y_mesh, z_mesh = np.meshgrid(y_wall, z_wall)
    z_mesh = np.where(z_mesh <= np.sqrt(np.maximum(9.0 - y_mesh ** 2, 0.0)), z_mesh, np.nan)
    tools.shaded_surface(axes, y_mesh / 3.0, y_mesh, z_mesh, color=tools.SURFACE_ORANGE,
                         alpha=0.30, stride=4, wire="#a8641f", line_width=0.3)

    # Back wall x = 0 and floor z = 0.
    y_back = np.linspace(0.0, 3.0, 70)
    z_back = np.linspace(0.0, 3.0, 60)
    y_mesh, z_mesh = np.meshgrid(y_back, z_back)
    z_mesh = np.where(z_mesh <= np.sqrt(np.maximum(9.0 - y_mesh ** 2, 0.0)), z_mesh, np.nan)
    tools.shaded_surface(axes, np.zeros_like(y_mesh), y_mesh, z_mesh,
                         color=tools.SURFACE_TEAL, alpha=0.18, stride=5, wire="#2c6b66",
                         line_width=0.3)
    axes.plot_trisurf([0.0, 0.0, 1.0], [0.0, 3.0, 3.0], [0.0, 0.0, 0.0],
                      color="#b0a89a", alpha=0.30, linewidth=0.0, shade=False, zorder=1)

    curve = np.linspace(0.0, np.pi / 2, 150)
    tools.draw_curve(axes, np.array([np.cos(curve), 3 * np.cos(curve), 3 * np.sin(curve)]),
                     width=1.4)

    tools.set_limits(axes, np.array([0.0, 1.05]), np.array([0.0, 3.05]),
                     np.array([0.0, 3.05]), margin=0.04)
    axes.set_box_aspect((0.7, 1.0, 1.0))
    axes.view_init(elev=20, azim=-62)
    tools.draw_axes(axes, shrink=0.86, label_offset=0.10)

    axes.text2D(0.60, 0.97, "$y^{2}+z^{2}=9$", transform=axes.transAxes,
                color=plot_style.INK, fontsize=9.5, ha="left", va="top")
    axes.text2D(0.55, 0.72, "$y=3x$", transform=axes.transAxes,
                color="#a8641f", fontsize=9.5, ha="left", va="top")

    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
