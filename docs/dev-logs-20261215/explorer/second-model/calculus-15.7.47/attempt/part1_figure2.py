"""Figure 2: construction of the solid E for Stewart 15.7 #47.

One 3D panel: the parabolic cylinder y = x^2 as a pale wireframe, the two
planes z = 0 and y + z = 1 as light translucent sheets, and the three
intersection curves drawn thick - cylinder with floor (orange), cylinder
with roof (dark blue-violet), plane with plane (black segment).

The figure answers: which surfaces build the solid, and which curves are
their pairwise intersections?
"""

import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import matplotlib.pyplot as plt

import plot_style as ps

ps.style()
OUT = os.path.join(HERE, "part1_figure2.png")

fig, ax3 = ps.figure_3d(figsize=(3.4, 3.1))

# light plane sheets: floor z = 0 and roof y + z = 1
fx = (-1.30, 1.30)
fy = (-0.35, 1.35)
floor_corners = [(fx[0], fy[0], 0.0), (fx[1], fy[0], 0.0),
                 (fx[1], fy[1], 0.0), (fx[0], fy[1], 0.0)]
ps.plane(ax3, floor_corners, alpha=0.20, edge="#dddddd", linewidth=0.5,
         zorder=1)
ry = (-0.35, 1.00)
roof_corners = [(fx[0], ry[0], 1.0 - ry[0]), (fx[1], ry[0], 1.0 - ry[0]),
                (fx[1], ry[1], 1.0 - ry[1]), (fx[0], ry[1], 1.0 - ry[1])]
ps.plane(ax3, roof_corners, alpha=0.20, edge="#dddddd", linewidth=0.5,
         zorder=1.4)

# parabolic cylinder wall y = x^2 as a pale wireframe (no fill)
xg = np.linspace(-1.0, 1.0, 25)
sg = np.linspace(0.0, 1.0, 9)
X, S = np.meshgrid(xg, sg)
Yc = X**2
Zc = S * (1.0 - X**2)
ps.wireframe(ax3, X, Yc, Zc, color="#8d97e0", stride=1, linewidth=0.55)

# the three pairwise intersection curves
t = np.linspace(-1.0, 1.0, 161)
zeros = np.zeros_like(t)
ones = np.ones_like(t)
ps.curve(ax3, t, t**2, zeros, color=ps.REGION_EDGE, linewidth=2.2,
         zorder=9)                     # cylinder meets z = 0
ps.curve(ax3, t, t**2, 1.0 - t**2, color=ps.SURFACE_WIRE, linewidth=2.2,
         zorder=10)                    # cylinder meets y + z = 1
ps.curve(ax3, t[::-1], ones, zeros, color=ps.INK, linewidth=1.8,
         zorder=9)                     # plane meets plane

# limits and aspect, then camera
ps.fit_3d(ax3, [(X, Yc, Zc)], margin=0.10)
ax3.view_init(elev=22, azim=30)

# axes through the origin: signed x, half y and z (matches figure 1)
from mpl_toolkits.mplot3d import proj3d  # noqa: E402


def axes_custom(ax, specs, labelpad=11, zorder=1):
    """Draw black axes through the origin with per-axis signed tails."""
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for tip, tail, name in specs:
        t2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=ps.INK, lw=0.9, zorder=zorder)
        vx, vy = t2[0] - origin2[0], t2[1] - origin2[1]
        n = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=t2, xytext=(-13.0 * vx / n, -13.0 * vy / n),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=zorder + 12)
        ax.annotate("$%s$" % name, xy=t2,
                    xytext=(labelpad * vx / n, labelpad * vy / n),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=zorder + 12)


axes_custom(ax3, [((1.02, 0, 0), (-1.02, 0, 0), "x"),
                  ((0, 1.50, 0), (0, 0, 0), "y"),
                  ((0, 0, 1.48), (0, 0, 0), "z")])

# the two corners where all three curves meet
ps.point(ax3, 1.0, 1.0, 0.0, text="$(1,1,0)$", dx=6, dy=-5)
ps.point(ax3, -1.0, 1.0, 0.0, text="$(-1,1,0)$", dx=10, dy=10)

# equation labels in open white space
ps.label_3d(ax3, 0.5, 0.25, 0.5, "$y=x^2$", dx=-34, dy=4, fontsize=9.5)
ps.label_3d(ax3, 0.25, 0.0625, 0.9375, "$y+z=1$", dx=-36, dy=42,
            fontsize=9.5)
ps.label_3d(ax3, 0.70, 0.90, 0.0, "$z=0$", dx=-18, dy=-30, fontsize=9.5)

ps.save(fig, OUT, pad=12)
print("saved", OUT)
