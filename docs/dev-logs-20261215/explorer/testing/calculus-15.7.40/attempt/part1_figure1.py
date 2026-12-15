"""Draw the solid bounded by z = 1 - y^2, x + z = 1, x = 0, and z = 0.

The left panel shows the projection on the yz-plane.
The right panel shows the three-dimensional solid.
"""

import base64
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps

ps.style()
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])

y = np.linspace(-1.0, 1.0, 60)
x = np.linspace(0.0, 1.0, 40)
s = np.linspace(0.0, 1.0, 40)

# Back face x = 0: 0 <= z <= 1 - y^2.
Y_back, S_back = np.meshgrid(y, s)
Z_back = S_back * (1.0 - Y_back**2)
ps.surface(ax, np.zeros_like(Y_back), Y_back, Z_back, alpha=0.30, stride=3, zorder=1)

# Bottom face z = 0: 0 <= x <= 1 and -1 <= y <= 1.
X_bottom, Y_bottom = np.meshgrid(x, y)
ps.surface(ax, X_bottom, Y_bottom, np.zeros_like(X_bottom),
           face=ps.PLANE_FACE, alpha=0.34, stride=3, zorder=2)

# Slanted face x + z = 1: 0 <= x <= 1 and |y| <= sqrt(x).
X_plane, T_plane = np.meshgrid(x, np.linspace(-1.0, 1.0, 60))
Y_plane = T_plane * np.sqrt(X_plane)
Z_plane = 1.0 - X_plane
ps.surface(ax, X_plane, Y_plane, Z_plane,
           face=ps.PLANE_FACE, alpha=0.42, stride=3, zorder=3)

# Parabolic cylinder face z = 1 - y^2: 0 <= x <= y^2.
Y_cyl, S_cyl = np.meshgrid(y, s)
X_cyl = S_cyl * Y_cyl**2
Z_cyl = 1.0 - Y_cyl**2
ps.surface(ax, X_cyl, Y_cyl, Z_cyl, alpha=0.46, stride=3, zorder=4)

# Boundary curves: the two parabolic edges and the rectangular base.
t = np.linspace(-1.0, 1.0, 400)
ps.curve(ax, t**2, t, 1.0 - t**2, color=ps.TRACE_RED, linewidth=1.8, zorder=9)
ps.curve(ax, np.zeros_like(t), t, 1.0 - t**2, color=ps.TRACE_BLUE, linewidth=1.6, zorder=9)
for y_edge in (-1.0, 1.0):
    ax.plot(x, np.full_like(x, y_edge), np.zeros_like(x), color=ps.INK, lw=0.8, zorder=8)
ax.plot(np.ones_like(t), t, np.zeros_like(t), color=ps.INK, lw=0.8, zorder=8)
ax.plot(np.zeros_like(t), t, np.zeros_like(t), color=ps.INK, lw=0.8, zorder=8)

ps.fit_3d(ax, [(X_plane, Y_plane, Z_plane), (X_cyl, Y_cyl, Z_cyl),
               (X_bottom, Y_bottom, np.zeros_like(X_bottom)),
               (np.zeros_like(Y_back), Y_back, Z_back)], margin=0.12, zoom=1.12)
ax.view_init(elev=22, azim=34)
ps.axes_3d(ax, signed=True)
ps.point(ax, 0.0, 0.0, 1.0, text=r"$(0,0,1)$", dx=8, dy=4, size=4.0)

# Projection on the yz-plane: -1 <= y <= 1 and 0 <= z <= 1 - y^2.
ax2 = fig.add_axes([0.03, 0.14, 0.30, 0.72])
yy = np.linspace(-1.0, 1.0, 400)
ax2.fill_between(yy, 0.0, 1.0 - yy**2, color=ps.REGION_FILL, alpha=0.90, zorder=2)
ax2.plot(yy, 1.0 - yy**2, color=ps.REGION_EDGE, lw=1.4, zorder=3)
ps.axes_2d(ax2, (-1.45, 1.45), (-0.20, 1.30), xlabel="y", ylabel="z",
           xticks=(-1, 1), yticks=(1,))
ax2.set_title(r"Projection on the $yz$-plane", fontsize=10, pad=6)
ax2.text(0.30, 1.02, r"$z=1-y^2$", color=ps.CURVE_ORANGE, fontsize=10)

out = HERE / "part1_figure1.png"
ps.save(fig, str(out))
(HERE / "part1_figure1.b64.txt").write_text(
    base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii"
)
