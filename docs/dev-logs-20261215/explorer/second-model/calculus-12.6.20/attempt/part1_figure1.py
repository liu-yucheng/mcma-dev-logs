"""Figure 1 for the surface x = y^2 - z^2: trace-based identification.

One 3D panel: a pale gray wireframe of the surface with one highlighted trace
per family (red hyperbola in the plane x = 1, blue parabola in the plane
y = 0, teal parabola in the plane z = 0) and black axes through the origin.
The saddle point at the origin carries a small dot. The script asserts that
every highlighted curve satisfies the surface equation to machine precision.
"""

import sys

sys.path.insert(0, "attempt")

import numpy as np

import plot_style as ps

ps.style()

# Wireframe patch: the graph of f(y, z) = y^2 - z^2 on the square [-1.8, 1.8]^2.
half_width = 1.8
grid = np.linspace(-half_width, half_width, 49)
Y_grid, Z_grid = np.meshgrid(grid, grid)
X_grid = Y_grid**2 - Z_grid**2

# Red trace: the hyperbola y^2 - z^2 = 1 in the plane x = 1 (both branches).
z_hyperbola = np.linspace(-1.45, 1.45, 400)
x_hyperbola = np.ones_like(z_hyperbola)
y_upper_branch = np.sqrt(1.0 + z_hyperbola**2)
y_lower_branch = -y_upper_branch

# Blue trace: the parabola x = -z^2 in the plane y = 0 (opens toward -x).
z_blue = np.linspace(-half_width, half_width, 400)
x_blue = -z_blue**2
y_blue = np.zeros_like(z_blue)

# Teal trace: the parabola x = y^2 in the plane z = 0 (opens toward +x).
y_teal = np.linspace(-half_width, half_width, 400)
x_teal = y_teal**2
z_teal = np.zeros_like(y_teal)

# Quality check 1: every highlighted curve lies on the surface.
residual_hyperbola = max(
    np.max(np.abs(x_hyperbola - y_upper_branch**2 + z_hyperbola**2)),
    np.max(np.abs(x_hyperbola - y_lower_branch**2 + z_hyperbola**2)))
residual_blue = np.max(np.abs(x_blue - y_blue**2 + z_blue**2))
residual_teal = np.max(np.abs(x_teal - y_teal**2 + z_teal**2))
print(f"trace residuals: hyperbola {residual_hyperbola:.3e}, "
      f"blue {residual_blue:.3e}, teal {residual_teal:.3e}")
assert max(residual_hyperbola, residual_blue, residual_teal) < 1e-12, (
    "a highlighted trace does not lie on the surface")

fig, ax = ps.figure_3d((3.4, 3.1))
ps.wireframe(ax, X_grid, Y_grid, Z_grid, stride=2)
ps.curve(ax, x_hyperbola, y_upper_branch, z_hyperbola, color=ps.TRACE_RED, linewidth=1.9)
ps.curve(ax, x_hyperbola, y_lower_branch, z_hyperbola, color=ps.TRACE_RED, linewidth=1.9)
ps.curve(ax, x_blue, y_blue, z_blue, color=ps.TRACE_BLUE, linewidth=1.9)
ps.curve(ax, x_teal, y_teal, z_teal, color=ps.TRACE_TEAL, linewidth=1.9)
ps.point(ax, 0.0, 0.0, 0.0, size=4.0)

ps.fit_3d(ax, [(X_grid, Y_grid, Z_grid),
               (x_hyperbola, y_upper_branch, z_hyperbola),
               (x_hyperbola, y_lower_branch, z_hyperbola),
               (x_blue, y_blue, z_blue),
               (x_teal, y_teal, z_teal)], margin=0.12)
ax.view_init(elev=24, azim=50)
ps.axes_3d(ax)

# Trace labels in open space near the far tip of each highlighted curve,
# colored like their curves. The upper-left hyperbola branch tip is
# (1, -1.76, 1.45); the blue upper arm tip is (-3.24, 0, 1.8); the teal
# lower arm tip is (3.24, 1.8, 0).
ps.label_3d(ax, 1.0, -1.70, 1.42, "$x=1$", color=ps.TRACE_RED, dx=-34, dy=-4)
ps.label_3d(ax, -3.10, 0.0, 1.76, "$y=0$", color=ps.TRACE_BLUE, dx=8, dy=-8)
ps.label_3d(ax, 3.24, 1.80, 0.0, "$z=0$", color=ps.TRACE_TEAL, dx=-6, dy=-24)

ps.save(fig, "attempt/part1_figure1.png")
print("saved attempt/part1_figure1.png")
