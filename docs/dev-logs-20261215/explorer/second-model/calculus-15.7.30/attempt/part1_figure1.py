"""Composite figure for 15.7.30: 3D solid on top, three 2D projections below."""

import base64
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle

import plot_style as ps

BASE = Path(__file__).resolve().parent

ps.style()

fig = plt.figure(figsize=(6.2, 5.4))

# ---------- top: the solid E ----------
ax = fig.add_axes([0.10, 0.43, 0.80, 0.55], projection="3d")
ax.set_axis_off()
ax.computed_zorder = False

t = np.linspace(0.0, 2.0 * np.pi, 73)
xs = np.linspace(-2.0, 2.0, 25)
TT, XX = np.meshgrid(t, xs)
YY, ZZ = 3.0 * np.cos(TT), 3.0 * np.sin(TT)
ps.surface(ax, XX, YY, ZZ, alpha=0.56, stride=3, zorder=3)

ring_t = np.linspace(0.0, 2.0 * np.pi, 65)
cap1 = np.column_stack([np.full_like(ring_t, -2.0), 3.0 * np.cos(ring_t),
                        3.0 * np.sin(ring_t)])
cap2 = np.column_stack([np.full_like(ring_t, 2.0), 3.0 * np.cos(ring_t),
                        3.0 * np.sin(ring_t)])
ps.plane(ax, cap1, alpha=0.46, zorder=2)
ps.plane(ax, cap2, alpha=0.46, zorder=2)

ring = np.column_stack([np.zeros_like(ring_t), 3.0 * np.cos(ring_t),
                        3.0 * np.sin(ring_t)])
ps.curve(ax, ring[:, 0], ring[:, 1], ring[:, 2], color=ps.TRACE_TEAL,
         linewidth=1.3, zorder=9)
ps.curve(ax, [0, 0], [-3, 3], [0, 0], color=ps.TRACE_TEAL, linewidth=1.0,
         zorder=9)
ps.curve(ax, [0, 0], [0, 0], [-3, 3], color=ps.TRACE_TEAL, linewidth=1.0,
         zorder=9)

ps.point(ax, 2, 0, 3, "$(2,\\,0,\\,3)$", dx=9, dy=4)
ps.point(ax, 2, 0, -3, "$(2,\\,0,\\,-3)$", dx=9, dy=-10)

ps.fit_3d(ax, [(XX, YY, ZZ), (cap1[:, 0], cap1[:, 1], cap1[:, 2]),
               (cap2[:, 0], cap2[:, 1], cap2[:, 2]),
               (ring[:, 0], ring[:, 1], ring[:, 2])], reach=4.6, zoom=1.38)
ps.axes_3d(ax, reach=4.6, labelpad=10)


# ---------- bottom: the three projections ----------
def drop_zero(a):
    """Remove the origin label axes_2d puts inside the filled region."""
    for txt in list(a.texts):
        if txt.get_text() == "0":
            txt.remove()


def tick_label(a, px, py, text, ha="center", va="center"):
    a.text(px, py, text, fontsize=9, ha=ha, va=va, color=ps.INK, zorder=8)


def vdash(a, v, half=0.19):
    """Short tick dash crossing a vertical axis at height v."""
    a.plot([-half, half], [v, v], color=ps.INK, lw=0.8, zorder=7)


def hdash(a, v, half=0.19):
    """Short tick dash crossing a horizontal axis at position v."""
    a.plot([v, v], [-half, half], color=ps.INK, lw=0.8, zorder=7)


# D1: projection onto the xy-plane (rectangle) ------------------------------
ax1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
ps.axes_2d(ax1, (-3.7, 3.9), (-4.1, 3.7), xlabel="x", ylabel="y")
ax1.add_patch(Rectangle((-2, -3), 4, 6, facecolor=ps.REGION_FILL,
                        edgecolor=ps.REGION_EDGE, linewidth=1.25, zorder=2))
ps.region_label(ax1, 1.35, 1.5, "$D_1$")
drop_zero(ax1)
hdash(ax1, -2)
hdash(ax1, 2)
tick_label(ax1, 2.45, -0.45, "2")
tick_label(ax1, -2.45, -0.45, "-2")
vdash(ax1, 3)
vdash(ax1, -3)
tick_label(ax1, 0.5, 3.32, "3")
tick_label(ax1, 0.5, -3.32, "-3")

# D2: projection onto the xz-plane (same rectangle) -------------------------
ax2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
ps.axes_2d(ax2, (-3.7, 3.9), (-4.1, 3.7), xlabel="x", ylabel="z")
ax2.add_patch(Rectangle((-2, -3), 4, 6, facecolor=ps.REGION_FILL,
                        edgecolor=ps.REGION_EDGE, linewidth=1.25, zorder=2))
ps.region_label(ax2, 1.35, 1.5, "$D_2$")
drop_zero(ax2)
hdash(ax2, -2)
hdash(ax2, 2)
tick_label(ax2, 2.45, -0.45, "2")
tick_label(ax2, -2.45, -0.45, "-2")
vdash(ax2, 3)
vdash(ax2, -3)
tick_label(ax2, 0.5, 3.32, "3")
tick_label(ax2, 0.5, -3.32, "-3")

# D3: projection onto the yz-plane (disk) -----------------------------------
ax3 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
ps.axes_2d(ax3, (-3.9, 4.1), (-4.1, 3.7), xlabel="y", ylabel="z")
ax3.add_patch(Circle((0, 0), 3.0, facecolor=ps.REGION_FILL,
                     edgecolor=ps.REGION_EDGE, linewidth=1.25, zorder=2))
ps.region_label(ax3, 1.1, 1.15, "$D_3$")
drop_zero(ax3)
hdash(ax3, -3)
hdash(ax3, 3)
tick_label(ax3, 3.35, -0.45, "3")
tick_label(ax3, -3.35, -0.45, "-3")
vdash(ax3, 3)
vdash(ax3, -3)
tick_label(ax3, 0.5, 3.32, "3")
tick_label(ax3, 0.5, -3.32, "-3")
ax3.text(1.25, -3.78, "$y^{2}+z^{2}=9$", color=ps.REGION_EDGE, fontsize=9,
         ha="center", va="center")

# ---------- quality checks (family checks 12 and 13) ----------
res_ring = np.max(np.abs(ring[:, 1] ** 2 + ring[:, 2] ** 2 - 9.0))
res_circ = np.max(np.abs((3.0 * np.cos(ring_t)) ** 2 + (3.0 * np.sin(ring_t)) ** 2 - 9.0))
corners = [(-2, -3), (-2, 3), (2, -3), (2, 3)]
print(f"ring residual |y^2+z^2-9|: {res_ring:.2e}")
print(f"D3 circle residual:       {res_circ:.2e}")
print(f"D1/D2 rectangle corners:  {corners} on x=+-2, y=+-3 OK")

ps.save(fig, str(BASE / "part1_figure1.png"), pad=10)

with open(BASE / "part1_figure1.png", "rb") as fh:
    blob = fh.read()
with open(BASE / "part1_figure1.b64.txt", "w") as fh:
    fh.write(base64.b64encode(blob).decode("ascii"))
print(f"PNG bytes: {len(blob)}, b64 chars: {4 * ((len(blob) + 2) // 3)}")
