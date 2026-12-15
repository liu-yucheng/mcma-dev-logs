"""The first-octant wedge with density rho=x^2+y^2 for 15.7.50."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])
y = np.linspace(0, 3, 80); x = np.linspace(0, 1, 50)
X, Y = np.meshgrid(x, y); mask = X <= Y/3
Z = np.sqrt(np.maximum(0, 9-Y**2))
ps.surface(ax, np.where(mask,X,np.nan), np.where(mask,Y,np.nan), np.where(mask,Z,np.nan), alpha=0.35, stride=4)
ps.surface(ax, np.where(mask,X,np.nan), np.where(mask,Y,np.nan), np.zeros_like(Z), alpha=0.30, stride=4)
yy = np.linspace(0, 3, 40); s = np.linspace(0, 1, 20)
Yp, S = np.meshgrid(yy, s)
ps.surface(ax, Yp/3.0, Yp, S*np.sqrt(9-Yp**2), face=ps.PLANE_FACE, alpha=0.50, stride=3)
ps.fit_3d(ax, [(X,Y,Z)], margin=0.10, zoom=1.10)
ax.view_init(elev=24, azim=38); ps.axes_3d(ax, signed=True)
ps.label_3d(ax, 0.85, 2.65, 1.5, r"$y=3x$", fontsize=8.4)
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
xx = np.linspace(0, 1, 300)
ax2.fill_between(xx, 3*xx, 3.0, color=ps.REGION_FILL, alpha=0.85)
ax2.plot(xx, 3*xx, color=ps.TRACE_RED, lw=1.6); ax2.plot([0,1],[3,3], color=ps.TRACE_BLUE, lw=1.6)
ps.axes_2d(ax2, (-0.08,1.32), (-0.15,3.45), xlabel='x', ylabel='y', xticks=(0.5, 1), yticks=(1, 2, 3))
ax2.set_title('Projection with density $x^2+y^2$', fontsize=10)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
