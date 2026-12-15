"""Draw the paraboloid cap and its three coordinate-plane projections."""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

here = Path(__file__).resolve().parent
sys.path.insert(0, str(here))
import plot_style as ps

ps.style()
fig = plt.figure(figsize=(6.4, 5.4))
ax = fig.add_axes([0.10, 0.43, 0.80, 0.55], projection="3d")
ax.set_axis_off()
ax.computed_zorder = False

rr = np.linspace(0.0, 1.0, 40)
tt = np.linspace(0.0, 2.0 * np.pi, 100)
RR, TT = np.meshgrid(rr, tt)
XX, ZZ = 2.0 * RR * np.cos(TT), RR * np.sin(TT)
YY = 4.0 - XX**2 - 4.0 * ZZ**2
ps.surface(ax, XX, YY, ZZ, alpha=0.55, stride=3)
ps.curve(ax, 2.0 * np.cos(tt), np.zeros_like(tt), np.sin(tt), color=ps.TRACE_RED, linewidth=1.5)
ps.fit_3d(ax, [(XX, YY, ZZ)], margin=0.10, zoom=1.38)
ax.view_init(elev=24, azim=36)
ps.axes_3d(ax, signed=True)

ax1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
xx = np.linspace(-2.0, 2.0, 400)
ax1.fill_between(xx, 0.0, 4.0 - xx**2, color=ps.REGION_FILL, alpha=0.90)
ax1.plot(xx, 4.0 - xx**2, color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax1, (-3.2, 3.2), (-0.3, 5.5), xlabel="x", ylabel="y", xticks=(-2, 2), yticks=(2, 4))
ax1.set_title(r"D1: $xy$-plane", fontsize=10, pad=8)

ax2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
ee = np.linspace(0.0, 2.0 * np.pi, 400)
ax2.fill(2.0 * np.cos(ee), np.sin(ee), color=ps.REGION_FILL, alpha=0.90)
ax2.plot(2.0 * np.cos(ee), np.sin(ee), color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax2, (-3.0, 3.0), (-1.8, 1.8), xlabel="x", ylabel="z", xticks=(-2, 2), yticks=(-1, 1))
ax2.set_title(r"D2: $xz$-plane", fontsize=10, pad=8)

ax3 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
zz = np.linspace(-1.0, 1.0, 400)
ax3.fill_between(zz, 0.0, 4.0 - 4.0 * zz**2, color=ps.REGION_FILL, alpha=0.90)
ax3.plot(zz, 4.0 - 4.0 * zz**2, color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax3, (-1.8, 1.8), (-0.3, 5.5), xlabel="z", ylabel="y", xticks=(-1, 1), yticks=(2, 4))
ax3.set_title(r"D3: $yz$-plane", fontsize=10, pad=8)

out = here / "part1_figure1.png"
ps.save(fig, str(out))
(here / "part1_figure1.b64.txt").write_text(base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
