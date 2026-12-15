"""Draw the bounded cylinder and its three coordinate-plane projections."""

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

theta = np.linspace(0.0, 2.0 * np.pi, 100)
xx = np.linspace(-2.0, 2.0, 40)
TT, XX = np.meshgrid(theta, xx)
YY, ZZ = 3.0 * np.cos(TT), 3.0 * np.sin(TT)
ps.surface(ax, XX, YY, ZZ, alpha=0.55, stride=3)
ps.curve(ax, np.full_like(theta, 0.0), 3.0 * np.cos(theta), 3.0 * np.sin(theta),
         color=ps.TRACE_RED, linewidth=1.5)
ps.fit_3d(ax, [(XX, YY, ZZ)], margin=0.10, zoom=1.38)
ax.view_init(elev=22, azim=32)
ps.axes_3d(ax, signed=True)

ax1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
ax1.fill([-2, 2, 2, -2], [-3, -3, 3, 3], color=ps.REGION_FILL, alpha=0.90)
ax1.plot([-2, 2, 2, -2, -2], [-3, -3, 3, 3, -3], color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax1, (-3.2, 3.2), (-4.4, 4.4), xlabel="x", ylabel="y", xticks=(-2, 2), yticks=(-3, 3))
ax1.set_title(r"D1: $xy$-plane", fontsize=10, pad=8)

ax2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
ax2.fill([-2, 2, 2, -2], [-3, -3, 3, 3], color=ps.REGION_FILL, alpha=0.90)
ax2.plot([-2, 2, 2, -2, -2], [-3, -3, 3, 3, -3], color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax2, (-3.2, 3.2), (-4.4, 4.4), xlabel="x", ylabel="z", xticks=(-2, 2), yticks=(-3, 3))
ax2.set_title(r"D2: $xz$-plane", fontsize=10, pad=8)

ax3 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
disk = np.linspace(0.0, 2.0 * np.pi, 400)
ax3.fill(3.0 * np.cos(disk), 3.0 * np.sin(disk), color=ps.REGION_FILL, alpha=0.90)
ax3.plot(3.0 * np.cos(disk), 3.0 * np.sin(disk), color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax3, (-4.2, 4.2), (-4.2, 4.2), xlabel="y", ylabel="z", xticks=(-3, 3), yticks=(-3, 3))
ax3.set_title(r"D3: $yz$-plane", fontsize=10, pad=8)

out = here / "part1_figure1.png"
ps.save(fig, str(out))
(here / "part1_figure1.b64.txt").write_text(base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
