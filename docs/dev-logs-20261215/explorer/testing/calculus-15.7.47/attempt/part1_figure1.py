"""The solid under y+z=1 over the parabolic region y>=x^2 for 15.7.47."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(8.0, 4.2), rect=[0.44, 0.02, 0.54, 0.94])
x = np.linspace(-1, 1, 50); s = np.linspace(0, 1, 25)
X, S = np.meshgrid(x, s)
Y = X**2 + S*(1-X**2)
Z = 1 - Y
ps.surface(ax, X, Y, Z, alpha=0.34, stride=3)
ps.surface(ax, X, Y, np.zeros_like(Z), alpha=0.30, stride=3)
# curved boundary y=x^2
Xc, Zc = np.meshgrid(x, np.linspace(0, 1, 25))
Yc = Xc**2
mask = Zc <= 1 - Yc
ps.surface(ax, np.where(mask, Xc, np.nan), np.where(mask, Yc, np.nan), np.where(mask, Zc, np.nan), alpha=0.48, stride=3)
ps.fit_3d(ax, [(X, Y, Z), (Xc, Yc, Zc)], margin=0.12, zoom=1.10)
ax.view_init(elev=24, azim=36); ps.axes_3d(ax, signed=True)
ax2 = fig.add_axes([0.02, 0.16, 0.19, 0.70])
xx = np.linspace(-1, 1, 300)
ax2.fill_between(xx, xx**2, 1, color=ps.REGION_FILL, alpha=0.85)
ax2.plot(xx, xx**2, color=ps.TRACE_RED, lw=1.6); ax2.plot([-1,1],[1,1], color=ps.TRACE_BLUE, lw=1.6)
ps.axes_2d(ax2, (-1.5,1.5), (-0.15,1.38), xlabel='x', ylabel='y', xticks=(-1, 1), yticks=(1,))
ax2.set_title(r'$x^2\leq y\leq1$', fontsize=9)
ax3 = fig.add_axes([0.23, 0.16, 0.19, 0.70])
yy = np.linspace(0, 1, 300)
ax3.fill_between(yy, 0, 1-yy, color=ps.REGION_FILL, alpha=0.85)
ax3.plot(yy, 1-yy, color=ps.TRACE_TEAL, lw=1.6)
ps.axes_2d(ax3, (-0.08,1.28), (-0.08,1.28), xlabel='y', ylabel='z', xticks=(1,), yticks=(1,))
ax3.set_title(r'$0\leq z\leq1-y$', fontsize=9)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
