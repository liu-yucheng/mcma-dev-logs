"""Draw the xz-projection and the solid rectangular pyramid.

The left panel answers which region D in the xz-plane contains the columns.
The right panel answers which solid stands above D and below y = 2 - 2z.
"""

import base64
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plot_style as ps


BASE = np.array(
    [
        [0.0, 0.0, 0.0],
        [1.0, 0.0, 0.0],
        [1.0, 2.0, 0.0],
        [0.0, 2.0, 0.0],
    ]
)
APEX = np.array([0.0, 0.0, 1.0])


def draw_projection(ax):
    """Draw the triangular projection D: x >= 0, z >= 0, x + z <= 1."""
    xs = np.linspace(0.0, 1.0, 240)
    ps.region_2d(ax, xs, np.zeros_like(xs), 1.0 - xs)
    ps.axes_2d(
        ax,
        (-0.16, 1.22),
        (-0.18, 1.28),
        xlabel="x",
        ylabel="z",
        xticks=(1,),
        yticks=(1,),
    )
    ps.region_label(ax, 0.27, 0.91, "$x+z=1$", fontsize=10)
    ax.text(0.31, 0.30, "$D$", color=ps.INK, fontsize=10.5, ha="center", va="center")
    for spine in ax.spines.values():
        spine.set_visible(False)


def draw_solid(ax):
    """Draw the oblique rectangular pyramid with translucent tan faces."""
    vertex_points = np.vstack([BASE, APEX])
    ps.fit_3d(
        ax,
        [(vertex_points[:, 0], vertex_points[:, 1], vertex_points[:, 2])],
        margin=0.12,
        zoom=1.38,
    )
    ax.view_init(elev=22, azim=30)

    ps.plane(
        ax,
        BASE,
        alpha=0.46,
        edge=ps.PLANE_EDGE,
        linewidth=0.55,
        zorder=2.0,
    )
    ps.plane(
        ax,
        [[0, 0, 0], [0, 2, 0], APEX],
        alpha=0.50,
        edge=ps.PLANE_EDGE,
        linewidth=0.55,
        zorder=2.1,
    )
    ps.plane(
        ax,
        [[0, 0, 0], [1, 0, 0], APEX],
        alpha=0.50,
        edge=ps.PLANE_EDGE,
        linewidth=0.55,
        zorder=2.2,
    )
    ps.plane(
        ax,
        [[1, 0, 0], [1, 2, 0], APEX],
        alpha=0.60,
        edge=ps.PLANE_EDGE,
        linewidth=0.55,
        zorder=2.4,
    )
    ps.plane(
        ax,
        [[0, 2, 0], [1, 2, 0], APEX],
        alpha=0.58,
        edge=ps.PLANE_EDGE,
        linewidth=0.55,
        zorder=2.6,
    )

    for index in range(4):
        ps.curve(
            ax,
            [BASE[index, 0], BASE[(index + 1) % 4, 0]],
            [BASE[index, 1], BASE[(index + 1) % 4, 1]],
            [BASE[index, 2], BASE[(index + 1) % 4, 2]],
            color=ps.SURFACE_FACE,
            linewidth=1.3,
            zorder=10,
        )
        ps.curve(
            ax,
            [BASE[index, 0], APEX[0]],
            [BASE[index, 1], APEX[1]],
            [BASE[index, 2], APEX[2]],
            color=ps.SURFACE_FACE,
            linewidth=1.3,
            zorder=10,
        )

    ps.axes_3d(ax, names=("x", "y", "z"), reach=(1.58, 2.20, 1.55),
               labelpad=10, zorder=1, signed=False)

    ps.point(ax, APEX[0], APEX[1], APEX[2], text="$P(0,0,1)$", dx=-50, dy=-2, size=8.0)
    ps.point(ax, 1.0, 2.0, 0.0, text="$(1,2,0)$", dx=-12, dy=-14, size=6.0)


def main():
    """Build the combined figure, save the PNG, and write its Base64 text."""
    ps.style()
    fig = plt.figure(figsize=(6.4, 3.2))
    ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
    ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
    ax3.set_axis_off()
    ax3.computed_zorder = False

    draw_projection(ax2)
    draw_solid(ax3)

    output_directory = Path(__file__).resolve().parent
    output_path = output_directory / "part1_figure1.png"
    ps.save(fig, str(output_path))
    b64_path = output_directory / "part1_figure1.b64.txt"
    b64_path.write_text(base64.b64encode(output_path.read_bytes()).decode("ascii"), encoding="utf-8")
    print(f"saved {output_path} and {b64_path}")


if __name__ == "__main__":
    main()
