"""Draw the circular cone (x - 2)^2 + (z - 1)^2 = (y + 1)^2 and its two nappes."""

import sys
from pathlib import Path

import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))

import figure_tools as tools
import plot_style


def nappe(vertex, height, angle_steps=90):
    """Return the mesh of one nappe with the vertex at the given point."""
    radius = np.linspace(0.0, height, 40)
    angle = np.linspace(0.0, 2 * np.pi, angle_steps)
    radius_grid, angle_grid = np.meshgrid(radius, angle)
    u = radius_grid * np.cos(angle_grid)
    w = radius_grid * np.sin(angle_grid)
    v = radius_grid
    return vertex[0] + u, vertex[1] + v, vertex[2] + w


def main():
    """Render both nappes around the vertex (2, -1, 1)."""
    plot_style.style()
    figure, axes = tools.make_3d((3.8, 3.3))

    vertex = (2.0, -1.0, 1.0)
    for sign, color in ((1.0, plot_style.SCENE_CYCLE[0]), (-1.0, plot_style.SCENE_CYCLE[1])):
        x_grid, y_grid, z_grid = nappe(vertex, 2.6)
        y_grid = vertex[1] + sign * (y_grid - vertex[1])
        tools.shaded_surface(axes, x_grid, y_grid, z_grid, color=color, alpha=0.30,
                             stride=4, line_width=0.3)

    # The two lines of the trace x = 2 through the vertex.
    t = np.linspace(-2.55, 2.55, 200)
    axes.plot(np.full_like(t, 2.0), -1.0 + t, 1.0 + t, color=plot_style.TRACE_RED,
              linewidth=1.3, zorder=9)
    axes.plot(np.full_like(t, 2.0), -1.0 + t, 1.0 - t, color=plot_style.TRACE_BLUE,
              linewidth=1.3, zorder=9)

    axes.scatter([vertex[0]], [vertex[1]], [vertex[2]], s=14, color=plot_style.INK,
                 depthshade=False, zorder=10)

    tools.set_limits(axes, np.array([-1.3, 5.3]), np.array([-4.0, 2.0]),
                     np.array([-2.0, 4.0]), margin=0.04)
    axes.set_box_aspect((1.0, 1.0, 1.0))
    axes.view_init(elev=20, azim=-24)
    tools.draw_axes(axes, shrink=0.80, label_offset=0.10)

    axes.text(0.75, -2.35, 2.75, "$(2,-1,1)$", color=plot_style.INK, fontsize=9.5,
              ha="left", va="bottom",
              bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
    tools.save_figure(figure, "part1_figure1.png")
    print("saved part1_figure1.png")


if __name__ == "__main__":
    main()
