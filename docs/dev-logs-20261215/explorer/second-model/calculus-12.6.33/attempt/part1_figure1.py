"""Draw the reference-style sketch of the ellipsoid in attempt/part1_figure1.png.

The reduced surface is x^2 + (y - 2)^2 / 4 + (z - 3)^2 = 1: an ellipsoid with
center (0, 2, 3) and semiaxes 1, 2, 1 along x, y, z. The panel is one filled
translucent blue-violet surface with a fine dark mesh and black axes through
the origin, in the textbook camera pose.
"""

import base64
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))

import numpy as np
import plot_style as ps
from mpl_toolkits.mplot3d import proj3d


def ellipsoid_grid(n_phi=81, n_theta=81):
    """Return the grid (X, Y, Z) of the translated ellipsoid surface.

    The parametrization is x = sin(phi) cos(theta), y = 2 sin(phi) sin(theta) + 2,
    z = cos(phi) + 3, with phi in [0, pi] and theta in [0, 2 pi].
    """
    phi = np.linspace(0.0, np.pi, n_phi)
    theta = np.linspace(0.0, 2.0 * np.pi, n_theta)
    phi, theta = np.meshgrid(phi, theta, indexing="ij")
    xs = np.sin(phi) * np.cos(theta)
    ys = 2.0 * np.sin(phi) * np.sin(theta) + 2.0
    zs = np.cos(phi) + 3.0
    return xs, ys, zs


def axes_asymmetric(ax, names, tips, tails, labelpad=11, zorder=1):
    """Draw black axes through the origin with a per-side reach.

    The palette, the arrow-tip construction, and the label placement follow the
    reference module axes_3d; only the reach lengths differ, because the
    ellipsoid sits offset from the origin and the symmetric helper would draw
    very long empty negative tails.
    """
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for tip, tail, name in zip(tips, tails, names):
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
        ax.annotate("$%s$" % name, xy=tip2,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=zorder + 1)


def main():
    """Build the sketch, save the PNG, and write its Base64 text."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))
    xs, ys, zs = ellipsoid_grid()
    ps.surface(ax, xs, ys, zs, alpha=0.56, stride=4)
    # Isotropic limits that include the origin with room for the negative tails.
    ax.set_xlim(-2.75, 2.75)
    ax.set_ylim(-0.75, 4.75)
    ax.set_zlim(-0.75, 4.75)
    ax.set_box_aspect((1.0, 1.0, 1.0), zoom=1.42)
    ax.view_init(elev=23, azim=30)
    axes_asymmetric(
        ax,
        names=("x", "y", "z"),
        tips=((2.60, 0, 0), (0, 4.50, 0), (0, 0, 4.55)),
        tails=((-2.60, 0, 0), (0, -1.30, 0), (0, 0, -1.30)),
    )
    ps.point(ax, 0.0, 2.0, 3.0, "$(0,2,3)$", dx=7, dy=6)
    ps.save(fig, str(HERE / "part1_figure1.png"))
    payload = (HERE / "part1_figure1.png").read_bytes()
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(payload).decode("ascii"), encoding="ascii")
    print("saved attempt/part1_figure1.png and attempt/part1_figure1.b64.txt")


if __name__ == "__main__":
    main()
