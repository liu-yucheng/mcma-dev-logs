"""Draw the xy-projection and the solid enclosed by the cylinder and planes."""

import sys
from pathlib import Path

sys.path.insert(0, "attempt")
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps

INK = ps.INK
CURVE_EDGE = "#2a36a8"


def axis_line(ax, tip, tail, name, labelpad=11, zorder=1):
    """Draw one axis segment with an arrowhead and an italic label."""
    origin = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    tip_2d = proj3d.proj_transform(*tip, ax.get_proj())[:2]
    direction = np.array([tip_2d[0] - origin[0], tip_2d[1] - origin[1]])
    length = max(float(np.hypot(*direction)), 1e-9)
    unit = direction / length
    ax.plot(
        [tail[0], tip[0]],
        [tail[1], tip[1]],
        [tail[2], tip[2]],
        color=INK,
        lw=0.9,
        zorder=zorder,
        solid_capstyle="round",
    )
    ax.annotate(
        "",
        xy=tip_2d,
        xytext=(-13.0 * unit[0], -13.0 * unit[1]),
        textcoords="offset points",
        arrowprops=dict(
            arrowstyle="-|>",
            color=INK,
            lw=0.95,
            mutation_scale=8,
            shrinkA=0,
            shrinkB=0,
        ),
        zorder=zorder + 1,
    )
    ax.annotate(
        "$%s$" % name,
        xy=tip_2d,
        xytext=(labelpad * unit[0], labelpad * unit[1]),
        textcoords="offset points",
        ha="center",
        va="center",
        fontsize=12,
        color=INK,
        zorder=30,
    )


def draw_axes(ax, x_reach=1.10, y_reach=1.32, z_reach=1.34):
    """Draw an x-axis through the origin and positive y- and z-axes."""
    axis_line(ax, (x_reach, 0.0, 0.0), (-x_reach, 0.0, 0.0), "x")
    axis_line(ax, (0.0, y_reach, 0.0), (0.0, 0.0, 0.0), "y")
    axis_line(ax, (0.0, 0.0, z_reach), (0.0, 0.0, 0.0), "z")


def main() -> None:
    """Build and save the two-panel solution figure."""
    ps.style()
    fig = plt.figure(figsize=(6.5, 3.3))
    ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False

    # Projection D in the xy-plane.
    xs = np.linspace(-1.0, 1.0, 401)
    ps.region_2d(ax2, xs, xs**2, np.ones_like(xs))
    ps.axes_2d(
        ax2,
        (-1.32, 1.32),
        (-0.24, 1.42),
        xticks=(-1, 1),
        yticks=(1,),
    )
    ax2.plot([-1.0, 1.0], [1.0, 1.0], color=ps.REGION_EDGE, lw=1.25, zorder=6)
    ax2.scatter([-1.0, 1.0], [1.0, 1.0], color=INK, s=10, zorder=7, clip_on=False)
    ax2.annotate("$(-1,1)$", xy=(-1.0, 1.0), xytext=(-2, -8), textcoords="offset points",
                 fontsize=8.5, ha="right", va="top", color=INK)
    ax2.annotate("$(1,1)$", xy=(1.0, 1.0), xytext=(5, 7), textcoords="offset points",
                 fontsize=8.5, ha="left", va="bottom", color=INK)
    ps.region_label(ax2, 0.46, 0.91, "$y=x^2$", fontsize=9.5, color=ps.CURVE_ORANGE)
    ps.region_label(ax2, -0.62, 1.14, "$y=1$", fontsize=9.5, color=ps.CURVE_ORANGE, ha="center")
    ax2.text(0.34, 0.47, "$D$", ha="center", va="center", fontsize=12, color=INK)

    # Solid: curved face y = x^2 and two planar faces z = 0 and z = 1 - y.
    u = np.linspace(-1.0, 1.0, 81)
    t = np.linspace(0.0, 1.0, 61)
    U, T = np.meshgrid(u, t)

    # Curved side.
    Xc = U
    Yc = U**2
    Zc = T * (1.0 - U**2)
    # Bottom plane z = 0, with y = x^2 + s(1 - x^2).
    Xb = U
    Yb = U**2 + T * (1.0 - U**2)
    Zb = np.zeros_like(Yb)
    # Top plane z = 1 - y.
    Xt = U
    Yt = Yb.copy()
    Zt = 1.0 - Yt

    # Axes behind filled faces.
    all_points = [(Xc, Yc, Zc), (Xb, Yb, Zb), (Xt, Yt, Zt)]
    ps.fit_3d(ax3, all_points, margin=0.10)
    ax3.view_init(elev=22, azim=30)
    draw_axes(ax3)

    ps.surface(ax3, Xb, Yb, Zb, face=ps.PLANE_FACE, alpha=0.46, stride=6,
               wire=ps.PLANE_EDGE, linewidth=0.28, gradient=False, zorder=3)
    ps.surface(ax3, Xt, Yt, Zt, face=ps.PLANE_FACE, alpha=0.44, stride=6,
               wire=ps.PLANE_EDGE, linewidth=0.28, gradient=False, zorder=4)
    ps.surface(ax3, Xc, Yc, Zc, face=ps.SURFACE_FACE, alpha=0.50, stride=3,
               wire=ps.SURFACE_WIRE, linewidth=0.36, gradient=True, zorder=5)

    # Boundary curves on the solid.
    bx = np.linspace(-1.0, 1.0, 401)
    ps.curve(ax3, bx, bx**2, np.zeros_like(bx), color=CURVE_EDGE, linewidth=1.8, zorder=10)
    ps.curve(ax3, bx, bx**2, 1.0 - bx**2, color=CURVE_EDGE, linewidth=1.9, zorder=10)
    ps.curve(ax3, np.array([-1.0, 1.0]), np.array([1.0, 1.0]), np.array([0.0, 0.0]),
             color=CURVE_EDGE, linewidth=1.8, zorder=10)

    # Decisive vertices.
    ps.point(ax3, 1.0, 1.0, 0.0, text="$(1,1,0)$", dx=5, dy=-8, size=11)
    ps.point(ax3, -1.0, 1.0, 0.0, text="$(-1,1,0)$", dx=8, dy=-8, size=11)

    out = Path("attempt/part1_figure1.png")
    ps.save(fig, str(out), pad=12)
    print("saved", out)


if __name__ == "__main__":
    main()
