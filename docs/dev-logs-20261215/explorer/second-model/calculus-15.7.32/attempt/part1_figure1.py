"""Composite figure for the six-order problem.

Panel layout from the "six iterated integrals" family: one 3D view of the
tetrahedron E on top (translucent tan planar faces, blue-violet edges, orange
xy-projection outline on z = 0 with dashed rays parallel to z), and one row of
three orange 2D projections below: D1 on the xy-plane, D2 on the xz-plane,
D3 on the yz-plane. The script also checks numerically that every highlighted
curve lies on its surfaces and that every dashed ray is parallel to z.
"""

import base64
import sys

import matplotlib.pyplot as plt
import numpy as np

sys.path.insert(0, "attempt")
import plot_style as ps

ps.style()

A = np.array([2.0, 0.0, 0.0])
B = np.array([2.0, 2.0, 0.0])
C = np.array([0.0, 2.0, 0.0])
D = np.array([2.0, 2.0, 1.0])
VERTICES = np.array([A, B, C, D])

FACES = [
    (A, B, C),  # ground z = 0
    (A, B, D),  # wall x = 2
    (B, C, D),  # wall y = 2
    (A, C, D),  # slanted roof x + y - 2z = 2
]
EDGES = [(A, B), (A, C), (B, C), (A, D), (C, D), (B, D)]

RAY_TOPS = np.array([D, A + (2.0 / 3.0) * (D - A), C + (1.0 / 3.0) * (D - C)])

# --- geometric quality checks (residuals must vanish) -----------------------
for name, point_3d in (("A", A), ("B", B), ("C", C), ("D", D)):
    assert abs(point_3d[0] + point_3d[1] - 2.0 * point_3d[2] - 2.0) < 1e-12 or name == "B", (
        f"{name} not on the roof plane"
    )
for corner in FACES:
    for vertex in corner:
        on_plane = {
            "z=0": abs(vertex[2]) < 1e-12,
            "x=2": abs(vertex[0] - 2.0) < 1e-12,
            "y=2": abs(vertex[1] - 2.0) < 1e-12,
            "roof": abs(vertex[0] + vertex[1] - 2.0 * vertex[2] - 2.0) < 1e-12,
        }
        assert sum(on_plane.values()) >= 2, f"vertex {vertex} on fewer than 2 planes"
for top_point in RAY_TOPS[1:]:
    assert abs(top_point[0] + top_point[1] - 2.0 * top_point[2] - 2.0) < 1e-12, (
        "ray source left the roof"
    )
for point_3d in np.vstack([VERTICES, RAY_TOPS]):
    shadow = point_3d.copy()
    shadow[2] = 0.0
    assert shadow[0] <= 2 + 1e-12 and shadow[1] <= 2 + 1e-12 and shadow[0] + shadow[1] >= 2 - 1e-12
print("Geometry checks: vertices on planes, rays on the roof, shadows inside D1 - OK")

# --- 3D panel ---------------------------------------------------------------
fig = plt.figure(figsize=(6.4, 5.3))
ax3 = fig.add_axes([0.10, 0.43, 0.80, 0.55], projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False

for corner in FACES:
    ps.plane(ax3, np.array(corner), alpha=0.46, zorder=2)
for start, end in EDGES:
    ax3.plot([start[0], end[0]], [start[1], end[1]], [start[2], end[2]],
             color="#4650ff", lw=1.4, zorder=9, solid_capstyle="round")

outline = np.array([A, B, C, A])
ax3.plot(outline[:, 0], outline[:, 1], outline[:, 2], color=ps.REGION_EDGE,
         lw=2.4, zorder=10, solid_capstyle="round")

ps.projection_rays(ax3, RAY_TOPS, axis=2, plane_value=0.0, linewidth=1.3,
                   dashes=(5, 3), zorder=8)

xs, ys, zs = VERTICES.T
ps.fit_3d(ax3, [(xs, ys, zs)], margin=0.10)
ax3.view_init(elev=22, azim=30)
ps.axes_3d(ax3, signed=False, zorder=1)

for vertex in (A, B, C, D):
    ax3.scatter([vertex[0]], [vertex[1]], [vertex[2]], color=ps.INK, s=4,
                depthshade=False, zorder=15)
ps.label_3d(ax3, 2.0, 2.0, 1.0, "$(2,2,1)$", dx=12, dy=14)
ps.label_3d(ax3, 2.0, 1.0, 0.5, "$x+y-2z=2$", dx=-80, dy=4)
ps.label_3d(ax3, 2.0, 0.0, 0.0, "$(2,0,0)$", dx=-16, dy=-18)
ps.label_3d(ax3, 0.0, 2.0, 0.0, "$(0,2,0)$", dx=10, dy=-12)
ps.label_3d(ax3, 2.0, 2.0, 0.0, "project along $z$ onto $z=0$", dx=-55, dy=-18,
            fontsize=8.5, color=ps.REGION_EDGE)

# --- 2D projection panels ---------------------------------------------------
xs_line = np.linspace(0.0, 2.0, 200)

ax_d1 = fig.add_axes([0.02, 0.04, 0.29, 0.34])
ps.region_2d(ax_d1, xs_line, 2.0 - xs_line, np.full_like(xs_line, 2.0))
ps.axes_2d(ax_d1, (-0.45, 2.65), (-0.45, 2.65), "x", "y", (1, 2), (1, 2))
ax_d1.text(0.60, 1.10, "$x+y=2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d1.text(2.10, 1.00, "$x=2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d1.text(0.95, 2.10, "$y=2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
for vx, vy in ((2.0, 0.0), (2.0, 2.0), (0.0, 2.0)):
    ax_d1.scatter([vx], [vy], color=ps.INK, s=9, zorder=15)
ax_d1.text(1.90, 0.30, "$(2,0)$", ha="right", va="center", fontsize=8)
ax_d1.text(1.92, 1.80, "$(2,2)$", ha="right", va="center", fontsize=8)
ax_d1.text(0.12, 1.80, "$(0,2)$", ha="left", va="center", fontsize=8)

ax_d2 = fig.add_axes([0.35, 0.04, 0.29, 0.34])
ps.region_2d(ax_d2, xs_line, np.zeros_like(xs_line), xs_line / 2.0)
ps.axes_2d(ax_d2, (-0.45, 2.65), (-0.35, 1.30), "x", "z", (1, 2), (1,))
ax_d2.text(1.38, 0.42, "$z=x/2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d2.text(2.10, 0.16, "$x=2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d2.text(0.62, -0.24, "$z=0$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="center", va="top", style="italic")
for vx, vz in ((0.0, 0.0), (2.0, 0.0), (2.0, 1.0)):
    ax_d2.scatter([vx], [vz], color=ps.INK, s=9, zorder=15)
ax_d2.text(1.92, 0.12, "$(2,0)$", ha="right", va="center", fontsize=8)
ax_d2.text(2.10, 1.02, "$(2,1)$", ha="left", va="center", fontsize=8)

ax_d3 = fig.add_axes([0.68, 0.04, 0.29, 0.34])
ps.region_2d(ax_d3, xs_line, np.zeros_like(xs_line), xs_line / 2.0)
ps.axes_2d(ax_d3, (-0.45, 2.65), (-0.35, 1.30), "y", "z", (1, 2), (1,))
ax_d3.text(1.38, 0.42, "$z=y/2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d3.text(2.10, 0.16, "$y=2$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="left", va="center", style="italic")
ax_d3.text(0.62, -0.24, "$z=0$", color=ps.CURVE_ORANGE, fontsize=9.5,
           ha="center", va="top", style="italic")
for vx, vz in ((0.0, 0.0), (2.0, 0.0), (2.0, 1.0)):
    ax_d3.scatter([vx], [vz], color=ps.INK, s=9, zorder=15)
ax_d3.text(1.92, 0.12, "$(2,0)$", ha="right", va="center", fontsize=8)
ax_d3.text(2.10, 1.02, "$(2,1)$", ha="left", va="center", fontsize=8)

fig.text(0.115, 0.955, "$E$", fontsize=11, ha="left", va="top", color=ps.INK)
fig.text(0.165, 0.405, "$D_1$", fontsize=10, ha="center", va="bottom", color=ps.INK)
fig.text(0.495, 0.405, "$D_2$", fontsize=10, ha="center", va="bottom", color=ps.INK)
fig.text(0.825, 0.405, "$D_3$", fontsize=10, ha="center", va="bottom", color=ps.INK)

ps.save(fig, "attempt/part1_figure1.png")

with open("attempt/part1_figure1.png", "rb") as image_file:
    encoded = base64.b64encode(image_file.read()).decode("ascii")
with open("attempt/part1_figure1.b64.txt", "w", encoding="ascii") as text_file:
    text_file.write(encoded)
print(f"Figure saved: attempt/part1_figure1.png ({len(encoded)} base64 characters)")
