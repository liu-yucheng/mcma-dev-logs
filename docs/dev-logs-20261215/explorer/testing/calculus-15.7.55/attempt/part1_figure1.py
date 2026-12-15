"""The maximizing ellipsoid x^2+2y^2+3z^2<=1 for 15.7.55."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])
t = np.linspace(0, 2*np.pi, 100); u = np.linspace(-1, 1, 40)
U, T = np.meshgrid(u, t); r = np.sqrt(np.maximum(0, 1-U**2))
ps.surface(ax, r*np.cos(T), r*np.sin(T)/np.sqrt(2), U/np.sqrt(3), alpha=0.56, stride=3)
ps.fit_3d(ax, [(r*np.cos(T), r*np.sin(T)/np.sqrt(2), U/np.sqrt(3))], margin=0.14, zoom=1.16)
ax.view_init(elev=22, azim=34); ps.axes_3d(ax, signed=True)
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
tt = np.linspace(0, 2*np.pi, 400)
ax2.fill(np.cos(tt), np.sin(tt)/np.sqrt(2), color=ps.REGION_FILL, alpha=0.85)
ax2.plot(np.cos(tt), np.sin(tt)/np.sqrt(2), color=ps.TRACE_RED, lw=1.6)
ps.axes_2d(ax2, (-1.45,1.45), (-0.95,0.95), xlabel='x', ylabel='y', xticks=(-1, 1), yticks=(-0.5, 0.5))
ax2.set_title('Cross-section z = 0', fontsize=10)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
