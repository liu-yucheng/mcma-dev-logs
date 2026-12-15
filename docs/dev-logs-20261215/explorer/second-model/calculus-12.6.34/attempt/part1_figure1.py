"""Figure 1 for Exercise 12.6.34: one composite PNG with four panels.

(a) Filled blue-violet sketch of the elliptic paraboloid with axes through the
    origin and the vertex (0, 2, 2) marked.
(b) The 2D family of horizontal traces in the yz-view, with the semiaxes of the
    outer ellipse marked.
(c) Pale wireframe with the parallel elliptical slices x = 1, 4, 9 highlighted.
(d) Pale wireframe with the two vertical generating parabolas z = 2 and y = 2
    and the axis ray, showing the opening direction.
"""

import os
import sys

import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import proj3d

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import plot_style as ps

OUT = os.path.join(HERE, "part1_figure1.png")


def check_curve(name, x, y, z, tol=1e-9):
    """Assert that the highlighted curve lies on 4y^2 + z^2 - x - 16y - 4z + 20 = 0."""
    residual = 4.0 * np.asarray(y) ** 2 + np.asarray(z) ** 2 - np.asarray(x) \
        - 16.0 * np.asarray(y) - 4.0 * np.asarray(z) + 20.0
    err = float(np.max(np.abs(residual)))
    print("%s: max |residual| = %.3e" % (name, err))
    assert err < tol


def arrow_3d(ax, p0, p1, color=ps.INK, lw=1.1, zorder=14):
    """Draw a straight 3D arrow from p0 to p1 through the current projection."""
    x0, y0, _ = proj3d.proj_transform(*p0, ax.get_proj())
    x1, y1, _ = proj3d.proj_transform(*p1, ax.get_proj())
    ax.annotate("", xy=(x1, y1), xytext=(x0, y0),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=lw,
                                mutation_scale=9, shrinkA=0, shrinkB=0),
                zorder=zorder)


ps.style()

# ------------------------------------------------------------------ geometry
t = np.linspace(0.0, 3.0, 75)          # x = t^2 in [0, 9]
theta = np.linspace(0.0, 2.0 * np.pi, 91)
T, TH = np.meshgrid(t, theta, indexing="ij")
X = T**2
Y = 2.0 + 0.5 * T * np.cos(TH)
Z = 2.0 + T * np.sin(TH)
check_curve("surface grid", X, Y, Z)

levels = [(1.0, ps.TRACE_RED), (4.0, ps.TRACE_BLUE), (9.0, ps.TRACE_TEAL)]
ellipses = []
for k, color in levels:
    te = np.linspace(0.0, 2.0 * np.pi, 220)
    xe = np.full_like(te, k)
    ye = 2.0 + 0.5 * np.sqrt(k) * np.cos(te)
    ze = 2.0 + np.sqrt(k) * np.sin(te)
    check_curve("trace x=%g" % k, xe, ye, ze)
    ellipses.append((xe, ye, ze, color))

y_par = np.linspace(0.5, 3.5, 180)      # section z = 2: x = 4 (y - 2)^2
xp = 4.0 * (y_par - 2.0) ** 2
zp = np.full_like(y_par, 2.0)
check_curve("section z=2", xp, y_par, zp)

z_par = np.linspace(-1.0, 5.0, 180)     # section y = 2: x = (z - 2)^2
xq = (z_par - 2.0) ** 2
yq = np.full_like(z_par, 2.0)
check_curve("section y=2", xq, yq, z_par)

# ------------------------------------------------------------------- figure
fig = plt.figure(figsize=(8.8, 7.6))
rects = [(0.03, 0.52, 0.45, 0.42), (0.53, 0.52, 0.44, 0.42),
         (0.03, 0.04, 0.45, 0.42), (0.53, 0.04, 0.44, 0.42)]
letters = [(0.03, 0.945, "(a)"), (0.53, 0.945, "(b)"),
           (0.03, 0.465, "(c)"), (0.53, 0.465, "(d)")]
for lx, ly, letter in letters:
    fig.text(lx, ly, letter, fontsize=13, color=ps.INK, ha="left", va="bottom")

# --- (a) filled sketch -------------------------------------------------------
ax_a = fig.add_axes(rects[0], projection="3d")
ax_a.set_axis_off()
ax_a.computed_zorder = False
ax_a.plot([0.0, 9.0], [2.0, 2.0], [2.0, 2.0], color="#777777",
          ls=(0, (4, 3)), lw=0.9, zorder=0)          # interior axis ray
ps.surface(ax_a, X, Y, Z, stride=4)
ps.fit_3d(ax_a, [(X, Y, Z)], margin=0.10)
ax_a.view_init(elev=24, azim=32)
ps.axes_3d(ax_a, names=("x", "y", "z"))
ps.point(ax_a, 0.0, 2.0, 2.0, text="$(0,\\ 2,\\ 2)$", dx=-8, dy=14)

# --- (b) horizontal trace family --------------------------------------------
ax_b = fig.add_axes(rects[1])
ps.axes_2d(ax_b, xlim=(-1.4, 5.4), ylim=(-2.3, 6.3), xlabel="y", ylabel="z",
           xticks=(2, 3.5), yticks=(-1, 2, 5))
for xe, ye, ze, color in ellipses:
    ax_b.plot(ye, ze, color=color, lw=1.8, zorder=5)
ax_b.plot([2.0, 3.5], [2.0, 2.0], color=ps.INK, lw=0.9, ls=(0, (4, 3)), zorder=4)
ax_b.plot([2.0, 2.0], [2.0, 5.0], color=ps.INK, lw=0.9, ls=(0, (4, 3)), zorder=4)
ax_b.scatter([2.0], [2.0], color=ps.INK, s=9, zorder=6)
ax_b.text(2.75, 1.84, r"$\sqrt{k}/2$", ha="center", va="top", fontsize=10.5,
          color=ps.INK)
ax_b.text(2.18, 3.5, r"$\sqrt{k}$", ha="left", va="center", fontsize=10.5,
          color=ps.INK)
ax_b.text(1.42, 2.78, r"$x=1$", ha="right", va="bottom", fontsize=10.5,
          color=ps.TRACE_RED)
ax_b.text(0.92, 3.85, r"$x=4$", ha="right", va="bottom", fontsize=10.5,
          color=ps.TRACE_BLUE)
ax_b.text(0.55, 5.12, r"$x=9$", ha="left", va="bottom", fontsize=10.5,
          color=ps.TRACE_TEAL)

# --- (c) parallel slices ------------------------------------------------------
ax_c = fig.add_axes(rects[2], projection="3d")
ax_c.set_axis_off()
ax_c.computed_zorder = False
ps.wireframe(ax_c, X, Y, Z, stride=3)
for xe, ye, ze, color in ellipses:
    ps.curve(ax_c, xe, ye, ze, color=color)
ps.fit_3d(ax_c, [(X, Y, Z)] + [(e[0], e[1], e[2]) for e in ellipses], margin=0.10)
ax_c.view_init(elev=24, azim=32)
ps.axes_3d(ax_c, names=("x", "y", "z"))
for (xe, ye, ze, color), text in zip(ellipses, ("$x=1$", "$x=4$", "$x=9$")):
    k = xe[0]
    ps.label_3d(ax_c, k, 2.0, 2.0 + np.sqrt(k), text, dx=-12, dy=10, color=color)

# --- (d) vertical sections and axis ------------------------------------------
ax_d = fig.add_axes(rects[3], projection="3d")
ax_d.set_axis_off()
ax_d.computed_zorder = False
ps.wireframe(ax_d, X, Y, Z, stride=3)
ax_d.plot([0.0, 9.0], [2.0, 2.0], [2.0, 2.0], color="#777777",
          ls=(0, (4, 3)), lw=0.9, zorder=4)
ps.curve(ax_d, xp, y_par, zp, color=ps.TRACE_RED)
ps.curve(ax_d, xq, yq, z_par, color=ps.TRACE_BLUE)
ps.fit_3d(ax_d, [(X, Y, Z), (xp, y_par, zp), (xq, yq, z_par)], margin=0.10)
ax_d.view_init(elev=24, azim=32)
ps.axes_3d(ax_d, names=("x", "y", "z"))
arrow_3d(ax_d, (9.0, 2.0, 2.0), (9.7, 2.0, 2.0))
ps.point(ax_d, 0.0, 2.0, 2.0, text="$(0,\\ 2,\\ 2)$", dx=-8, dy=14)
ps.label_3d(ax_d, 9.0, 3.5, 2.0, "$z=2$", dx=10, dy=-12, color=ps.TRACE_RED)
ps.label_3d(ax_d, 9.0, 2.0, 5.0, "$y=2$", dx=-46, dy=6, color=ps.TRACE_BLUE)

ps.save(fig, OUT, pad=12)
print("FIGURE 1 SAVED:", OUT)
