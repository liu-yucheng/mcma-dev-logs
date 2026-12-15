"""Figure for Section 12.6, Exercise 18: traces of 4*x^2 - 16*y^2 + z^2 = 16.

One 3D panel in the trace-based identification family: a pale wireframe of the
hyperboloid of one sheet with the three decisive traces highlighted.

- Red: the waist ellipse 4x^2 + z^2 = 16 in the plane y = 0.
- Blue: the hyperbola z^2/16 - y^2 = 1 in the plane x = 0 (opens along z).
- Teal: the hyperbola x^2/4 - y^2 = 1 in the plane z = 0 (opens along x).

The figure answers one question: what does the surface look like, and how do
the waist ellipse and the two coordinate-plane hyperbolas reveal a hyperboloid
of one sheet with axis the y-axis?
"""

import sys

sys.path.insert(0, "attempt")

import numpy as np

import plot_style as ps

ps.style()

# Surface parametrization: x = 2*sqrt(1 + y^2)*cos(t), z = 4*sqrt(1 + y^2)*sin(t).
y_values = np.linspace(-2.0, 2.0, 56)
t_values = np.linspace(0.0, 2.0 * np.pi, 52, endpoint=False)
grid_t, grid_y = np.meshgrid(t_values, y_values)
radius = np.sqrt(1.0 + grid_y**2)
surface_x = 2.0 * radius * np.cos(grid_t)
surface_z = 4.0 * radius * np.sin(grid_t)

fig, ax = ps.figure_3d((3.4, 3.1))
ps.wireframe(ax, surface_x, grid_y, surface_z, stride=2, linewidth=0.42)

# Trace y = 0 (red): the waist ellipse 4x^2 + z^2 = 16.
t_ellipse = np.linspace(0.0, 2.0 * np.pi, 241)
ps.curve(ax, 2.0 * np.cos(t_ellipse), np.zeros_like(t_ellipse),
         4.0 * np.sin(t_ellipse), color=ps.TRACE_RED, linewidth=2.0)

# Trace x = 0 (blue): z^2/16 - y^2 = 1, two branches opening along z.
s_hyperbola = np.linspace(-np.arcsinh(2.0), np.arcsinh(2.0), 241)
y_hyperbola = np.sinh(s_hyperbola)
ps.curve(ax, np.zeros_like(y_hyperbola), y_hyperbola, 4.0 * np.cosh(s_hyperbola),
         color=ps.TRACE_BLUE, linewidth=1.9)
ps.curve(ax, np.zeros_like(y_hyperbola), y_hyperbola, -4.0 * np.cosh(s_hyperbola),
         color=ps.TRACE_BLUE, linewidth=1.9)

# Trace z = 0 (teal): x^2/4 - y^2 = 1, two branches opening along x.
ps.curve(ax, 2.0 * np.cosh(s_hyperbola), y_hyperbola, np.zeros_like(y_hyperbola),
         color=ps.TRACE_TEAL, linewidth=1.9)
ps.curve(ax, -2.0 * np.cosh(s_hyperbola), y_hyperbola, np.zeros_like(y_hyperbola),
         color=ps.TRACE_TEAL, linewidth=1.9)

# Decisive vertices of the waist ellipse, which are also the trace vertices.
ps.point(ax, 2.0, 0.0, 0.0, text="$(2, 0, 0)$", dx=8, dy=-12)
ps.point(ax, -2.0, 0.0, 0.0)
ps.point(ax, 0.0, 0.0, 4.0, text="$(0, 0, 4)$", dx=12, dy=6.5)
ps.point(ax, 0.0, 0.0, -4.0)

ps.fit_3d(ax, [(surface_x, grid_y, surface_z)], margin=0.14)
ax.view_init(elev=21, azim=31)
ps.axes_3d(ax, signed=True, reach=(6.4, 4.4, 10.8))
ps.save(fig, "attempt/part1_figure1.png")
print("saved attempt/part1_figure1.png")
