"""The wedge cut from the quarter cylinder for 15.7.23."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(8.0, 4.2), rect=[0.44, 0.02, 0.54, 0.94])
th = np.linspace(0, np.pi/2, 80)
y = np.linspace(0, 1, 35)
TH, YY = np.meshgrid(th, y)
ZZ = np.sqrt(1 - YY**2)
# curved quarter-cylinder shell over y in [0,1], x from y to 1
# Surface: for each (y, x), z=sqrt(1-y^2)
YY2, XX2 = np.meshgrid(y, np.linspace(0, 1, 30))
ZZ2 = np.sqrt(1-YY2**2)
mask = XX2 >= YY2
ps.surface(ax, np.where(mask, XX2, np.nan), np.where(mask, YY2, np.nan), np.where(mask, ZZ2, np.nan), alpha=0.42, stride=3)
# vertical plane y=x side: for each y, z 0..sqrt(1-y^2), x=y
Y3, S = np.meshgrid(y, np.linspace(0, 1, 20))
ps.surface(ax, Y3, Y3, S*np.sqrt(1-Y3**2), face=ps.PLANE_FACE, alpha=0.55, stride=3)
# plane x=1 side: y 0..1, z 0..sqrt(1-y^2)
Y4, S = np.meshgrid(y, np.linspace(0, 1, 20))
ps.surface(ax, np.ones_like(Y4), Y4, S*np.sqrt(1-Y4**2), face="#d9d0c4", alpha=0.60, stride=3)
ps.fit_3d(ax, [(np.ones_like(Y4), Y4, np.sqrt(1-Y4**2))], margin=0.10, zoom=1.10)
ax.view_init(elev=24, azim=36); ps.axes_3d(ax, signed=True)
ps.label_3d(ax, 0.82, 0.15, 0.72, r"$x=1$", fontsize=8.4)
ps.label_3d(ax, 0.35, 0.52, 0.35, r"$y=x$", fontsize=8.4)
ax2 = fig.add_axes([0.02, 0.15, 0.19, 0.72])
x1 = np.linspace(0, 1, 200)
ax2.fill_between(x1, 0, x1, color=ps.REGION_FILL, alpha=0.85)
ax2.plot([0, 1], [0, 1], color=ps.TRACE_RED, lw=1.5)
ax2.plot([1, 1], [0, 1], color=ps.TRACE_BLUE, lw=1.5)
ps.axes_2d(ax2, (-0.08, 1.32), (-0.08, 1.25), xlabel='x', ylabel='y', xticks=(1,), yticks=(1,))
ax2.set_title(r'$0\leq y\leq x\leq 1$', fontsize=9)
ax3 = fig.add_axes([0.23, 0.15, 0.19, 0.72])
yy = np.linspace(0, 1, 300)
ax3.fill_between(yy, 0, np.sqrt(1-yy**2), color=ps.REGION_FILL, alpha=0.85)
ax3.plot(yy, np.sqrt(1-yy**2), color=ps.TRACE_TEAL, lw=1.5)
ps.axes_2d(ax3, (-0.08, 1.30), (-0.08, 1.30), xlabel='y', ylabel='z', xticks=(1,), yticks=(1,))
ax3.set_title(r'$y^2+z^2\leq1$', fontsize=9)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
