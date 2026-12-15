"""The sphere radius 1 cut by the cylinder r=cos(theta) for 15.8.26."""
import base64, sys
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps
ps.style()
fig, ax = ps.figure_3d(figsize=(6.4, 3.2), rect=[0.38, 0.00, 0.62, 1.00])
u = np.linspace(0, np.pi, 50); v = np.linspace(0, 2*np.pi, 100)
U, V = np.meshgrid(u, v)
X, Y, Z = np.sin(U)*np.cos(V), np.sin(U)*np.sin(V), np.cos(U)
ps.surface(ax, X, Y, Z, alpha=0.22, stride=4)
th = np.linspace(-np.pi/2, np.pi/2, 80); zz = np.linspace(-1, 1, 40)
TH, ZZ = np.meshgrid(th, zz)
R = np.cos(TH)
Zc = np.clip(ZZ, -np.sqrt(np.maximum(0,1-R**2)), np.sqrt(np.maximum(0,1-R**2)))
ps.surface(ax, R*np.cos(TH), R*np.sin(TH), Zc, face=ps.PLANE_FACE, alpha=0.42, stride=3)
ps.fit_3d(ax, [(X,Y,Z), (R*np.cos(TH), R*np.sin(TH), Zc)], margin=0.12, zoom=1.05)
ax.view_init(elev=24, azim=32); ps.axes_3d(ax, signed=True)
ps.label_3d(ax, 0.1, 0.75, 0.75, r"$r=\cos\theta$", fontsize=8.3)
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
tt = np.linspace(-np.pi/2, np.pi/2, 400); rr = np.cos(tt)
ax2.fill(rr*np.cos(tt), rr*np.sin(tt), color=ps.REGION_FILL, alpha=0.85)
ax2.plot(rr*np.cos(tt), rr*np.sin(tt), color=ps.TRACE_RED, lw=1.6)
phi = np.linspace(0, 2*np.pi, 400)
ax2.plot(np.cos(phi), np.sin(phi), color=ps.TRACE_BLUE, lw=1.2, ls='--')
ps.axes_2d(ax2, (-1.42,1.42), (-1.34,1.34), xlabel='x', ylabel='y', xticks=(-1, 1), yticks=(-1, 1))
ax2.set_title('Top view: cylinder inside sphere r = 1', fontsize=10)
out = HERE / 'part1_figure1.png'; ps.save(fig, str(out))
(HERE / 'part1_figure1.b64.txt').write_text(base64.b64encode(out.read_bytes()).decode(), encoding='ascii')
