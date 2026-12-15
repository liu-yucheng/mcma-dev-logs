"""Figure 1: the projection domain D and the solid E.

Left panel: the projection of E along the y-axis onto the xz-plane, which is the
disk D: x^2 + z^2 <= 4 (answers: what region do we integrate over?).
Right panel: the solid enclosed by the cylinder x^2 + z^2 = 4 and the planes
y = -1 and y + z = 4, with the decisive vertices (0, 2, 2) and (0, 6, -2)
(answers: what does the solid look like and how do the bounds sit on it?).
"""

import matplotlib.pyplot as plt
import numpy as np
import plot_style as ps

ps.style()

fig = plt.figure(figsize=(6.6, 3.35))

# ------------------------------------------------------------------ left panel
ax2 = fig.add_axes([0.02, 0.14, 0.30, 0.72])
t = np.linspace(-2.0, 2.0, 400)
ps.axes_2d(ax2, xlim=(-3.3, 3.3), ylim=(-3.3, 3.3), xlabel="x", ylabel="z",
           xticks=(-2, 2), yticks=(-2, 2))
ps.region_2d(ax2, t, -np.sqrt(4.0 - t**2), np.sqrt(4.0 - t**2))
ps.region_label(ax2, 2.12, 1.42, r"$x^2 + z^2 = 4$", fontsize=10)
ax2.text(0.35, -0.85, "$D$", fontsize=11, color=ps.INK, ha="left", va="center")
fig.text(0.17, 0.012, "(a) The domain $D$ in the $xz$-plane",
         ha="center", va="bottom", fontsize=8.5, color="#333333")

# ----------------------------------------------------------------- right panel
ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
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

ps.fit_3d(ax3, [(Xw, Yw, Zw), (Xb, Yb, Zb), (Xt, Yt, Zt)], margin=0.10, zoom=1.30)
ax3.view_init(elev=21, azim=30)

ps.axes_3d(ax3, names=("x", "y", "z"), reach=(2.9, 6.4, 2.9), signed=True,
           zorder=1)

ps.label_3d(ax3, 1.00, -1.0, -1.73, "$y=-1$", fontsize=9.5, dx=-14, dy=-16)
ps.label_3d(ax3, -1.00, 5.73, 1.73, "$y+z=4$", fontsize=9.5, dx=-12, dy=12)
ps.label_3d(ax3, 0.00, 1.5, -2.0, "$x^2+z^2=4$", fontsize=9.5, dx=0, dy=-16)

ps.point(ax3, 0.0, 2.0, 2.0, "$(0,\\,2,\\,2)$", dx=7, dy=4)
ps.point(ax3, 0.0, 6.0, -2.0, "$(0,\\,6,\\,-2)$", dx=9, dy=2)

fig.text(0.69, 0.012, "(b) The solid $E$", ha="center", va="bottom",
         fontsize=8.5, color="#333333")

ps.save(fig, "attempt/part1_figure1.png")
print("saved attempt/part1_figure1.png")
