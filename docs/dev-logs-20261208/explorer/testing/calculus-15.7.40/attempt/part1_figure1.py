"""Draw the projection and the solid of Exercise 15.7.40.

The left panel shows the projection of the solid onto the yz-plane.
The right panel shows the parabolic roof z = 1 - y^2, the plane x + z = 1, and the
solid that the two surfaces bound together with the planes x = 0 and z = 0.
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))

import matplotlib.pyplot as plt
import numpy as np

import figure_tools as tools
import plot_style


def roof_mesh():
    """Return the mesh of the roof z = 1 - y^2 over 0 <= x <= 1 - z, that is 0 <= x <= y^2."""
    y_values = np.linspace(-1.0, 1.0, 101)
    fraction = np.linspace(0.0, 1.0, 30)
    y_grid, fraction_grid = np.meshgrid(y_values, fraction)
    x_grid = fraction_grid * y_grid ** 2
    return x_grid, y_grid, 1.0 - y_grid ** 2


def wall_mesh():
    """Return the mesh of the wall x + z = 1 over the part that bounds the solid."""
    z_values = np.linspace(0.0, 1.0, 60)
    y_values = np.linspace(-1.0, 1.0, 101)
    z_grid, y_grid = np.meshgrid(z_values, y_values)
    y_grid = np.where(np.abs(y_grid) <= np.sqrt(1.0 - z_grid), y_grid, np.nan)
    return 1.0 - z_grid, y_grid, z_grid


def back_mesh():
    """Return the mesh of the wall x = 0 under the roof."""
    z_values = np.linspace(0.0, 1.0, 60)
    y_values = np.linspace(-1.0, 1.0, 101)
    z_grid, y_grid = np.meshgrid(z_values, y_values)
    z_grid = np.where(z_grid <= 1.0 - y_grid ** 2, z_grid, np.nan)
    return np.zeros_like(z_grid), y_grid, z_grid


def draw_solid():
    """Draw the three dimensional panel of the solution."""
    figure = plt.figure(figsize=(6.6, 3.2))
    axes = figure.add_axes([0.00, 0.00, 0.55, 1.00], projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    axes.patch.set_alpha(0.0)

    x_roof, y_roof, z_roof = roof_mesh()
    tools.shaded_surface(axes, x_roof, y_roof, z_roof, color=plot_style.SURFACE_FACE,
                         alpha=0.46, stride=4)
    x_wall, y_wall, z_wall = wall_mesh()
    tools.shaded_surface(axes, x_wall, y_wall, z_wall, color=plot_style.SURFACE_ORANGE,
                         alpha=0.36, stride=5, wire="#a8641f")
    x_back, y_back, z_back = back_mesh()
    tools.shaded_surface(axes, x_back, y_back, z_back, color=plot_style.SURFACE_TEAL,
                         alpha=0.22, stride=6, wire="#2c6b66")
    tools.flat_patch(axes, [(0.0, -1.0, 0.0), (1.0, -1.0, 0.0), (1.0, 1.0, 0.0),
                            (0.0, 1.0, 0.0)], alpha=0.18)

    y_curve = np.linspace(-1.0, 1.0, 240)
    tools.draw_curve(axes, np.array([y_curve ** 2, y_curve, 1.0 - y_curve ** 2]),
                     width=1.5)

    tools.set_limits(axes, np.array([0.0, 1.0]), np.array([-1.0, 1.0]),
                     np.array([0.0, 1.0]), margin=0.04)
    axes.set_box_aspect((1.0, 2.0, 1.05))
    axes.view_init(elev=20, azim=-58)
    tools.draw_axes(axes)

    axes.text(-0.02, -1.42, 0.62, "$z=1-y^2$", color=plot_style.INK, fontsize=10,
              bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    axes.text(0.92, 0.86, 0.20, "$x+z=1$", color="#a8641f", fontsize=10,
              bbox=dict(facecolor="white", edgecolor="none", pad=1.2))
    return figure


def draw_projection(figure):
    """Draw the yz-plane projection of the solid."""
    axes = tools.add_panel_2d(figure, [0.60, 0.10, 0.38, 0.84], (-1.45, 1.45),
                              (-0.16, 1.18), x_label="$y$", y_label="$z$",
                              ticks={"y": [(-1.0, "-1"), (1.0, "1")],
                                     "z": [(1.0, "1")]})
    y_values = np.linspace(-1.0, 1.0, 400)
    tools.fill_region(axes, y_values, np.zeros_like(y_values), 1.0 - y_values ** 2)
    axes.annotate("", xy=(0.0, 1.16), xytext=(0.0, 0.0),
                  arrowprops=dict(arrowstyle="-|>", color=tools.INK, linewidth=0.9,
                                  mutation_scale=9, shrinkA=0, shrinkB=0), zorder=12)
    axes.text(-0.86, 0.58, "$z=1-y^2$", color=tools.REGION_EDGE, fontsize=10,
              ha="left", va="center")
    axes.text(0.16, 0.28, "$D_{yz}$", color="#7a4a12", fontsize=11)
    return axes


def main():
    """Draw both panels and save one figure."""
    plot_style.style()
    figure = draw_solid()
    draw_projection(figure)
    output = Path(__file__).resolve().parent / "part1_figure1.png"
    tools.save_figure(figure, str(output))
    print("saved", output.name)


if __name__ == "__main__":
    main()
