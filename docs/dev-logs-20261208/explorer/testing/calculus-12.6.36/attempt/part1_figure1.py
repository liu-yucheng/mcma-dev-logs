"""Draw the hyperboloid of one sheet (x - 1)^2 + (z + 2)^2 - (y - 1)^2 = 2."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def main():
    """Render the one-sheet hyperboloid with its waist circle and centre."""
    plot_style.style()
    figure, axes = tools.make_3d((3.7, 3.2))

    centre = np.array([1.0, 1.0, -2.0])
    y = np.linspace(centre[1] - 2.4, centre[1] + 2.4, 40)
    angle = np.linspace(0.0, 2 * np.pi, 90)
    y_grid, angle_grid = np.meshgrid(y, angle)
    radius = np.sqrt(2.0 + (y_grid - centre[1]) ** 2)
    x_grid = centre[0] + radius * np.cos(angle_grid)
    z_grid = centre[2] + radius * np.sin(angle_grid)
    tools.shaded_surface(axes, x_grid, y_grid, z_grid, alpha=0.40, stride=4,
                         line_width=0.32)

    # Waist circle in the plane y = 1.
    waist = np.linspace(0.0, 2 * np.pi, 200)
    root = np.sqrt(2.0) + 0.02
    tools.draw_curve(axes, np.array([centre[0] + root * np.cos(waist),
                                     np.full_like(waist, centre[1]),
                                     centre[2] + root * np.sin(waist)]), width=1.5)
    axes.scatter([centre[0]], [centre[1]], [centre[2]], s=12, color=plot_style.INK,
                 depthshade=False, zorder=10)

    tools.set_limits(axes, np.array([-1.6, 3.6]), np.array([-1.6, 3.6]),
                     np.array([-4.6, 0.6]), margin=0.05)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=18, azim=-22)
    tools.draw_axes(axes, shrink=0.80, label_offset=0.10)

    axes.plot([centre[0], 2.45], [centre[1], 2.75], [centre[2], -0.55],
              color=plot_style.INK, linewidth=0.5, zorder=9)
    axes.text(2.5, 2.8, -0.5, "$(1,1,-2)$", color=plot_style.INK, fontsize=9.5,
              ha="left", va="bottom")
    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
