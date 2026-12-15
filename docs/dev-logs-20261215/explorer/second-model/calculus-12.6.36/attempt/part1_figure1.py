"""Draw the four-panel classification figure for Exercise 12.6.36.

Panel (a): the filled hyperboloid of one sheet with its waist circle and the
axial hyperbola in the plane ``z = -2``.
Panel (b): the 2D axial cross-section in the plane ``x = 1`` with asymptotes.
Panel (c): the pale wireframe with the three parallel circular sections.
Panel (d): the pale wireframe with both families of straight rulings.

Every highlighted curve satisfies the surface equation to machine precision;
the script asserts this before saving.
"""

import base64
import os
import sys

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import plot_style as ps  # noqa: E402

ps.style()

SQRT2 = float(np.sqrt(2.0))


def surface_residual(x, y, z):
    """Return |(x-1)^2 - (y-1)^2 + (z+2)^2 - 2| elementwise."""
    return np.abs((np.asarray(x) - 1.0) ** 2 - (np.asarray(y) - 1.0) ** 2
                  + (np.asarray(z) + 2.0) ** 2 - 2.0)


def make_surface_grid():
    """Return the (X, Y, Z) grid of the hyperboloid for y in [-2.6, 4.6]."""
    theta = np.linspace(0.0, 2.0 * np.pi, 90)
    y_values = np.linspace(-2.6, 4.6, 45)
    theta_grid, y_grid = np.meshgrid(theta, y_values)
    radius = np.sqrt(2.0 + (y_grid - 1.0) ** 2)
    x_grid = 1.0 + radius * np.cos(theta_grid)
    z_grid = -2.0 + radius * np.sin(theta_grid)
    return x_grid, y_grid, z_grid


def circle_points(y_value, count=240):
    """Return the circular section in the plane y = y_value."""
    angles = np.linspace(0.0, 2.0 * np.pi, count)
    radius = np.sqrt(2.0 + (y_value - 1.0) ** 2)
    return (1.0 + radius * np.cos(angles), np.full(count, y_value),
            -2.0 + radius * np.sin(angles))


def hyperbola_branch(sign, y_low, y_high, count=300):
    """Return one branch of the axial hyperbola in the plane z = -2."""
    y_values = np.linspace(y_low, y_high, count)
    x_values = 1.0 + sign * np.sqrt(2.0 + (y_values - 1.0) ** 2)
    return x_values, y_values, np.full(count, -2.0)


def ruling_points(family, theta_value, t_values):
    """Return one ruling of family A or B through the waist parameter theta."""
    root = np.sqrt(2.0)
    if family == "A":
        u = root * np.cos(theta_value) - t_values * np.sin(theta_value)
        v = root * np.sin(theta_value) + t_values * np.cos(theta_value)
    else:
        u = root * np.cos(theta_value) + t_values * np.sin(theta_value)
        v = root * np.sin(theta_value) - t_values * np.cos(theta_value)
    return 1.0 + u, 1.0 + t_values, -2.0 + v


def assert_clean(name, x, y, z, tolerance=1e-9):
    """Assert that a highlighted curve lies on the surface."""
    worst = float(surface_residual(x, y, z).max())
    assert worst < tolerance, (name, worst)


X_GRID, Y_GRID, Z_GRID = make_surface_grid()

# ---------------------------------------------------------------- checks ---
waist = circle_points(1.0)
slice_low = circle_points(-1.0)
slice_high = circle_points(3.0)
branch_right = hyperbola_branch(+1.0, -2.4, 4.4)
branch_left = hyperbola_branch(-1.0, -2.4, 4.4)
assert_clean("waist circle", *waist)
assert_clean("slice y=-1", *slice_low)
assert_clean("slice y=3", *slice_high)
assert_clean("axial branch x>1", *branch_right)
assert_clean("axial branch x<1", *branch_left)

rulings = []
for k in range(10):
    angle_a = np.deg2rad(36.0 * k)
    angle_b = np.deg2rad(18.0 + 36.0 * k)
    t_values = np.linspace(-2.4, 2.4, 80)
    rulings.append(("A", angle_a, ruling_points("A", angle_a, t_values)))
    rulings.append(("B", angle_b, ruling_points("B", angle_b, t_values)))
for family, angle, points in rulings:
    assert_clean(f"ruling {family} theta={np.rad2deg(angle):.0f}", *points)

# ----------------------------------------------------------------- panel b -
fig = plt.figure(figsize=(8.8, 7.6))

ax_b = fig.add_axes([0.53, 0.55, 0.42, 0.38])
y_section = np.linspace(-2.4, 4.4, 300)
z_upper = -2.0 + np.sqrt(2.0 + (y_section - 1.0) ** 2)
z_lower = -2.0 - np.sqrt(2.0 + (y_section - 1.0) ** 2)
ps.axes_2d(ax_b, xlim=(-2.8, 4.8), ylim=(-6.4, 2.4), xlabel="y", ylabel="z",
           xticks=(-2, 1, 4), yticks=(-5, -2, 1))
ax_b.plot([-2.2, 4.4], [-2.2 - 3.0, 4.4 - 3.0], color="#666666", lw=1.0,
          ls=(0, (5, 4)), zorder=4)
ax_b.plot([-2.2, 4.4], [2.2 - 1.0, -4.4 - 1.0], color="#666666", lw=1.0,
          ls=(0, (5, 4)), zorder=4)
ax_b.plot(y_section, z_upper, color=ps.REGION_EDGE, lw=1.7, zorder=6)
ax_b.plot(y_section, z_lower, color=ps.REGION_EDGE, lw=1.7, zorder=6)
ax_b.text(2.0, 1.95, r"$(z+2)^2-(y-1)^2=2$", fontsize=10.5, color=ps.INK)
ax_b.text(1.55, -6.05, "asymptotes  $z+2=\\pm(y-1)$", fontsize=9, color="#666666")
for z_vertex in (-2.0 + SQRT2, -2.0 - SQRT2):
    ax_b.plot([1.0], [z_vertex], marker="o", ms=4, color=ps.INK, zorder=9)
ax_b.text(1.12, -2.0 + SQRT2, r"$-2+\sqrt{2}$", fontsize=9.5, va="center")
ax_b.text(1.12, -2.0 - SQRT2, r"$-2-\sqrt{2}$", fontsize=9.5, va="center")
ax_b.plot([1.0], [-2.0], marker="o", ms=3.5, color="#555555", zorder=9)
ax_b.text(1.12, -2.0, "$C$", fontsize=9.5, va="center", color="#555555")


# ---------------------------------------------------------------- 3D panels -
def add_3d_axes(rect, elev, azim):
    """Create one clean 3D axes with the given camera angles."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    ax.view_init(elev=elev, azim=azim)
    return ax


AXES_REACH = (5.3, 5.3, 2.6)

ax_a = add_3d_axes([0.02, 0.53, 0.46, 0.42], elev=21, azim=31)
ps.fit_3d(ax_a, [(X_GRID, Y_GRID, Z_GRID)], margin=0.12, reach=4.3, zoom=1.32)
ps.surface(ax_a, X_GRID, Y_GRID, Z_GRID, alpha=0.56, stride=3)
ps.axes_3d(ax_a, reach=AXES_REACH, zorder=1)
ps.curve(ax_a, *waist, color=ps.TRACE_BLUE, linewidth=2.0)
ps.curve(ax_a, *branch_right, color=ps.TRACE_TEAL, linewidth=2.0)
ps.curve(ax_a, *branch_left, color=ps.TRACE_TEAL, linewidth=2.0)
vertex_right = (1.0 + SQRT2, 1.0, -2.0)
vertex_left = (1.0 - SQRT2, 1.0, -2.0)
vertex_top = (1.0, 1.0, -2.0 + SQRT2)
vertex_bottom = (1.0, 1.0, -2.0 - SQRT2)
for vx, vy, vz in (vertex_right, vertex_left, vertex_top, vertex_bottom):
    ps.point(ax_a, vx, vy, vz)
ps.point(ax_a, 1.0, 1.0, -2.0)
ps.label_3d(ax_a, *vertex_right, "$y=1$", dx=-60, dy=16)
ps.label_3d(ax_a, *vertex_right, r"$1{+}\sqrt{2}$", dx=-60, dy=-16)
ps.label_3d(ax_a, *vertex_top, r"$-2{+}\sqrt{2}$", dx=10, dy=4)
ps.label_3d(ax_a, *vertex_bottom, r"$-2{-}\sqrt{2}$", dx=10, dy=-12)
ps.label_3d(ax_a, 1.0, 1.0, -2.0, "$C$", dx=-16, dy=2)
branch_tip = (float(branch_right[0][0]), float(branch_right[1][0]), -2.0)
ps.label_3d(ax_a, *branch_tip, "$z=-2$", dx=-52, dy=-8, color=ps.TRACE_TEAL)

# ----------------------------------------------------------------- panel c -
ax_c = add_3d_axes([0.02, 0.02, 0.46, 0.42], elev=22, azim=33)
ps.fit_3d(ax_c, [(X_GRID, Y_GRID, Z_GRID)], margin=0.12, reach=4.3, zoom=1.32)
ps.wireframe(ax_c, X_GRID, Y_GRID, Z_GRID, stride=2)
ax_c.plot([1.0, 1.0], [-1.0, 3.0], [-2.0, -2.0], color="#8a5a2b", lw=1.0,
          ls=(0, (4, 3)), zorder=8)
slice_specs = ((-1.0, slice_low, ps.TRACE_RED, "rim"),
               (1.0, waist, ps.TRACE_BLUE, "below"),
               (3.0, slice_high, ps.TRACE_TEAL, "below"))
for y_value, points, color, label_spot in slice_specs:
    ps.curve(ax_c, *points, color=color, linewidth=2.0)
    radius = float(np.sqrt(2.0 + (y_value - 1.0) ** 2))
    ps.point(ax_c, 1.0, y_value, -2.0, size=2.5)
    if label_spot == "rim":
        ps.label_3d(ax_c, 1.0 + radius, y_value, -2.0, f"$y={y_value:.0f}$",
                    dx=7, dy=0, color=color)
    else:
        ps.label_3d(ax_c, 1.0, y_value, -2.0 - radius, f"$y={y_value:.0f}$",
                    dx=-14, dy=-12, color=color)
ps.axes_3d(ax_c, reach=AXES_REACH, zorder=12)

# ----------------------------------------------------------------- panel d -
ax_d = add_3d_axes([0.52, 0.02, 0.46, 0.42], elev=20, azim=30)
ps.fit_3d(ax_d, [(X_GRID, Y_GRID, Z_GRID)], margin=0.12, reach=4.3, zoom=1.32)
ps.wireframe(ax_d, X_GRID, Y_GRID, Z_GRID, stride=2)
waist_gray = circle_points(1.0)
ax_d.plot(*waist_gray, color="#9a9a9a", lw=1.0, zorder=5)
for family, angle, points in rulings:
    color = ps.TRACE_RED if family == "A" else ps.TRACE_BLUE
    ax_d.plot(*points, color=color, lw=1.15, zorder=9)
for angle in (0.0, np.pi / 2, np.pi, 3 * np.pi / 2):
    ps.point(ax_d, 1.0 + SQRT2 * np.cos(angle), 1.0, -2.0 + SQRT2 * np.sin(angle),
             size=3.5)


def screen_xy(ax, x, y, z):
    """Return the projected 2D position of a 3D point."""
    return proj3d.proj_transform(x, y, z, ax.get_proj())[:2]


red_ends, blue_ends = [], []
for family, _, points in rulings:
    for index in (0, -1):
        sx, sy = screen_xy(ax_d, points[0][index], points[1][index],
                           points[2][index])
        record = (sx, points[0][index], points[1][index], points[2][index])
        (red_ends if family == "A" else blue_ends).append(record)
left_red = min(red_ends, key=lambda item: item[0])
right_blue = max(blue_ends, key=lambda item: item[0])
ps.label_3d(ax_d, *left_red[1:], "family 1", dx=-6, dy=-14, color=ps.TRACE_RED)
ps.label_3d(ax_d, *right_blue[1:], "family 2", dx=4, dy=-14, color=ps.TRACE_BLUE)
ps.axes_3d(ax_d, reach=AXES_REACH, zorder=12)

# ------------------------------------------------------------- captions ----
fig.text(0.03, 0.965, "(a)", fontsize=11, color=ps.INK)
fig.text(0.52, 0.965, "(b)  axial section $x=1$", fontsize=11, color=ps.INK)
fig.text(0.03, 0.465, "(c)  parallel sections", fontsize=11, color=ps.INK)
fig.text(0.52, 0.465, "(d)  two ruling families", fontsize=11, color=ps.INK)

# ------------------------------------------------------------------ save ---
out_png = os.path.join(HERE, "part1_figure1.png")
ps.save(fig, out_png, pad=12)
with open(out_png, "rb") as handle:
    encoded = base64.b64encode(handle.read()).decode("ascii")
with open(os.path.join(HERE, "part1_figure1.b64.txt"), "w") as handle:
    handle.write(encoded)
from PIL import Image  # noqa: E402
with Image.open(out_png) as image:
    print(f"saved {out_png} size {image.size}")
print("all curve residuals < 1e-9")
