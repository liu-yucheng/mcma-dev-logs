"""Draw the two-panel figure for the solid E.

Left panel: the quarter-disk projection D of E on the yz-plane in orange.
Right panel: the 3D solid with tan planar faces (x = 0, y = 3x, z = 0), the
blue-violet cylinder wall y^2 + z^2 = 9, the orange projected outline with
dashed rays parallel to x, and the decisive vertices (1, 3, 0) and (0, 0, 3).
"""

import sys

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np
import plot_style as ps

ps.style()

fig = plt.figure(figsize=(6.6, 3.3))
ax2 = fig.add_axes([0.02, 0.13, 0.30, 0.74])
ax3 = fig.add_axes([0.38, 0.00, 0.62, 1.00], projection="3d")
ax3.set_axis_off()
ax3.computed_zorder = False

# --------------------------------------------------------------------------
# Left panel: projection D on the yz-plane (y horizontal, z vertical).
# --------------------------------------------------------------------------
grid_y = np.linspace(0.0, 3.0, 200)
ps.region_2d(ax2, grid_y, np.zeros_like(grid_y), np.sqrt(9.0 - grid_y**2))
ps.axes_2d(ax2, (-0.55, 3.95), (-0.55, 3.95), xlabel="y", ylabel="z",
           xticks=(3,), yticks=(3,))
ax2.text(0.95, 1.10, "$D$", color=ps.CURVE_ORANGE, fontsize=11,
         style="italic", ha="center", va="center")
ps.region_label(ax2, 2.02, 2.52, "$y^2+z^2=9$")

# --------------------------------------------------------------------------
# Right panel: the solid E.
# --------------------------------------------------------------------------
# Cylinder wall y^2 + z^2 = 9 for 0 <= x <= y/3, parametrized by (u, y) with
# x = u * y / 3 so the grid stays rectangular.
u_grid, y_grid = np.meshgrid(np.linspace(0.0, 1.0, 31),
                             np.linspace(0.0, 3.0, 46))
x_wall = u_grid * y_grid / 3.0
y_wall = y_grid
z_wall = np.sqrt(9.0 - y_grid**2)
ps.surface(ax3, x_wall, y_wall, z_wall, alpha=0.56, stride=2, zorder=3)

# Face x = 0: the quarter disk, parametrized by (y, v) with z = v*sqrt(9-y^2).
y_face, v_face = np.meshgrid(np.linspace(0.0, 3.0, 40),
                             np.linspace(0.0, 1.0, 20))
x_back = np.zeros_like(y_face)
z_back = v_face * np.sqrt(9.0 - y_face**2)
ps.surface(ax3, x_back, y_face, z_back, face=ps.PLANE_FACE, alpha=0.46,
           wire=ps.PLANE_EDGE, linewidth=0.5, stride=2, zorder=2)

# Face y = 3x: the slanted wall, same (y, v) parametrization with x = y/3.
x_slant = y_face / 3.0
z_slant = v_face * np.sqrt(9.0 - y_face**2)
ps.surface(ax3, x_slant, y_face, z_slant, face=ps.PLANE_FACE, alpha=0.46,
           wire=ps.PLANE_EDGE, linewidth=0.5, stride=2, zorder=2)

# Face z = 0: the floor triangle with vertices (0,0,0), (1,3,0), (0,3,0).
ps.plane(ax3, [(0.0, 0.0, 0.0), (1.0, 3.0, 0.0), (0.0, 3.0, 0.0)],
         alpha=0.46, zorder=2)

# Projected outline on x = 0 (the rim of the back face): quarter arc, the
# y-axis segment, and the z-axis segment, in orange.
arc_t = np.linspace(0.0, np.pi / 2, 120)
arc_y, arc_z = 3.0 * np.sin(arc_t), 3.0 * np.cos(arc_t)
ps.curve(ax3, np.zeros_like(arc_y), arc_y, arc_z, color=ps.REGION_EDGE,
         linewidth=1.6, zorder=5)
ps.curve(ax3, np.zeros(2), np.array([0.0, 3.0]), np.zeros(2),
         color=ps.REGION_EDGE, linewidth=1.4, zorder=5)
ps.curve(ax3, np.zeros(2), np.zeros(2), np.array([0.0, 3.0]),
         color=ps.REGION_EDGE, linewidth=1.4, zorder=5)

# Dashed rays parallel to the x-axis from characteristic points to x = 0.
ray_points = [(0.45, 1.6, 0.0), (2.0 / 3.0, 2.0, 2.0), (0.25, 0.75, 2.0)]
ray_ends = ps.projection_rays(ax3, ray_points, axis=0, plane_value=0.0,
                              zorder=4)

# Boundary edges of the wall: cylinder ^ (y = 3x) and cylinder ^ (z = 0).
wall_top_y = np.linspace(0.0, 3.0, 120)
ps.curve(ax3, wall_top_y / 3.0, wall_top_y, np.sqrt(9.0 - wall_top_y**2),
         color="#3a44c8", linewidth=1.8, zorder=7)
ps.curve(ax3, np.array([0.0, 1.0]), np.array([3.0, 3.0]), np.zeros(2),
         color="#3a44c8", linewidth=1.6, zorder=7)
# Straight plane-to-plane edge y = 3x on the floor.
ps.curve(ax3, np.linspace(0.0, 1.0, 60), 3.0 * np.linspace(0.0, 1.0, 60),
         np.zeros(60), color="#707a8a", linewidth=1.1, zorder=6)

# Decisive vertices.
ps.point(ax3, 1.0, 3.0, 0.0, text="$(1,\\ 3,\\ 0)$", dx=6, dy=-11)
ps.point(ax3, 0.0, 0.0, 3.0, text="$(0,\\ 0,\\ 3)$", dx=-2, dy=9)

# Short equation labels where they resolve ambiguity.
ps.label_3d(ax3, 0.55, 3.05, 1.55, "$y^2+z^2=9$", dx=8, dy=0, fontsize=9.5,
            color="#3a44c8")
ps.label_3d(ax3, 0.50, 1.50, 1.40, "$y=3x$", dx=13, dy=-6, fontsize=9.5,
            color="#5a4632")
ax3.text2D(0.02, 0.03, "project along $x$ onto the $yz$-plane",
           transform=ax3.transAxes, fontsize=8.5, color="#555555",
           ha="left", va="bottom")

ps.fit_3d(
    ax3,
    [(x_wall, y_wall, z_wall), (x_back, y_face, z_back),
     (x_slant, y_face, z_slant),
     ([0.0, 1.0, 0.0], [0.0, 3.0, 3.0], [0.0, 0.0, 0.0]),
     ([0.0], [0.0], [3.0]),
     ([p[0] for p in ray_points], [p[1] for p in ray_points],
      [p[2] for p in ray_points])],
    margin=0.10,
)
ax3.view_init(elev=22, azim=30)
ps.axes_3d(ax3, signed=False)

# Quality check 1: every highlighted curve lies on its surface.
assert np.max(np.abs(arc_y**2 + arc_z**2 - 9.0)) < 1e-12
assert np.max(np.abs(wall_top_y**2 + (9.0 - wall_top_y**2) - 9.0)) < 1e-12
assert np.max(np.abs(3.0 * (wall_top_y / 3.0) - wall_top_y)) < 1e-12
for start, end in zip(ray_points, ray_ends):
    assert abs(end[0]) < 1e-12 and end[1] == start[1] and end[2] == start[2]
    assert start[1] ** 2 + start[2] ** 2 <= 9.0 + 1e-12
print("figure quality assertions passed")

ps.save(fig, "attempt/part1_figure1.png")
print("saved attempt/part1_figure1.png")

import base64
from pathlib import Path

png = Path("attempt/part1_figure1.png").read_bytes()
Path("attempt/part1_figure1.b64.txt").write_text(base64.b64encode(png).decode("ascii"),
                                                 encoding="ascii")
print("saved attempt/part1_figure1.b64.txt")
