"""Draw the tetrahedron x <= 2, y <= 2, z >= 0, x + y - 2z >= 2 and its three projections."""

import sys
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

sys.path.insert(0, str(Path(__file__).resolve().parent))

from mpl_toolkits.mplot3d.art3d import Poly3DCollection

import figure_tools as tools
import plot_style


def face(axes, corners, color, alpha):
    """Draw one flat triangular face of the tetrahedron."""
    polygon = Poly3DCollection([np.asarray(corners, dtype=float)], facecolor=color,
                               edgecolor="#5b5852", linewidth=0.6, alpha=alpha, zorder=2)
    axes.add_collection3d(polygon)


def main():
    """Render the tetrahedron above and the three projections below."""
    plot_style.style()
    figure = plt.figure(figsize=(7.0, 5.0))

    axes = figure.add_axes([0.33, 0.44, 0.34, 0.54], projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    axes.patch.set_alpha(0.0)

    a, b, c, d = (2, 0, 0), (2, 2, 0), (0, 2, 0), (2, 2, 1)
    face(axes, [a, b, c], tools.SURFACE_TEAL, 0.35)          # z = 0
    face(axes, [a, b, d], tools.SURFACE_BLUE, 0.30)          # x = 2
    face(axes, [b, c, d], tools.SURFACE_ORANGE, 0.30)        # y = 2
    face(axes, [a, c, d], "#9c4a5e", 0.28)                   # x + y - 2z = 2

    tools.set_limits(axes, np.array([0.0, 2.05]), np.array([0.0, 2.05]),
                     np.array([0.0, 1.05]), margin=0.05)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=24, azim=-58)
    tools.draw_axes(axes, shrink=0.80, label_offset=0.10)

    # Projection D1 onto the xy-plane: 0 <= x <= 2, 2 - x <= y <= 2.
    d1 = tools.add_panel_2d(figure, [0.03, 0.04, 0.29, 0.34], (-0.3, 2.4), (-0.3, 2.4),
                            x_label="$x$", y_label="$y$",
                            ticks={"x": [(2, "2")], "y": [(2, "2")]})
    x_line = np.linspace(0.0, 2.0, 30)
    tools.fill_region(d1, x_line, 2 - x_line, np.full_like(x_line, 2.0))
    d1.plot([0.0, 2.0], [2.0, 0.0], color=tools.REGION_EDGE, linewidth=1.0, zorder=3)
    d1.text(1.35, 1.55, "$D_{1}$", fontsize=10, color=plot_style.INK, ha="center")

    # Projection D2 onto the yz-plane: 0 <= y <= 2, 0 <= z <= y/2.
    d2 = tools.add_panel_2d(figure, [0.36, 0.04, 0.29, 0.34], (-0.3, 2.4), (-0.25, 1.25),
                            x_label="$y$", y_label="$z$",
                            ticks={"x": [(2, "2")], "y": [(1, "1")]})
    y_line = np.linspace(0.0, 2.0, 30)
    tools.fill_region(d2, y_line, np.zeros_like(y_line), y_line / 2.0)
    d2.plot([0.0, 2.0], [0.0, 1.0], color=tools.REGION_EDGE, linewidth=1.0, zorder=3)
    d2.text(1.30, 0.32, "$D_{2}$", fontsize=10, color=plot_style.INK, ha="center")

    # Projection D3 onto the xz-plane: 0 <= x <= 2, 0 <= z <= x/2.
    d3 = tools.add_panel_2d(figure, [0.69, 0.04, 0.29, 0.34], (-0.3, 2.4), (-0.25, 1.25),
                            x_label="$x$", y_label="$z$",
                            ticks={"x": [(2, "2")], "y": [(1, "1")]})
    tools.fill_region(d3, y_line, np.zeros_like(y_line), y_line / 2.0)
    d3.plot([0.0, 2.0], [0.0, 1.0], color=tools.REGION_EDGE, linewidth=1.0, zorder=3)
    d3.text(1.30, 0.32, "$D_{3}$", fontsize=10, color=plot_style.INK, ha="center")

    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
