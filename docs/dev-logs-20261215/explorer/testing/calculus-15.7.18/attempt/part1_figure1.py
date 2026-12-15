"""Figures for the first-octant wedge in 15.7.18."""
import base64
import sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps

ps.style()
fig, ax3 = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])
# Triangular domain in the xy-plane: 0 <= x <= y/3, 0 <= y <= 3.
y = np.linspace(0, 3, 80)
x = np.linspace(0, 1, 50)
X, Y = np.meshgrid(x, y)
mask = X <= Y / 3
Z = np.sqrt(np.maximum(0, 9 - Y**2))
X = np.where(mask, X, np.nan); Y = np.where(mask, Y, np.nan); Z = np.where(mask, Z, np.nan)
ps.surface(ax3, X, Y, Z, alpha=0.35, stride=4)
ps.surface(ax3, X, Y, np.zeros_like(X), alpha=0.35, stride=4)
# Plane y=3x: use y as coordinate and x=y/3, with z from 0 to sqrt(9-y^2).
yy = np.linspace(0, 3, 40)
zz = np.linspace(0, 1, 20)
Yp, Tp = np.meshgrid(yy, zz)
ps.surface(ax3, Yp / 3.0, Yp, Tp * np.sqrt(9 - Yp**2), face=ps.PLANE_FACE, alpha=0.55, stride=3)
ps.fit_3d(ax3, [(X, Y, Z), (Yp/3, Yp, Tp*np.sqrt(9-Yp**2))], margin=0.10, zoom=1.12)
ax3.view_init(elev=24, azim=38)
ps.axes_3d(ax3, signed=True)
ps.label_3d(ax3, 0.85, 2.75, 1.5, r"$y=3x$", fontsize=8.4)

ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
x1 = np.linspace(0, 1, 300)
ax2.fill_between(x1, 3 * x1, 3.0, color=ps.REGION_FILL, alpha=0.85)
ax2.plot(x1, 3 * x1, color=ps.TRACE_RED, lw=1.6, label=r"$y=3x$")
ax2.plot([0, 1], [3, 3], color=ps.TRACE_BLUE, lw=1.6, label=r"$y=3$")
ax2.plot([0, 0], [0, 3], color=ps.TRACE_TEAL, lw=1.6, label=r"$x=0$")
ax2.legend(loc='lower right', fontsize=8.4, frameon=False)
ps.axes_2d(ax2, (-0.08, 1.30), (-0.15, 3.45), xlabel='x', ylabel='y', xticks=(0.5, 1), yticks=(1, 2, 3))
ax2.set_title('Projection onto the $xy$-plane', fontsize=10)
out = HERE / 'part1_figure1.png'
ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
