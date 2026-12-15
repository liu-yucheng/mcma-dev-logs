"""Figure 2: how the bounds of E project, and the projection bounds in (z, y).

Left panel: the solid E with three dashed rays parallel to the y-axis that carry
points of the top rim down to the plane y = 0, where the projected outline is the
circle x^2 + z^2 = 4 (answers: why is the projection domain the disk x^2 + z^2 <= 4?).
Right panel: the projection of E onto the (z, y)-plane, the rectangle
-2 <= z <= 2, -1 <= y <= 6 cut by the line y = 4 - z (answers: how do the two
planes and the cylinder silhouette bound y once z is known?).
"""

import matplotlib.pyplot as plt
import numpy as np
import plot_style as ps

ps.style()

fig = plt.figure(figsize=(6.6, 3.35))

# ------------------------------------------------------------------ left panel
ax3 = fig.add_axes([0.02, 0.00, 0.52, 1.00], projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False

nu, nv = 120, 26
u = np.linspace(0.0, 2.0 * np.pi, nu)
v = np.linspace(0.0, 1.0, nv)
Xw = np.broadcast_to(2.0 * np.cos(u), (nv, nu)).copy()
Zw = np.broadcast_to(2.0 * np.sin(u), (nv, nu)).copy()
Yw = -1.0 + v[:, None] * (5.0 - 2.0 * np.sin(u))[None, :] * np.ones((nv, nu))

nr, nu2 = 20, 80
r = np.linspace(0.0, 2.0, nr)
u2 = np.linspace(0.0, 2.0 * np.pi, nu2)
R, U2 = np.meshgrid(r, u2, indexing="ij")
Xb, Yb, Zb = R * np.cos(U2), np.full_like(R, -1.0), R * np.sin(U2)
Xt, Yt, Zt = R * np.cos(U2), 4.0 - R * np.sin(U2), R * np.sin(U2)

ps.surface(ax3, Xb, Yb, Zb, face=ps.PLANE_FACE, alpha=0.52, stride=4,
           wire=ps.PLANE_EDGE, linewidth=0.28, gradient=False, zorder=2)
ps.surface(ax3, Xt, Yt, Zt, face=ps.PLANE_FACE, alpha=0.52, stride=4,
           wire=ps.PLANE_EDGE, linewidth=0.28, gradient=False, zorder=2)
ps.surface(ax3, Xw, Yw, Zw, face=ps.SURFACE_FACE, alpha=0.56, stride=4,
           wire=ps.SURFACE_WIRE, linewidth=0.38, gradient=True, zorder=3)

# Projected outline in the plane y = 0: the circle x^2 + z^2 = 4.
tc = np.linspace(0.0, 2.0 * np.pi, 200)
back = (tc >= 2.0 * np.pi / 3) & (tc <= 4.0 * np.pi / 3)
front = ~back
ps.curve(ax3, 2.0 * np.cos(tc[back]), np.zeros(back.sum()), 2.0 * np.sin(tc[back]),
         color=ps.REGION_EDGE, linewidth=1.7, zorder=2)
ps.curve(ax3, 2.0 * np.cos(tc[front]), np.zeros(front.sum()), 2.0 * np.sin(tc[front]),
         color=ps.REGION_EDGE, linewidth=1.7, zorder=9)

ps.fit_3d(ax3, [(Xw, Yw, Zw), (Xb, Yb, Zb), (Xt, Yt, Zt)], margin=0.10, zoom=1.30)
ax3.view_init(elev=21, azim=30)

ps.axes_3d(ax3, names=("x", "y", "z"), reach=(2.9, 6.4, 2.9), signed=True,
           zorder=1)

# Dashed rays parallel to the y-axis from three top-rim points to the plane y = 0.
rim = [(0.0, 2.0, 2.0), (-2.0, 4.0, 0.0), (0.0, 6.0, -2.0)]
ps.projection_rays(ax3, rim, axis=1, plane_value=0.0, color="#8a5a2b",
                   linewidth=1.0, mark=True, zorder=8)

fig.text(0.28, 0.012, "project along the $y$-axis onto the plane $y=0$",
         ha="center", va="bottom", fontsize=8.5, color="#333333")

# ----------------------------------------------------------------- right panel
ax2 = fig.add_axes([0.64, 0.10, 0.30, 0.76])
zs = np.linspace(-2.0, 2.0, 200)
ps.axes_2d(ax2, xlim=(-3.0, 3.0), ylim=(-2.3, 7.3), xlabel="z", ylabel="y",
           xticks=(-2, 2), yticks=(-1, 6))
ps.region_2d(ax2, zs, np.full_like(zs, -1.0), 4.0 - zs)
ps.region_label(ax2, 0.55, 3.95, r"$y = 4 - z$", fontsize=10)
ax2.scatter([-2.0, 2.0], [6.0, 2.0], s=12, color=ps.INK, zorder=10)
ax2.text(-2.0, 6.32, "$(-2,\\ 6)$", fontsize=9, color=ps.INK, ha="center",
         va="bottom")
ax2.text(2.18, 2.05, "$(2,\\ 2)$", fontsize=9, color=ps.INK, ha="left",
         va="center")
ax2.text(-2.25, 5.05, "$z=-2$", fontsize=9, color=ps.INK, ha="right", va="center")
ax2.text(2.25, 1.15, "$z=2$", fontsize=9, color=ps.INK, ha="left", va="center")
ax2.text(0.55, -1.45, "$y=-1$", fontsize=9, color=ps.INK, ha="left", va="top")

fig.text(0.79, 0.012, "(b) Projection bounds in the $(z, y)$-plane",
         ha="center", va="bottom", fontsize=8.5, color="#333333")

ps.save(fig, "attempt/part1_figure2.png")
print("saved attempt/part1_figure2.png")
