"""Figure 2 for calculus-15.8.26, part (b): four views of sphere + cylinder.

Panel (a): a boxed CAS-style rendering of the sphere and the cylinder together,
in the multi-hue opaque style of a computer algebra system. Panel (b): a
schematic translucent view that shows the solid inside, the Viviani rim in
red, and the decisive vertex (a, 0, 0). Panel (c): the meridian cross-section
y = 0, a half-disk bounded by the sphere arc x**2 + z**2 = a**2 and the
segment x = 0 where the cylinder wall pinches onto the z-axis. Panel (d): the
equatorial disk r = a with the projection disk r = a cos(theta) inside,
tangent at (a, 0). Everything is drawn with a = 1. The figure answers: what
does the pair sphere-plus-cylinder look like from the four standard views?
"""

import base64
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plot_style as ps

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- geometry
PHI, TH = np.meshgrid(np.linspace(0.0, np.pi, 91),
                      np.linspace(0.0, 2.0 * np.pi, 181))
SPH_X = np.sin(PHI) * np.cos(TH)
SPH_Y = np.sin(PHI) * np.sin(TH)
SPH_Z = np.cos(PHI)

T_WALL, S_WALL = np.meshgrid(np.linspace(-np.pi / 2, np.pi / 2, 181),
                             np.linspace(-1.0, 1.0, 91))
WALL_X = np.cos(T_WALL) ** 2
WALL_Y = np.sin(T_WALL) * np.cos(T_WALL)
WALL_Z = S_WALL * np.abs(np.sin(T_WALL))

THETA, U = np.meshgrid(np.linspace(-np.pi / 2, np.pi / 2, 181),
                       np.linspace(0.0, 1.0, 91))
R_CAP = U * np.cos(THETA)
CAP_XY = (U * np.cos(THETA) ** 2, U * np.sin(THETA) * np.cos(THETA))
CAP_TOP_Z = np.sqrt(np.maximum(0.0, 1.0 - R_CAP ** 2))
CAP_BOT_Z = -CAP_TOP_Z

LOOP_T = np.linspace(-np.pi / 2, np.pi / 2, 361)
LOOP_XY = (np.cos(LOOP_T) ** 2, np.sin(LOOP_T) * np.cos(LOOP_T))

# ------------------------------------------------------------------ figure
ps.style()
fig, ax_a = ps.figure_cas(figsize=(8.8, 7.6))
ax_a.set_position((0.02, 0.52, 0.47, 0.43))

# Panel (a): boxed CAS view; explicit painter order so that the translucent
# sphere, the cylinder wall, and the red Viviani loops all stay visible.
ax_a.computed_zorder = False
ps.cas_surface(ax_a, SPH_X, SPH_Y, SPH_Z)
ax_a.collections[-1].set_alpha(0.55)
ax_a.collections[-1].set_zorder(2)
ax_a.plot_surface(WALL_X, WALL_Y, WALL_Z, rstride=3, cstride=3,
                  color=ps.TRACE_TEAL, alpha=0.62, edgecolor="#14514f",
                  linewidth=0.30, shade=False, zorder=3)
ax_a.plot(LOOP_XY[0], LOOP_XY[1], np.abs(np.sin(LOOP_T)),
          color=ps.TRACE_RED, lw=1.8, zorder=9)
ax_a.plot(LOOP_XY[0], LOOP_XY[1], -np.abs(np.sin(LOOP_T)),
          color=ps.TRACE_RED, lw=1.8, zorder=9)
ax_a.set_xlim(-1.18, 1.18)
ax_a.set_ylim(-1.18, 1.18)
ax_a.set_zlim(-1.18, 1.18)
ax_a.set_xticks((-1, 0, 1))
ax_a.set_yticks((-1, 0, 1))
ax_a.set_zticks((-1, 0, 1))
ax_a.view_init(elev=20, azim=30)

# Panel (b): schematic translucent view, painter order by hand.
ax_b = fig.add_axes((0.53, 0.52, 0.45, 0.43), projection="3d")
ax_b.set_axis_off()
ax_b.computed_zorder = False
ps.fit_3d(ax_b,
          [(WALL_X, WALL_Y, WALL_Z), (CAP_XY[0], CAP_XY[1], CAP_TOP_Z),
           (CAP_XY[0], CAP_XY[1], CAP_BOT_Z),
           (LOOP_XY[0], LOOP_XY[1], np.abs(np.sin(LOOP_T))),
           (LOOP_XY[0], LOOP_XY[1], -np.abs(np.sin(LOOP_T))),
           (1.18, 0, 0), (-1.18, 0, 0), (0, 1.30, 0), (0, -1.30, 0),
           (0, 0, 1.16), (0, 0, -1.16)],
          margin=0.08, zoom=1.38)
ax_b.view_init(elev=20, azim=30)
ps.axes_3d(ax_b, reach=(1.18, 1.30, 1.16), signed=True, zorder=1)
ps.wireframe(ax_b, SPH_X, SPH_Y, SPH_Z, stride=5)
ps.surface(ax_b, CAP_XY[0], CAP_XY[1], CAP_BOT_Z, alpha=0.56, stride=3,
           zorder=2)
ps.surface(ax_b, WALL_X, WALL_Y, WALL_Z, face=ps.TRACE_TEAL,
           wire="#14514f", alpha=0.50, stride=3, zorder=3)
ps.surface(ax_b, CAP_XY[0], CAP_XY[1], CAP_TOP_Z, alpha=0.56, stride=3,
           zorder=4)
ps.curve(ax_b, LOOP_XY[0], LOOP_XY[1], np.abs(np.sin(LOOP_T)),
         color=ps.TRACE_RED, linewidth=1.8, zorder=9)
ps.curve(ax_b, LOOP_XY[0], LOOP_XY[1], -np.abs(np.sin(LOOP_T)),
         color=ps.TRACE_RED, linewidth=1.8, zorder=9)
ps.point(ax_b, 1.0, 0.0, 0.0, "$a$", dx=8, dy=-12)
ps.label_3d(ax_b, 0.917, 0.278, 0.0, "$r=a\\cos\\theta$", dx=36, dy=18)

# Panel (c): meridian section y = 0, the right half-disk.
ax_c = fig.add_axes((0.06, 0.04, 0.40, 0.42))
xs = np.linspace(0.0, 1.0, 241)
ax_c.fill_between(xs, -np.sqrt(xs - xs ** 2), np.sqrt(xs - xs ** 2),
                  facecolor=ps.REGION_FILL, edgecolor="none", zorder=2)
arc = np.linspace(-np.pi / 2, np.pi / 2, 241)
ax_c.plot(np.cos(arc), np.sin(arc), color=ps.SURFACE_FACE, lw=1.5, zorder=3)
ax_c.plot([0.0, 0.0], [-1.0, 1.0], color=ps.TRACE_TEAL, lw=2.2, zorder=4)
ps.axes_2d(ax_c, (-0.40, 1.40), (-1.40, 1.40), xlabel="x", ylabel="z",
           xticks=(1.0,), yticks=(-1.0, 1.0))
ax_c.text(0.50, 1.12, "$x^2+z^2=a^2$", color=ps.SURFACE_FACE, fontsize=10,
          ha="left", va="center")
ax_c.text(-0.10, 0.55, "$x=0$", color=ps.TRACE_TEAL, fontsize=10,
          ha="right", va="center")
ax_c.plot([1.0], [0.0], marker="o", ms=3.5, color=ps.INK, zorder=9)
ax_c.annotate("$a$", xy=(1.0, 0.0), xytext=(7, -11), textcoords="offset points",
              fontsize=9.5, color=ps.INK, ha="left", va="center")

# Panel (d): equatorial plane, the two tangent disks.
ax_d = fig.add_axes((0.56, 0.04, 0.40, 0.42))
big = np.linspace(0.0, 2.0 * np.pi, 361)
ax_d.fill(np.cos(big), np.sin(big), facecolor="#eef0fb",
          edgecolor=ps.SURFACE_FACE, linewidth=1.2, zorder=1)
ps.region_2d(ax_d, xs, -np.sqrt(xs - xs ** 2), np.sqrt(xs - xs ** 2))
ps.axes_2d(ax_d, (-1.42, 1.42), (-1.42, 1.42), xlabel="x", ylabel="y",
           xticks=(1.0,))
ax_d.text(-0.90, 0.86, "$r=a$", color=ps.SURFACE_FACE, fontsize=10,
          ha="right", va="center")
ps.region_label(ax_d, 0.50, 0.62, "$r=a\\cos\\theta$")
ax_d.plot([1.0], [0.0], marker="o", ms=3.5, color=ps.INK, zorder=9)
ax_d.annotate("$a$", xy=(1.0, 0.0), xytext=(7, -11), textcoords="offset points",
              fontsize=9.5, color=ps.INK, ha="left", va="center")

# Headings outside the plot areas.
fig.text(0.02, 0.958, "(a)", fontsize=11, color=ps.INK)
fig.text(0.53, 0.958, "(b)", fontsize=11, color=ps.INK)
fig.text(0.06, 0.468, "(c)", fontsize=11, color=ps.INK)
fig.text(0.56, 0.468, "(d)", fontsize=11, color=ps.INK)

# ------------------------------------------------------------------- output
out = HERE / "part2_figure2.png"
ps.save(fig, out)
(HERE / "part2_figure2.b64.txt").write_text(
    base64.b64encode(out.read_bytes()).decode("ascii") + "\n", encoding="ascii")
print(f"wrote {out.name} and {out.stem}.b64.txt")
