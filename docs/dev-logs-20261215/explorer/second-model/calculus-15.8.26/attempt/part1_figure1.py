"""Figure 1 for calculus-15.8.26, part (a): the projection and the solid.

Left panel: the projection disk D, r = a cos(theta), drawn in orange in the
xy-plane. Right panel: the solid itself with the blue-violet spherical caps,
the teal cylinder wall, the orange equatorial rim, and dashed projection rays
from the wall down to the z = 0 plane. Everything is drawn with a = 1; all
lengths scale with a. The figure answers: what does the solid look like, and
how does its projection produce the disk D?
"""

import base64
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

import plot_style as ps

HERE = Path(__file__).resolve().parent

# ---------------------------------------------------------------- geometry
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

RING_T = np.linspace(-np.pi / 2, np.pi / 2, 361)
RING_X = np.cos(RING_T) ** 2
RING_Y = np.sin(RING_T) * np.cos(RING_T)
RING_Z = np.zeros_like(RING_X)

RAY_T = np.array([-1.05, -0.35, 0.35, 1.05])
RAY_PTS = np.column_stack([np.cos(RAY_T) ** 2,
                           np.sin(RAY_T) * np.cos(RAY_T),
                           np.abs(np.sin(RAY_T))])

# ------------------------------------------------------------------ figure
ps.style()
fig = plt.figure(figsize=(6.5, 3.3))

# Left panel: the projection disk D in the xy-plane.
ax2 = fig.add_axes((0.02, 0.13, 0.30, 0.74))
xs = np.linspace(0.0, 1.0, 241)
ps.region_2d(ax2, xs, -np.sqrt(xs - xs ** 2), np.sqrt(xs - xs ** 2))
ps.axes_2d(ax2, (-0.40, 1.40), (-0.80, 0.80), xlabel="x", ylabel="y",
           xticks=(1.0,), yticks=(-0.5, 0.5))
ps.region_label(ax2, 0.78, 0.62, "$r = a\\cos\\theta$")
ps.region_label(ax2, 0.44, 0.00, "$D$", color=ps.INK, ha="center")
ax2.plot([1.0], [0.0], marker="o", ms=3.5, color=ps.INK, zorder=9)
ax2.annotate("$a$", xy=(1.0, 0.0), xytext=(7, -11), textcoords="offset points",
             fontsize=9.5, color=ps.INK, ha="left", va="center")

# Right panel: the solid, built in painter order.
ax3 = fig.add_axes((0.38, 0.00, 0.62, 1.00), projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False

ps.fit_3d(ax3,
          [(WALL_X, WALL_Y, WALL_Z), (CAP_XY[0], CAP_XY[1], CAP_TOP_Z),
           (CAP_XY[0], CAP_XY[1], CAP_BOT_Z), (RING_X, RING_Y, RING_Z),
           (RAY_PTS[:, 0], RAY_PTS[:, 1], RAY_PTS[:, 2]),
           (1.18, 0, 0), (-1.18, 0, 0), (0, 1.30, 0), (0, -1.30, 0),
           (0, 0, 1.16), (0, 0, -1.16)],
          margin=0.08, zoom=1.38)
ax3.view_init(elev=20, azim=30)

ps.axes_3d(ax3, reach=(1.18, 1.30, 1.16), signed=True, zorder=1)
ps.surface(ax3, CAP_XY[0], CAP_XY[1], CAP_BOT_Z, alpha=0.56, stride=3,
           zorder=2)
ps.projection_rays(ax3, RAY_PTS, axis=2, plane_value=0.0, color="#a3540e",
                   linewidth=1.1, dashes=(4, 3), mark=True, zorder=4)
ps.surface(ax3, WALL_X, WALL_Y, WALL_Z, face=ps.TRACE_TEAL,
           wire="#14514f", alpha=0.50, stride=3, zorder=3)
ps.surface(ax3, CAP_XY[0], CAP_XY[1], CAP_TOP_Z, alpha=0.56, stride=3,
           zorder=5)
ps.curve(ax3, RING_X, RING_Y, RING_Z, color=ps.CURVE_ORANGE, linewidth=1.6,
         zorder=6)
ps.point(ax3, 1.0, 0.0, 0.0, "$a$", dx=8, dy=-12)
ps.label_3d(ax3, 0.75, 0.35, 0.561, "$z=\\sqrt{a^2-r^2}$", dx=34, dy=16)
ps.label_3d(ax3, 0.917, 0.278, 0.0, "$r=a\\cos\\theta$", dx=36, dy=18)
fig.text(0.40, 0.02, "dashed rays: projection along $z$ onto the $xy$-plane",
         fontsize=8, color="#777777", ha="left", va="bottom")

# ------------------------------------------------------------------- output
out = HERE / "part1_figure1.png"
ps.save(fig, out)
(HERE / "part1_figure1.b64.txt").write_text(
    base64.b64encode(out.read_bytes()).decode("ascii") + "\n", encoding="ascii")
print(f"wrote {out.name} and {out.stem}.b64.txt")
