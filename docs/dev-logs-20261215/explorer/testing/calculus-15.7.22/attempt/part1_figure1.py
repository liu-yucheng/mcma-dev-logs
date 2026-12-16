"""Draw the cylinder x^2 + z^2 = 4 between the planes y = -1 and y + z = 4.

The left panel shows the projection on the xz-plane.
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
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.36, 0.00, 0.64, 1.00])

theta = np.linspace(0.0, 2.0 * np.pi, 120)
radius = np.linspace(0.0, 2.0, 30)
s = np.linspace(0.0, 1.0, 40)

# Lateral face: (2 cos(theta), y, 2 sin(theta)), -1 <= y <= 4 - 2 sin(theta).
TH, S = np.meshgrid(theta, s)
Z_shell = 2.0 * np.sin(TH)
Y_shell = -1.0 + S * (5.0 - Z_shell)
X_shell = 2.0 * np.cos(TH)
ps.surface(ax, X_shell, Y_shell, Z_shell, alpha=0.46, stride=3, zorder=3)

# Circular end at y = -1.
TH_d, R_d = np.meshgrid(theta, radius)
X_disk = R_d * np.cos(TH_d)
Z_disk = R_d * np.sin(TH_d)
ps.surface(ax, X_disk, np.full_like(X_disk, -1.0), Z_disk,
           face=ps.PLANE_FACE, alpha=0.38, stride=3, zorder=1)

# Slanted end at y = 4 - z.
ps.surface(ax, X_disk, 4.0 - Z_disk, Z_disk,
           face=ps.PLANE_FACE, alpha=0.42, stride=3, zorder=4)

# Rims where the cylinder meets the two planes.
ps.curve(ax, 2.0 * np.cos(theta), np.full_like(theta, -1.0), 2.0 * np.sin(theta),
         color=ps.TRACE_BLUE, linewidth=1.6, zorder=9)
ps.curve(ax, 2.0 * np.cos(theta), 4.0 - 2.0 * np.sin(theta), 2.0 * np.sin(theta),
         color=ps.TRACE_RED, linewidth=1.6, zorder=9)

ps.fit_3d(ax, [(X_shell, Y_shell, Z_shell),
               (X_disk, np.full_like(X_disk, -1.0), Z_disk),
               (X_disk, 4.0 - Z_disk, Z_disk)], margin=0.10, zoom=1.12)
ax.view_init(elev=22, azim=34)
ps.axes_3d(ax, signed=True)
ax.text2D(0.80, 0.84, r"$y+z=4$", transform=ax.transAxes, ha="right", va="center",
          fontsize=9.5, color=ps.INK)
ax.text2D(0.20, 0.84, r"$y=-1$", transform=ax.transAxes, ha="left", va="center",
          fontsize=9.5, color=ps.INK)

# Projection on the xz-plane: the disk x^2 + z^2 <= 4.
ax2 = fig.add_axes([0.02, 0.14, 0.31, 0.72])
xx = np.linspace(-2.0, 2.0, 400)
ax2.fill_between(xx, -np.sqrt(4.0 - xx**2), np.sqrt(4.0 - xx**2),
                 color=ps.REGION_FILL, alpha=0.90, zorder=2)
ax2.plot(2.0 * np.cos(theta), 2.0 * np.sin(theta), color=ps.REGION_EDGE, lw=1.4, zorder=3)
ps.axes_2d(ax2, (-2.7, 2.7), (-2.7, 2.7), xlabel="x", ylabel="z",
           xticks=(-2, 2), yticks=(-2, 2))
ax2.text(0.20, 2.18, r"$x^2+z^2=4$", color=ps.CURVE_ORANGE, fontsize=10)

out = HERE / "part1_figure1.png"
ps.save(fig, str(out))
(HERE / "part1_figure1.b64.txt").write_text(
    base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii"
)
