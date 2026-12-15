"""Draw the surface z = sin y, a cylinder whose rulings are parallel to the x axis."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def main():
    """Render the surface with its sine generating curve."""
    plot_style.style()
    figure, axes = tools.make_3d((3.5, 3.2))

    y = np.linspace(-np.pi, np.pi, 240)
    x = np.linspace(-1.6, 1.6, 32)
    y_grid, x_grid = np.meshgrid(y, x)
    z_grid = np.sin(y_grid)
    tools.shaded_surface(axes, x_grid, y_grid, z_grid, alpha=0.46, stride=8,
                         line_width=0.35)

    tools.draw_curve(axes, np.array([np.full_like(y, 1.55), y, np.sin(y)]), width=1.5)
    tools.draw_curve(axes, np.array([np.full_like(y, -1.55), y, np.sin(y)]),
                     color=plot_style.TRACE_BLUE, width=0.9, zorder=7)
    for shift in (-np.pi, -np.pi / 2, 0.0, np.pi / 2, np.pi):
        axes.plot([-1.6, 1.6], [shift, shift], [np.sin(shift)] * 2,
                  color="#1e2a72", linewidth=0.45, zorder=4)

    tools.set_limits(axes, np.array([-1.6, 1.6]), np.array([-np.pi, np.pi]),
                     np.array([-1.0, 1.0]), margin=0.05)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=18, azim=-40)
    tools.draw_axes(axes, shrink=0.86)

    axes.text(1.62, 2.1, 1.05, "$z=\\sin y$", color=plot_style.INK, fontsize=10,
              ha="left", va="center",
              bbox=dict(facecolor="white", edgecolor="none", pad=1.2))

    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
