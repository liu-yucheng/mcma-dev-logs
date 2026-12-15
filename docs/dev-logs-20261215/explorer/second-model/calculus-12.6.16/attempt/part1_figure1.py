"""Trace sketch of the surface 4x^2 + 9y^2 + z = 0 (Exercise 12.6.16).

The figure answers one question: which traces does the surface have, and
how do the two coordinate-plane parabolas together with one horizontal
ellipse reveal a downward-opening elliptic paraboloid?

The surface is drawn as a pale elliptic-parameterization wireframe; the
highlighted traces are the red ellipse z = -1, the blue parabola in the
plane y = 0, and the teal parabola in the plane x = 0.
"""

import sys

sys.path.insert(0, "attempt")

import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps

ps.style()

# ------------------------------------------------------------------ grid
# Elliptic parameterization: x = (r/2) cos t, y = (r/3) sin t, z = -r^2.
# Rows are z levels from 0 down to -1.6 in steps of 0.05; columns are the
# meridian angle. The rim (last row) is the footprint ellipse 4x^2+9y^2=1.6.
z_levels = -0.05 * np.arange(33)
theta = np.linspace(0.0, 2.0 * np.pi, 61)
radius_grid, theta_grid = np.meshgrid(np.sqrt(-z_levels), theta, indexing="ij")
X = 0.5 * radius_grid * np.cos(theta_grid)
Y = radius_grid * np.sin(theta_grid) / 3.0
Z = -(radius_grid**2)

# ---------------------------------------------------------------- checks
# Quality check 1: every highlighted curve lies on the surface to machine
# precision, and every curve stays inside the drawn domain z >= -1.6.
phi = np.linspace(0.0, 2.0 * np.pi, 241)
curve_ellipse = (0.5 * np.cos(phi), np.sin(phi) / 3.0, np.full_like(phi, -1.0))
s = np.linspace(-np.sqrt(1.6) / 2.0, np.sqrt(1.6) / 2.0, 161)
curve_xz = (s, np.zeros_like(s), -4.0 * s**2)
t = np.linspace(-np.sqrt(1.6) / 3.0, np.sqrt(1.6) / 3.0, 161)
curve_yz = (np.zeros_like(t), t, -9.0 * t**2)
for curve in (curve_ellipse, curve_xz, curve_yz):
    residual = np.abs(4.0 * curve[0] ** 2 + 9.0 * curve[1] ** 2 + curve[2])
    assert residual.max() < 1e-12, "a highlighted trace misses the surface"
    assert curve[2].min() >= -1.6 - 1e-12, "a trace leaves the drawn domain"
# The z = -1 trace coincides with mesh row 20 (a drawn mesh ellipse).
assert abs(z_levels[20] + 1.0) < 1e-15
assert np.allclose(X[20, 0], 0.5) and np.allclose(Y[20, 15], 1.0 / 3.0)
print("Curve residual and domain checks passed.")

# ---------------------------------------------------------------- figure
fig, ax = ps.figure_3d((3.4, 3.1))
ps.wireframe(ax, X, Y, Z, stride=2)
ps.curve(ax, *curve_ellipse, color=ps.TRACE_RED, linewidth=2.0)
ps.curve(ax, *curve_xz, color=ps.TRACE_BLUE, linewidth=1.9)
ps.curve(ax, *curve_yz, color=ps.TRACE_TEAL, linewidth=1.9)
ps.point(ax, 0.0, 0.0, 0.0)  # the vertex, where the three traces meet

# Limits and aspect first, camera second, labels last.
ps.fit_3d(ax, [(X, Y, Z)], margin=0.12)
ax.view_init(elev=22, azim=30)


def axes_asymmetric(ax, ends, labelpad=12, fontsize=12, zorder=12):
    """Draw signed black axes through the origin with per-end positions.

    `ends` maps each axis name to its (tail, tip) data values. The
    arrowhead and the italic label sit at the tip end. The line style,
    arrow style, and label style follow plot_style.axes_3d; the per-end
    control is needed because the paraboloid vertex sits at the origin,
    so the +z tail is short while the -z reach passes the rim.
    """
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    unit = {"x": np.array([1.0, 0.0, 0.0]),
            "y": np.array([0.0, 1.0, 0.0]),
            "z": np.array([0.0, 0.0, 1.0])}
    for name, (tail, tip) in ends.items():
        tail_p = unit[name] * tail
        tip_p = unit[name] * tip
        tip2 = proj3d.proj_transform(*tip_p, ax.get_proj())[:2]
        ax.plot([tail_p[0], tip_p[0]], [tail_p[1], tip_p[1]],
                [tail_p[2], tip_p[2]], color=ps.INK, lw=0.9, zorder=zorder)
        vx, vy = tip2[0] - origin2[0], tip2[1] - origin2[1]
        norm = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=tip2, xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=zorder + 1)
        ax.annotate("$%s$" % name, xy=tip2,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=fontsize, color=ps.INK, zorder=zorder + 1)


def label_at(ax, x, y, z, text, dx, dy, ha="left", va="center", fontsize=9):
    """Place a small label at a projected 3D point with alignment control."""
    point2 = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    return ax.annotate(text, xy=point2, xytext=(dx, dy),
                       textcoords="offset points", ha=ha, va=va,
                       fontsize=fontsize, color=ps.INK, zorder=20)


# Signed axes: x and y symmetric, z with a short tail above the vertex and
# a tip below the rim (-1.72 < -1.6).
axes_asymmetric(ax, {"x": (-0.90, 0.90), "y": (-0.90, 0.90),
                     "z": (-1.72, 0.175)})

# Trace labels in open space beside each curve.
label_at(ax, 0.328, -0.252, -1.0, "$z=-1$", dx=-8, dy=-13, ha="right")
label_at(ax, 0.632, 0.0, -1.6, "$y=0$", dx=-6, dy=-13, ha="right")
label_at(ax, 0.0, 0.422, -1.6, "$x=0$", dx=9, dy=-11, ha="left")

ps.save(fig, "attempt/part1_figure1.png")
print("Saved attempt/part1_figure1.png")
