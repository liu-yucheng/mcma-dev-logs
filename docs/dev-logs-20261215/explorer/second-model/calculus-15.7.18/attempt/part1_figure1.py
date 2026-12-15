"""Figure 1 for Exercise 15.7.18.

Left panel: the projection D of the solid on the xy-plane (orange triangle).
Right panel: the first-octant solid E with tan planar faces, the blue-violet
quarter-cylinder face, dashed projection rays along z, and the decisive
vertices.  The figure answers one question: which plane region is the
projection of E, and which bounds does it produce?
"""

from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt

import plot_style as ps

OUT = Path(__file__).resolve().parent / "part1_figure1.png"

ps.style()

fig = plt.figure(figsize=(6.6, 3.3))

# ------------------------- left panel: projection -------------------------
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
ps.axes_2d(ax2, xlim=(-0.4, 1.5), ylim=(-0.55, 3.7), xticks=(1,), yticks=())

xs = np.array([0.0, 1.0])
ps.region_2d(ax2, xs, 3.0 * xs, np.full_like(xs, 3.0))
ax2.plot([0.0, 1.0, 0.0, 0.0], [0.0, 3.0, 3.0, 0.0],
         color=ps.REGION_EDGE, lw=1.3, zorder=4)

for vx, vy in ((1.0, 3.0), (0.0, 3.0)):
    ax2.plot([vx], [vy], marker="o", ms=3.5, color=ps.INK, zorder=6)
ax2.text(1.08, 3.0, "$(1,\\ 3)$", fontsize=9, color=ps.INK,
         ha="left", va="center")
ax2.text(-0.10, 3.0, "$(0,\\ 3)$", fontsize=9, color=ps.INK,
         ha="right", va="center")
ps.region_label(ax2, 0.66, 1.52, "$y = 3x$", color=ps.REGION_EDGE)
ps.region_label(ax2, 0.52, 3.22, "$y = 3$", color=ps.REGION_EDGE, ha="center")
ps.region_label(ax2, 0.30, 2.15, "$D$", color=ps.REGION_EDGE, fontsize=11)

# --------------------------- right panel: solid ---------------------------
ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False
ax3.view_init(elev=22, azim=30)

# quarter-cylinder face y^2 + z^2 = 9, 0 <= x <= y/3
theta = np.linspace(0.0, np.pi / 2.0, 25)
sfrac = np.linspace(0.0, 1.0, 9)
TH, S = np.meshgrid(theta, sfrac)
Xc = S * np.cos(TH)
Yc = 3.0 * np.cos(TH)
Zc = 3.0 * np.sin(TH)

# base triangle on z = 0 (this is the shadow D)
ps.plane(ax3, [(0, 0, 0), (1, 3, 0), (0, 3, 0)], zorder=2)
# back quarter-disk face x = 0
arc = [(0.0, 3.0 * np.cos(t), 3.0 * np.sin(t))
       for t in np.linspace(0.0, np.pi / 2.0, 13)]
ps.plane(ax3, [(0, 0, 0), (0, 3, 0)] + arc, zorder=2)

# orange outline of the shadow on the plane z = 0
ax3.plot([0, 1, 0], [0, 3, 3], [0, 0, 0],
         color=ps.REGION_EDGE, lw=1.5, zorder=2)

# dashed projection rays parallel to z from rim points of the top curve
ray_y = np.array([0.6, 1.4, 2.2, 2.8])
rim = np.column_stack([ray_y / 3.0, ray_y, np.sqrt(9.0 - ray_y**2)])
ps.projection_rays(ax3, rim, axis=2, plane_value=0.0, zorder=1)

# cylinder face (drawn first), then the slanted plane x = y/3 in front
ps.surface(ax3, Xc, Yc, Zc, alpha=0.56, stride=2, zorder=3)

yf = np.linspace(0.0, 3.0, 41)
vf = np.linspace(0.0, 1.0, 9)
YF, VF = np.meshgrid(yf, vf)
ZF = VF * np.sqrt(9.0 - YF**2)
XF = YF / 3.0
ps.surface(ax3, XF, YF, ZF, face=ps.PLANE_FACE, alpha=0.46, stride=5,
           wire="#8f8478", linewidth=0.3, zorder=4)

# top curve where the plane meets the cylinder: z = sqrt(9 - y^2), x = y/3
yc = np.linspace(0.0, 3.0, 120)
ps.curve(ax3, yc / 3.0, yc, np.sqrt(9.0 - yc**2),
         color=ps.SURFACE_WIRE, linewidth=1.8, zorder=9)

corners = np.array([(0, 0, 0), (1, 3, 0), (0, 3, 0), (0, 0, 3)], float)
ps.fit_3d(ax3, [(Xc, Yc, Zc), (XF, YF, ZF),
                (rim[:, 0], rim[:, 1], rim[:, 2]),
                (corners[:, 0], corners[:, 1], corners[:, 2])],
          margin=0.08, zoom=1.38)
ps.axes_3d(ax3, names=("x", "y", "z"), reach=(1.5, 3.15, 3.15), signed=False)

# labeled bounds and decisive vertices (after fit_3d so anchors use the
# final camera projection)
ps.label_3d(ax3, 0.35, 2.12, 2.12, "$y^2 + z^2 = 9$", fontsize=9, dx=10, dy=2)
ps.label_3d(ax3, 0.5, 1.35, 0.85, "$x = y/3$", fontsize=9, dx=14, dy=-10)
ps.label_3d(ax3, 0.12, 0.36, 0.0, "project along $z$\nonto the $xy$-plane",
            fontsize=7.5, dx=-10, dy=-42)
ps.point(ax3, 1.0, 3.0, 0.0, "$(1,\\ 3,\\ 0)$", dx=10, dy=-4)
ps.point(ax3, 0.0, 0.0, 3.0, "$(0,\\ 0,\\ 3)$", dx=12, dy=8)

ps.save(fig, OUT, pad=12)
print("saved", OUT)
