"""Draw the solid E and its three coordinate-plane projections.

The top panel shows E bounded by the parabolic cylinder y = x^2,
the plane z = 0, and the plane y + 2z = 4.  The three lower panels show
the projections D1 on the xy-plane, D2 on the xz-plane, and D3 on the yz-plane.
"""

import sys

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps

EDGE_BLUE = "#2f3ac0"


def draw_axes(ax, signed=(True, False, False), labelpad=12, zorder=12):
    """Draw axes through the origin with a signed or positive-only tail."""
    limits = [ax.get_xlim(), ax.get_ylim(), ax.get_zlim()]
    reaches = [0.92 * max(abs(value) for value in pair) for pair in limits]
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    names = ("x", "y", "z")
    for index in range(3):
        tip = np.zeros(3)
        tip[index] = reaches[index]
        tail = np.zeros(3)
        tail[index] = -reaches[index] if signed[index] else 0.0
        tip2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=ps.INK, lw=0.9, zorder=zorder)
        vx, vy = tip2[0] - origin2[0], tip2[1] - origin2[1]
        norm = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=tip2, xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=zorder + 1)
        ax.annotate("$%s$" % names[index], xy=tip2,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=zorder + 1)


def surface_data():
    """Return the curved wall and the two planar faces of E."""
    u = np.linspace(-2.0, 2.0, 41)
    t = np.linspace(0.0, 1.0, 33)
    U, T = np.meshgrid(u, t, indexing="ij")
    X = U
    Y = U**2
    Z = T * (4.0 - U**2) / 2.0

    xs = np.linspace(-2.0, 2.0, 61)
    top = np.column_stack([xs, xs**2, (4.0 - xs**2) / 2.0])
    bottom = np.column_stack([xs, xs**2, np.zeros_like(xs)])
    return (X, Y, Z), top, bottom


def check_geometry(wall, top, bottom):
    """Check that every drawn boundary point satisfies its surface equation."""
    X, Y, Z = wall
    assert np.max(np.abs(Y - X**2)) < 1e-14
    assert np.min(Z) >= -1e-14
    assert np.max(Z - (4.0 - X**2) / 2.0) < 1e-12

    on_cylinder_top = np.abs(top[:, 1] - top[:, 0] ** 2)
    on_plane_top = np.abs(top[:, 1] + 2.0 * top[:, 2] - 4.0)
    assert np.max(on_cylinder_top) < 1e-12
    assert np.max(on_plane_top) < 1e-12

    on_cylinder_bottom = np.abs(bottom[:, 1] - bottom[:, 0] ** 2)
    assert np.max(on_cylinder_bottom) < 1e-12
    assert np.max(np.abs(bottom[:, 2])) < 1e-14

    # The upper and lower faces share the same xy-projection D1.
    assert np.max(np.abs(top[:, 0] - bottom[:, 0])) < 1e-14
    assert np.max(np.abs(top[:, 1] - bottom[:, 1])) < 1e-14
    print("Geometry residuals are zero on the wall, the top face, and the bottom face.")


def main():
    """Build the four-panel figure."""
    ps.style()
    wall, top, bottom = surface_data()
    check_geometry(wall, top, bottom)
    X, Y, Z = wall
    xs = np.linspace(-2.0, 2.0, 401)

    fig = plt.figure(figsize=(6.3, 5.3))

    # Top panel: the solid E.
    ax3 = fig.add_axes([0.10, 0.43, 0.80, 0.55], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False

    ps.plane(ax3, bottom, alpha=0.46, zorder=2)
    ps.surface(ax3, X, Y, Z, alpha=0.52, stride=2, zorder=3)
    ps.plane(ax3, top, alpha=0.46, zorder=4)

    ps.curve(ax3, xs, xs**2, np.zeros_like(xs), color=EDGE_BLUE, linewidth=1.7, zorder=8)
    ps.curve(ax3, xs, xs**2, (4.0 - xs**2) / 2.0, color=EDGE_BLUE, linewidth=1.7, zorder=8)
    ps.curve(ax3, np.array([-2.0, 2.0]), np.array([4.0, 4.0]), np.array([0.0, 0.0]),
             color=EDGE_BLUE, linewidth=1.7, zorder=8)

    ps.fit_3d(ax3, [(X, Y, Z), (top[:, 0], top[:, 1], top[:, 2]),
                    (bottom[:, 0], bottom[:, 1], bottom[:, 2])], margin=0.10)
    ax3.view_init(elev=22, azim=30)
    draw_axes(ax3, signed=(True, False, False), labelpad=12, zorder=1)
    ps.point(ax3, 0.0, 0.0, 2.0, text="$(0,0,2)$", dx=9, dy=9)
    ps.point(ax3, 2.0, 4.0, 0.0, text="$(2,4,0)$", dx=6, dy=-9)

    # Lower left panel: D1 on the xy-plane.
    ax1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
    ps.region_2d(ax1, xs, xs**2, np.full_like(xs, 4.0))
    ps.axes_2d(ax1, (-2.6, 2.6), (-0.9, 4.9), xlabel="x", ylabel="y",
               xticks=(-2, 2), yticks=())
    dx1, dy1 = 0.045 * 5.2, 0.045 * 5.8
    ax1.plot([-dx1 * 0.55, dx1 * 0.55], [4.0, 4.0], color=ps.INK, lw=0.8, zorder=7)
    ax1.text(-dx1, 4.0 + 0.9 * dy1, "4", ha="right", va="center", fontsize=9)
    ps.region_label(ax1, 0.95, 0.42, "$y=x^2$")
    ps.region_label(ax1, 0.75, 4.28, "$y=4$")
    ax1.text(-2.40, 4.62, "$D_1$", fontsize=10, ha="left", va="center", color=ps.INK)

    # Lower middle panel: D2 on the xz-plane.
    ax2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
    ps.region_2d(ax2, xs, np.zeros_like(xs), 2.0 - xs**2 / 2.0)
    ps.axes_2d(ax2, (-2.6, 2.6), (-0.6, 2.8), xlabel="x", ylabel="z",
               xticks=(-2, 2), yticks=())
    dx2, dy2 = 0.045 * 5.2, 0.045 * 3.4
    ax2.plot([-dx2 * 0.55, dx2 * 0.55], [2.0, 2.0], color=ps.INK, lw=0.8, zorder=7)
    ax2.text(-dx2, 2.0 + 0.9 * dy2, "2", ha="right", va="center", fontsize=9)
    ps.region_label(ax2, -2.42, 2.52, "$z=2-\\frac{x^2}{2}$")
    ax2.text(1.72, 2.38, "$D_2$", fontsize=10, ha="left", va="center", color=ps.INK)

    # Lower right panel: D3 on the yz-plane.
    ax4 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
    ps.region_2d(ax4, xs + 2.0, np.zeros_like(xs), (4.0 - (xs + 2.0)) / 2.0)
    ps.axes_2d(ax4, (-0.7, 4.7), (-0.7, 2.7), xlabel="y", ylabel="z",
               xticks=(4,), yticks=(2,))
    ps.region_label(ax4, 0.55, 2.02, "$y+2z=4$")
    ax4.text(3.52, 2.36, "$D_3$", fontsize=10, ha="left", va="center", color=ps.INK)

    ps.save(fig, "attempt/part1_figure1.png")
    print("Saved attempt/part1_figure1.png")


if __name__ == "__main__":
    main()
