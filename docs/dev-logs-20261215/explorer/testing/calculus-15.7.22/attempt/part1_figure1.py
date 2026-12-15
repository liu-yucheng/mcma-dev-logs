"""The cylinder slice between y=-1 and y+z=4 for 15.7.22."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])
th = np.linspace(0, 2*np.pi, 100)
# Cylinder shell: theta fixes z=2 sin(theta); y ranges from -1 to 4-z.
TH, S = np.meshgrid(th, np.linspace(0, 1, 40))
ZZ = 2*np.sin(TH)
XX = 2*np.cos(TH)
YY = -1 + S*(5 - ZZ)
ps.surface(ax, XX, YY, ZZ, alpha=0.55, stride=3)
# lower disk and tilted upper plane
r = np.linspace(0, 2, 20); TH, R = np.meshgrid(th, r)
ps.surface(ax, R*np.cos(TH), np.full_like(R, -1.0), R*np.sin(TH), alpha=0.35, stride=3)
ps.surface(ax, R*np.cos(TH), 4 - R*np.sin(TH), R*np.sin(TH), alpha=0.35, stride=3)
ps.fit_3d(ax, [(2*np.cos(TH), 4-2*np.sin(TH), 2*np.sin(TH))], margin=0.10, zoom=1.08)
ax.view_init(elev=22, azim=38); ps.axes_3d(ax, signed=True)
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
zz = np.linspace(-2, 2, 400)
ax2.fill_between(zz, -1, 4-zz, color=ps.REGION_FILL, alpha=0.85)
ax2.plot(zz, 4-zz, color=ps.TRACE_RED, lw=1.6, label=r"$y=4-z$")
ax2.plot(zz, np.full_like(zz, -1), color=ps.TRACE_BLUE, lw=1.6, label=r"$y=-1$")
ax2.plot([-2, 2], [0, 0], color=ps.INK, lw=1.0)
ps.axes_2d(ax2, (-2.7, 2.7), (-1.5, 6.8), xlabel='z', ylabel='y', xticks=(-2, 2), yticks=(-1, 2, 4, 6))
ax2.legend(loc='upper right', fontsize=8.3, frameon=False)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
