"""Figure 1: the projection D and the solid E for Stewart 15.7 #47.

Left panel: the projection D = {-1 <= x <= 1, x^2 <= y <= 1} on the xy-plane,
filled in orange with the boundary curves labeled.

Right panel: the solid E with the parabolic cylinder wall in translucent
blue-violet, the two planar faces in translucent tan, the boundary edges,
dashed projection rays along z, and the decisive vertices marked.

The figure answers: where is the solid, and what are the bounds for
x, y, and z?
"""

import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import matplotlib.pyplot as plt

import plot_style as ps

ps.style()
OUT = os.path.join(HERE, "part1_figure1.png")

fig = plt.figure(figsize=(6.6, 3.3))
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False

# ------------------------- left panel: projection D -------------------------
xs = np.linspace(-1.0, 1.0, 241)
ps.region_2d(ax2, xs, xs**2, np.ones_like(xs))
ps.axes_2d(ax2, (-1.45, 1.45), (-0.32, 1.42), xticks=(-1, 1), yticks=(1,))
ps.region_label(ax2, 0.58, 0.22, "$y=x^2$")
ps.region_label(ax2, 0.34, 1.09, "$y=1$")
for vx, vy in ((-1.0, 1.0), (1.0, 1.0), (0.0, 0.0)):
    ax2.plot([vx], [vy], marker="o", ms=3.2, color=ps.INK, zorder=9)

# ------------------------- right panel: solid E -----------------------------
t = np.linspace(-1.0, 1.0, 161)
zeros = np.zeros_like(t)
ones = np.ones_like(t)
base_parabola = np.column_stack([t, t**2, zeros])          # cylinder ∩ floor
closing_segment = np.column_stack([t[::-1], ones, zeros])  # plane ∩ plane
bottom_polygon = np.vstack([base_parabola, closing_segment])
top_parabola = np.column_stack([t, t**2, 1.0 - t**2])      # cylinder ∩ roof
top_polygon = np.vstack([top_parabola, closing_segment])

# planar faces (translucent tan), painted under the curved wall
ps.plane(ax3, bottom_polygon, alpha=0.44, zorder=2)
ps.plane(ax3, top_polygon, alpha=0.50, zorder=3)

# parabolic cylinder wall y = x^2, 0 <= z <= 1 - x^2 (blue-violet, meshed)
xg = np.linspace(-1.0, 1.0, 81)
sg = np.linspace(0.0, 1.0, 31)
X, S = np.meshgrid(xg, sg)
Yc = X**2
Zc = S * (1.0 - X**2)
ps.surface(ax3, X, Yc, Zc, alpha=0.56, stride=3, zorder=4)

# projected outline in orange on the floor z = 0 (also the base edges)
ps.curve(ax3, base_parabola[:, 0], base_parabola[:, 1], base_parabola[:, 2],
         color=ps.REGION_EDGE, linewidth=1.4, zorder=2.5)
ps.curve(ax3, closing_segment[:, 0], closing_segment[:, 1], closing_segment[:, 2],
         color=ps.REGION_EDGE, linewidth=1.4, zorder=2.5)
# roof edge: cylinder meets the plane y + z = 1
ps.curve(ax3, top_parabola[:, 0], top_parabola[:, 1], top_parabola[:, 2],
         color=ps.SURFACE_WIRE, linewidth=1.7, zorder=9)

# dashed projection rays along z from characteristic rim points to z = 0
ray_points = [(0.0, 0.0, 1.0), (0.7, 0.49, 0.51), (-0.7, 0.49, 0.51)]
ps.projection_rays(ax3, ray_points, axis=2, plane_value=0.0, zorder=1.6)

# limits and aspect, then camera, then vertex dots and labels
ps.fit_3d(ax3, [(X, Yc, Zc),
                (bottom_polygon[:, 0], bottom_polygon[:, 1], bottom_polygon[:, 2]),
                (top_polygon[:, 0], top_polygon[:, 1], top_polygon[:, 2])],
          margin=0.10)
ax3.view_init(elev=22, azim=30)

# decisive vertices (annotated after the camera is fixed so the projected
# anchor points match the final view)
ps.point(ax3, 0.0, 0.0, 1.0, text="$(0,0,1)$", dx=-31, dy=8)
ps.point(ax3, 1.0, 1.0, 0.0, text="$(1,1,0)$", dx=8, dy=-6)

# custom axes: x signed (the solid crosses x = 0), y and z positive halves
from mpl_toolkits.mplot3d import proj3d  # noqa: E402


def axes_custom(ax, specs, labelpad=11, zorder=1):
    """Draw black axes through the origin with per-axis signed tails.

    Each spec is (tip, tail, name); tails at the origin give half-axes.
    """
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

# surface equation labels in open space
ps.label_3d(ax3, 0.5, 0.25, 0.5, "$y=x^2$", dx=-35, dy=4, fontsize=10)
ps.label_3d(ax3, 0.25, 0.0625, 0.9375, "$y+z=1$", dx=-40, dy=40, fontsize=10)
ps.label_3d(ax3, 0.70, 0.90, 0.0, "$z=0$", dx=-23, dy=-32, fontsize=10)
ps.label_3d(ax3, -0.10, 1.00, -0.30, "project along $z$ onto $z=0$",
            fontsize=7.5, color="#777777", dx=0, dy=0)

ps.save(fig, OUT, pad=12)
print("saved", OUT)
