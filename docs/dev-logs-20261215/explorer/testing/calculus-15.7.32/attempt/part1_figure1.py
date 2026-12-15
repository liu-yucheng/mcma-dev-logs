"""Draw the tetrahedron and its three coordinate-plane projections."""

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
ax = fig.add_axes([0.12, 0.42, 0.76, 0.56], projection="3d")
ax.set_axis_off()
ax.computed_zorder = False

A = np.array([2.0, 0.0, 0.0])
B = np.array([0.0, 2.0, 0.0])
C = np.array([2.0, 2.0, 0.0])
D = np.array([2.0, 2.0, 1.0])
for face in ([A, B, C], [A, B, D], [B, C, D], [A, C, D]):
    ps.plane(ax, face, alpha=0.32)
for first, second in ((A, B), (B, C), (C, A), (A, D), (B, D), (C, D)):
    ax.plot([first[0], second[0]], [first[1], second[1]], [first[2], second[2]],
            color="#4b55d6", lw=1.3, zorder=7)
for vertex in (A, B, C, D):
    ax.scatter([vertex[0]], [vertex[1]], [vertex[2]], color="#111111", s=12, depthshade=False)
ps.fit_3d(ax, [(np.array([A[0], B[0], C[0], D[0]]),
                np.array([A[1], B[1], C[1], D[1]]),
                np.array([A[2], B[2], C[2], D[2]]))], margin=0.14, zoom=1.28)
ax.view_init(elev=24, azim=34)
ps.axes_3d(ax, signed=False)

ax1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
ax1.fill([0.0, 2.0, 2.0], [2.0, 0.0, 2.0], color=ps.REGION_FILL, alpha=0.90)
ax1.plot([0.0, 2.0, 2.0, 0.0], [2.0, 0.0, 2.0, 2.0], color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax1, (-0.3, 3.0), (-0.3, 3.0), xlabel="x", ylabel="y", xticks=(1, 2), yticks=(1, 2))
ax1.set_title(r"D1: $xy$-plane", fontsize=10, pad=8)

ax2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
ax2.fill([0.0, 2.0, 2.0], [0.0, 0.0, 1.0], color=ps.REGION_FILL, alpha=0.90)
ax2.plot([0.0, 2.0, 2.0, 0.0], [0.0, 0.0, 1.0, 0.0], color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax2, (-0.3, 2.9), (-0.3, 1.7), xlabel="x", ylabel="z", xticks=(1, 2), yticks=(1,))
ax2.set_title(r"D2: $xz$-plane", fontsize=10, pad=8)

ax3 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
ax3.fill([0.0, 2.0, 2.0], [0.0, 0.0, 1.0], color=ps.REGION_FILL, alpha=0.90)
ax3.plot([0.0, 2.0, 2.0, 0.0], [0.0, 0.0, 1.0, 0.0], color=ps.REGION_EDGE, lw=1.3)
ps.axes_2d(ax3, (-0.3, 2.9), (-0.3, 1.7), xlabel="y", ylabel="z", xticks=(1, 2), yticks=(1,))
ax3.set_title(r"D3: $yz$-plane", fontsize=10, pad=8)

out = here / "part1_figure1.png"
ps.save(fig, str(out))
(here / "part1_figure1.b64.txt").write_text(base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
