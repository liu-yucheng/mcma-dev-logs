"""Draw the hyperbolic paraboloid x = y^2 - z^2 with three of its traces."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def main():
    """Render the saddle and the traces in the planes z = 0, y = 0, and x = 1."""
    plot_style.style()
    figure, axes = tools.make_3d((3.6, 3.2))

    y = np.linspace(-1.5, 1.5, 60)
    z = np.linspace(-1.5, 1.5, 60)
    z_grid, y_grid = np.meshgrid(z, y)
    x_grid = y_grid ** 2 - z_grid ** 2
    tools.shaded_surface(axes, x_grid, y_grid, z_grid, alpha=0.38, stride=4,
                         line_width=0.3)

    t = np.linspace(-1.5, 1.5, 200)
    # Trace in the plane z = 0: the parabola x = y^2.
    tools.draw_curve(axes, np.array([t ** 2, t, np.zeros_like(t)]), width=1.6)
    # Trace in the plane y = 0: the parabola x = -z^2.
    tools.draw_curve(axes, np.array([-(t ** 2), np.zeros_like(t), t]),
                     color=plot_style.TRACE_BLUE, width=1.3)
    # Trace in the plane x = 1: the hyperbola y^2 - z^2 = 1.
    limit = float(np.arccosh(1.5))
    hyperbola = np.linspace(-limit, limit, 160)
    for sign in (1.0, -1.0):
        y_branch = sign * np.cosh(hyperbola)
        axes.plot(np.ones_like(hyperbola), y_branch,
                  np.sinh(hyperbola), color=plot_style.TRACE_TEAL,
                  linewidth=1.1, zorder=9)
        axes.plot(np.ones_like(hyperbola), -y_branch,
                  np.sinh(hyperbola), color=plot_style.TRACE_TEAL,
                  linewidth=1.1, zorder=9)

    tools.set_limits(axes, np.array([-2.25, 2.25]), np.array([-1.5, 1.5]),
                     np.array([-1.5, 1.5]), margin=0.04)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=20, azim=-62)
    tools.draw_axes(axes, shrink=0.84, label_offset=0.10)

    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
