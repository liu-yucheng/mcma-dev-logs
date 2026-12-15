"""Draw the wedge y^2 + z^2 <= 1, 0 <= y <= x <= 1."""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def main():
    """Render the projection triangle and the quarter-cylinder wedge."""
    plot_style.style()
    figure = plt.figure(figsize=(6.6, 3.3))

    plane = tools.add_panel_2d(figure, [0.02, 0.10, 0.36, 0.80], (-0.35, 1.45), (-0.45, 1.35),
                               x_label="$x$", y_label="$y$",
                               ticks={"x": [(1, "1")], "y": [(1, "1")]})
    x_line = np.linspace(0.0, 1.0, 20)
    tools.fill_region(plane, x_line, np.zeros_like(x_line), x_line)
    plane.plot([0.0, 1.0], [0.0, 1.0], color=tools.REGION_EDGE, linewidth=1.1, zorder=3)
    plane.plot([1.0, 1.0], [0.0, 1.0], color=plot_style.INK, linewidth=1.0, zorder=3)
    plane.annotate("$y=x$", xy=(0.62, 0.62), xytext=(-2, 7), textcoords="offset points",
                   color=tools.REGION_EDGE, fontsize=9.5, ha="left")
    plane.text(0.55, 0.16, "$D$", fontsize=11, color=plot_style.INK)

    axes = figure.add_axes([0.40, 0.02, 0.60, 0.96], projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    axes.patch.set_alpha(0.0)

    # Cylindrical face.
    theta = np.linspace(0.0, np.pi / 2, 80)
    s = np.linspace(0.0, 1.0, 30)
    theta_grid, s_grid = np.meshgrid(theta, s)
    y_grid = np.cos(theta_grid)
    z_grid = np.sin(theta_grid)
    x_grid = y_grid + s_grid * (1.0 - y_grid)
    tools.shaded_surface(axes, x_grid, y_grid, z_grid, alpha=0.30, stride=5,
                         line_width=0.3)

    # Wall y = x and cap x = 1.
    y_wall = np.linspace(0.0, 1.0, 70)
    z_wall = np.linspace(0.0, 1.0, 60)
    y_mesh, z_mesh = np.meshgrid(y_wall, z_wall)
    z_mesh = np.where(z_mesh <= np.sqrt(np.maximum(1.0 - y_mesh ** 2, 0.0)), z_mesh, np.nan)
    tools.shaded_surface(axes, y_mesh, y_mesh, z_mesh, color=tools.SURFACE_ORANGE,
                         alpha=0.22, stride=5, wire="#a8641f", line_width=0.3)

    theta_cap = np.linspace(0.0, np.pi / 2, 60)
    radius = np.linspace(0.0, 1.0, 30)
    theta_mesh, radius_mesh = np.meshgrid(theta_cap, radius)
    tools.shaded_surface(axes, np.ones_like(theta_mesh),
                         radius_mesh * np.cos(theta_mesh), radius_mesh * np.sin(theta_mesh),
                         color=tools.SURFACE_TEAL, alpha=0.22, stride=5, wire="#2c6b66",
                         line_width=0.3)
    axes.plot_trisurf([0.0, 1.0, 1.0], [0.0, 0.0, 1.0], [0.0, 0.0, 0.0],
                      color="#b0a89a", alpha=0.30, linewidth=0.0, shade=False, zorder=1)

    circle = np.linspace(0.0, np.pi / 2, 150)
    tools.draw_curve(axes, np.array([np.ones_like(circle), np.cos(circle), np.sin(circle)]),
                     width=1.4)

    tools.set_limits(axes, np.array([0.0, 1.05]), np.array([0.0, 1.05]),
                     np.array([0.0, 1.05]), margin=0.04)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=22, azim=-38)
    tools.draw_axes(axes, shrink=0.82, label_offset=0.11)

    axes.text2D(0.02, 0.96, "$y^{2}+z^{2}=1$", transform=axes.transAxes,
                color=plot_style.INK, fontsize=9.5, ha="left", va="top")
    axes.text2D(0.02, 0.86, "$x=1$", transform=axes.transAxes,
                color=plot_style.TRACE_RED, fontsize=9.5, ha="left", va="top")

    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
