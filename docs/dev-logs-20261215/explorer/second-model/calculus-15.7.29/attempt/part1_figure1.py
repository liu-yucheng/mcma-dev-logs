"""Figure 1: the solid E and its three coordinate-plane projections.

The top panel shows the paraboloid solid E with the vertical projection rays
onto the xz-plane. The bottom row shows the projections D1 (xz-plane, ellipse),
D2 (xy-plane), and D3 (yz-plane) as orange plane regions. Every drawn curve is
checked against its defining equation before plotting.
"""

import sys

sys.dont_write_bytecode = True
sys.path.insert(0, "attempt")

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps


def build_geometry():
    """Build the parametric surface, rim, and ray points with residuals."""
    u = np.linspace(0.0, 1.0, 55)
    t = np.linspace(0.0, 2.0 * np.pi, 97)
    u_grid, t_grid = np.meshgrid(u, t)
    x_surface = 2.0 * u_grid * np.cos(t_grid)
    z_surface = u_grid * np.sin(t_grid)
    y_surface = 4.0 - 4.0 * u_grid ** 2
    residual_surface = np.max(np.abs(y_surface
                                     - (4.0 - x_surface ** 2
                                        - 4.0 * z_surface ** 2)))
    assert residual_surface < 1.0e-10, residual_surface
    theta = np.linspace(0.0, 2.0 * np.pi, 97)
    x_rim = 2.0 * np.cos(theta)
    z_rim = np.sin(theta)
    residual_rim = np.max(np.abs(x_rim ** 2 + 4.0 * z_rim ** 2 - 4.0))
    assert residual_rim < 1.0e-10, residual_rim
    # Ray source points on the paraboloid: (x, z) chosen, y from the equation.
    sources_2d = [(0.0, 0.0), (1.4, 0.0), (-1.4, 0.0), (0.0, 0.5), (0.0, -0.5)]
    rays = []
    for source_x, source_z in sources_2d:
        source_y = 4.0 - source_x ** 2 - 4.0 * source_z ** 2
        assert 0.0 <= source_y <= 4.0
        rays.append((source_x, source_z, source_y))
    print("geometry residuals: surface %.2e, rim %.2e, rays on surface"
          % (residual_surface, residual_rim))
    return x_surface, z_surface, y_surface, x_rim, z_rim, rays


def axes_signed(ax, specs, labelpad=11):
    """Draw signed axes with per-axis tip and tail points.

    ``specs`` lists (name, tip, tail) triples in plot coordinates. The arrow
    and label conventions copy plot_style.axes_3d, but the tail may be
    asymmetric, which the vertical axis of this floor-standing solid needs.
    """
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for name, tip, tail in specs:
        tip2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=ps.INK, lw=0.9, zorder=1)
        vx, vy = tip2[0] - origin2[0], tip2[1] - origin2[1]
        norm = max(np.hypot(vx, vy), 1.0e-9)
        ax.annotate("", xy=tip2,
                    xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=13)
        ax.annotate("$%s$" % name, xy=tip2,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=14)


def draw_solid(ax, x_surface, z_surface, y_surface, x_rim, z_rim, rays):
    """Draw the 3D solid with base disk, rim, rays, and marked points."""
    # Plot coordinates swap: matplotlib (X, Y, Z) holds (x, z, y), so the
    # paraboloid axis stands along the drawn vertical axis.
    ps.surface(ax, x_surface, z_surface, y_surface, alpha=0.56, stride=3)
    base = np.column_stack([x_rim, z_rim, np.zeros_like(x_rim)])
    ps.plane(ax, base, alpha=0.46)
    ps.curve(ax, base[:, 0], base[:, 1], base[:, 2], color=ps.REGION_EDGE,
             linewidth=1.5, zorder=6)
    ps.projection_rays(ax, np.asarray(rays, float), axis=2, plane_value=0.0)
    ps.point(ax, 0.0, 0.0, 4.0, "(0, 4, 0)", dx=8, dy=4)
    ps.point(ax, 2.0, 0.0, 0.0, "(2, 0, 0)", dx=8, dy=-13)
    # Isotropic limits from the data (largest span 4, margin 14 percent).
    ray_pts = np.asarray(rays, float)
    ps.fit_3d(ax, [(x_surface, z_surface, y_surface),
                   (base[:, 0], base[:, 1], base[:, 2]),
                   (ray_pts[:, 0], ray_pts[:, 1], ray_pts[:, 2])], margin=0.14)
    ax.view_init(elev=22, azim=30)
    reach_horizontal = 0.92 * 2.56
    specs = [
        ("x", (reach_horizontal, 0.0, 0.0), (-reach_horizontal, 0.0, 0.0)),
        ("z", (0.0, reach_horizontal, 0.0), (0.0, -reach_horizontal, 0.0)),
        ("y", (0.0, 0.0, 4.20), (0.0, 0.0, -0.50)),
    ]
    axes_signed(ax, specs)


def draw_projection(ax, xs, lower, upper, limits, ticks, labels, curve_text,
                    text_at):
    """Draw one orange projection region with its labeled boundary."""
    ps.region_2d(ax, xs, lower, upper)
    ps.axes_2d(ax, limits[0], limits[1], xlabel=labels[0], ylabel=labels[1],
               xticks=ticks[0], yticks=ticks[1])
    ps.region_label(ax, text_at[0], text_at[1], curve_text)


def main():
    """Build the four-panel figure and save it under attempt/."""
    ps.style()
    x_surface, z_surface, y_surface, x_rim, z_rim, rays = build_geometry()
    figure = plt.figure(figsize=(6.4, 5.3))

    ax_solid = figure.add_axes([0.10, 0.44, 0.80, 0.52], projection="3d")
    ax_solid.set_axis_off()
    ax_solid.computed_zorder = False
    draw_solid(ax_solid, x_surface, z_surface, y_surface, x_rim, z_rim, rays)

    xs = np.linspace(-2.0, 2.0, 400)
    ellipse = np.sqrt(np.clip(4.0 - xs ** 2, 0.0, None)) / 2.0
    ax_d1 = figure.add_axes([0.02, 0.04, 0.29, 0.34])
    draw_projection(ax_d1, xs, -ellipse, ellipse,
                    ((-2.5, 2.5), (-1.45, 1.45)), ((-2, 2), (-1, 1)),
                    ("x", "z"), "$x^2 + 4z^2 = 4$", (0.10, 1.18))

    ax_d2 = figure.add_axes([0.35, 0.04, 0.29, 0.34])
    draw_projection(ax_d2, xs, np.zeros_like(xs), 4.0 - xs ** 2,
                    ((-2.5, 2.5), (-0.7, 4.8)), ((-2, 2), (4,)),
                    ("x", "y"), "$y = 4 - x^2$", (1.50, 4.40))

    zs = np.linspace(-1.0, 1.0, 400)
    ax_d3 = figure.add_axes([0.68, 0.04, 0.29, 0.34])
    draw_projection(ax_d3, zs, np.zeros_like(zs), 4.0 - 4.0 * zs ** 2,
                    ((-1.4, 1.4), (-0.7, 4.8)), ((-1, 1), (4,)),
                    ("z", "y"), "$y = 4 - 4z^2$", (0.60, 4.40))

    figure.text(0.315, 0.885, "$E$", fontsize=11, color=ps.INK,
                ha="center", va="center")
    figure.text(0.80, 0.885, "project along $y$ onto the $xz$-plane",
                fontsize=8.5, color=ps.INK, ha="center", va="center")
    figure.text(0.165, 0.402, "$D_1$: $xz$-plane", fontsize=9, color=ps.INK,
                ha="center", va="center")
    figure.text(0.495, 0.402, "$D_2$: $xy$-plane", fontsize=9, color=ps.INK,
                ha="center", va="center")
    figure.text(0.825, 0.402, "$D_3$: $yz$-plane", fontsize=9, color=ps.INK,
                ha="center", va="center")

    ps.save(figure, "attempt/part1_figure1.png", pad=12)
    print("saved attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
