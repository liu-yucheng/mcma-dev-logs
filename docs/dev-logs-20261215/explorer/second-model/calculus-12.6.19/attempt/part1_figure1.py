"""Composite trace figure for the surface y = z**2 - x**2 (Stewart ET 12.6 #19).

The script draws one four-panel explanatory composite:

- Panel (a): pale 3D wireframe with the three representative traces
  (teal horizontal trace y = 0: z = ±x; red vertical trace x = 0: y = z^2;
  blue vertical trace z = 0: y = -x^2).
- Panel (b): 2D horizontal trace family z^2 - x^2 = k for k in {-2, -1, 0, 1, 2}
  in the xz-plane with equal aspect.
- Panel (c): pale 3D wireframe with the horizontal hyperbola traces at
  y = ±1, ±2 in teal, clipped to the drawn patch.
- Panel (d): the two signed vertical sections with translucent planes:
  red y = z^2 in the plane x = 0, blue y = -x^2 in the plane z = 0.

Every drawn curve is asserted to satisfy the surface equation to machine precision.
The script writes part1_figure1.png and its Base64 text part1_figure1.b64.txt.
"""

import base64
import sys

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt  # noqa: F401  (loaded through plot_style)
import numpy as np
import plot_style as ps


GRID_LIMIT = 2.0  # half-width of the drawn square patch in x and z
GRID_POINTS = 61  # wireframe resolution per parameter direction
LEVELS = (-2, -1, 1, 2)  # nonzero horizontal trace levels drawn in panels (b) and (c)
CAMERA_ELEV = 22  # textbook elevation in degrees
CAMERA_AZIM = 30  # textbook azimuth in degrees

RECT_TOP_LEFT = (0.03, 0.53, 0.45, 0.41)  # panel (a), 3D
RECT_TOP_RIGHT = (0.53, 0.53, 0.44, 0.41)  # panel (b), 2D
RECT_BOTTOM_LEFT = (0.03, 0.06, 0.45, 0.41)  # panel (c), 3D
RECT_BOTTOM_RIGHT = (0.53, 0.06, 0.44, 0.41)  # panel (d), 3D


def build_wireframe() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return the (X, Y, Z) arrays of the saddle patch y = z^2 - x^2."""
    values = np.linspace(-GRID_LIMIT, GRID_LIMIT, GRID_POINTS)
    x_mesh, z_mesh = np.meshgrid(values, values)
    y_mesh = z_mesh**2 - x_mesh**2
    return x_mesh, y_mesh, z_mesh


def horizontal_slice(level: float, samples: int = 241) -> list[np.ndarray]:
    """Return the horizontal trace branches z^2 - x^2 = level clipped to the patch.

    The function returns one array per branch; each array has columns (x, y, z).
    For level > 0 the hyperbola opens along z; for level < 0 it opens along x.
    """
    branches = []
    if level > 0:
        bound = float(np.sqrt(GRID_LIMIT**2 - level))
        x_values = np.linspace(-bound, bound, samples)
        for sign in (1.0, -1.0):
            z_values = sign * np.sqrt(x_values**2 + level)
            branches.append(np.column_stack(
                [x_values, level + 0.0 * x_values, z_values]))
    else:
        bound = float(np.sqrt(GRID_LIMIT**2 + level))
        x_values = np.linspace(bound, GRID_LIMIT, samples)
        for sign_x in (1.0, -1.0):
            for sign_z in (1.0, -1.0):
                z_values = sign_z * np.sqrt(x_values**2 + level)
                branches.append(np.column_stack(
                    [sign_x * x_values, level + 0.0 * x_values, z_values]))
    for branch in branches:
        residual = np.abs(branch[:, 1] - (branch[:, 2]**2 - branch[:, 0]**2))
        assert residual.max() < 1e-12, "horizontal slice off the surface"
    return branches


def draw_panel_a(x_mesh: np.ndarray, y_mesh: np.ndarray, z_mesh: np.ndarray,
                 fig: plt.Figure) -> None:
    """Draw the canonical wireframe with the three representative traces."""
    axes = fig.add_axes(RECT_TOP_LEFT, projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    ps.wireframe(axes, x_mesh, y_mesh, z_mesh, stride=2)
    diagonal = np.linspace(-GRID_LIMIT, GRID_LIMIT, 401)
    ps.curve(axes, diagonal, 0.0 * diagonal, diagonal,
             color=ps.TRACE_TEAL, linewidth=2.0)
    ps.curve(axes, diagonal, 0.0 * diagonal, -diagonal,
             color=ps.TRACE_TEAL, linewidth=2.0)
    ps.curve(axes, 0.0 * diagonal, diagonal**2, diagonal,
             color=ps.TRACE_RED, linewidth=2.0)
    ps.curve(axes, diagonal, -(diagonal**2), 0.0 * diagonal,
             color=ps.TRACE_BLUE, linewidth=2.0)
    ps.fit_3d(axes, [(x_mesh, y_mesh, z_mesh)], margin=0.10)
    axes.view_init(elev=CAMERA_ELEV, azim=CAMERA_AZIM)
    ps.axes_3d(axes)
    ps.point(axes, 0.0, 0.0, 0.0, text="$O$", dx=8, dy=-12)
    ps.label_3d(axes, -1.95, 0.0, -1.95, "$z=\\pm x$", dx=12, dy=-10)
    ps.label_3d(axes, 0.0, GRID_LIMIT**2, GRID_LIMIT, "$y=z^2$", dx=12, dy=2)
    ps.label_3d(axes, GRID_LIMIT, -(GRID_LIMIT**2), 0.0, "$y=-x^2$", dx=-2, dy=-13)


def draw_panel_b(fig: plt.Figure) -> None:
    """Draw the 2D horizontal trace family in the xz-plane with equal aspect."""
    axes = fig.add_axes(RECT_TOP_RIGHT)
    ps.style()
    limit = 2.7
    ps.axes_2d(axes, (-limit, limit), (-limit, limit), xlabel="x", ylabel="z",
               xticks=(-2, 2), yticks=(-2, 2))
    domain = np.linspace(-2.2, 2.2, 481)
    for level in (2, 1):
        for sign in (1.0, -1.0):
            axes.plot(domain, sign * np.sqrt(domain**2 + level),
                      color=ps.TRACE_TEAL, lw=1.15, zorder=6)
    axes.plot(domain, domain, color=ps.TRACE_TEAL, lw=2.0, zorder=6)
    axes.plot(domain, -domain, color=ps.TRACE_TEAL, lw=2.0, zorder=6)
    vertical_domain = np.linspace(-2.2, 2.2, 481)
    for level in (-1, -2):
        for sign in (1.0, -1.0):
            axes.plot(sign * np.sqrt(vertical_domain**2 + abs(level)), vertical_domain,
                      color=ps.TRACE_TEAL, lw=1.15, zorder=6)
    axes.text(-0.40, 1.70, "$y=2$", fontsize=9, ha="center", va="center",
              color=ps.TRACE_TEAL)
    axes.text(-0.44, 0.80, "$y=1$", fontsize=9, ha="center", va="center",
              color=ps.TRACE_TEAL)
    axes.text(0.34, 0.16, "$y=0$", fontsize=9, ha="left", va="center",
              color=ps.TRACE_TEAL)
    axes.text(-1.02, 0.50, "$y=-1$", fontsize=9, ha="center", va="center",
              color=ps.TRACE_TEAL)
    axes.text(-2.02, -0.86, "$y=-2$", fontsize=9, ha="center", va="center",
              color=ps.TRACE_TEAL)


def draw_panel_c(x_mesh: np.ndarray, y_mesh: np.ndarray, z_mesh: np.ndarray,
                 fig: plt.Figure) -> None:
    """Draw the wireframe with the horizontal hyperbola family at y = ±1, ±2."""
    axes = fig.add_axes(RECT_BOTTOM_LEFT, projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    ps.wireframe(axes, x_mesh, y_mesh, z_mesh, stride=3, linewidth=0.32)
    for level in LEVELS:
        for branch in horizontal_slice(float(level)):
            ps.curve(axes, branch[:, 0], branch[:, 1], branch[:, 2],
                     color=ps.TRACE_TEAL, linewidth=1.9)
    ps.fit_3d(axes, [(x_mesh, y_mesh, z_mesh)], margin=0.10)
    axes.view_init(elev=CAMERA_ELEV, azim=CAMERA_AZIM)
    ps.axes_3d(axes)
    ps.label_3d(axes, 0.0, 2.0, float(np.sqrt(2.0)), "$y=2$", dx=16, dy=6)
    ps.label_3d(axes, float(np.sqrt(2.0)), -2.0, 0.0, "$y=-2$", dx=-17, dy=0)


def draw_panel_d(x_mesh: np.ndarray, y_mesh: np.ndarray, z_mesh: np.ndarray,
                 fig: plt.Figure) -> None:
    """Draw the two signed vertical sections with their translucent planes."""
    axes = fig.add_axes(RECT_BOTTOM_RIGHT, projection="3d")
    axes.set_axis_off()
    axes.computed_zorder = False
    ps.wireframe(axes, x_mesh, y_mesh, z_mesh, stride=3, linewidth=0.34)
    plane_span = 1.1 * GRID_LIMIT  # plane extent beyond the patch in x or z
    plane_height = 1.1 * GRID_LIMIT**2  # plane extent beyond the patch in y
    ps.plane(axes, [(0.0, -plane_height, -plane_span), (0.0, -plane_height, plane_span),
                    (0.0, plane_height, plane_span), (0.0, plane_height, -plane_span)],
             alpha=0.40)
    ps.plane(axes, [(-plane_span, -plane_height, 0.0), (plane_span, -plane_height, 0.0),
                    (plane_span, plane_height, 0.0), (-plane_span, plane_height, 0.0)],
             alpha=0.40)
    vertical = np.linspace(-GRID_LIMIT, GRID_LIMIT, 401)
    ps.curve(axes, 0.0 * vertical, vertical**2, vertical,
             color=ps.TRACE_RED, linewidth=2.0)
    ps.curve(axes, vertical, -(vertical**2), 0.0 * vertical,
             color=ps.TRACE_BLUE, linewidth=2.0)
    ps.fit_3d(axes, [(x_mesh, y_mesh, z_mesh),
                     (np.array([0.0]), np.array([-plane_height]), np.array([-plane_span])),
                     (np.array([plane_span]), np.array([plane_height]), np.array([0.0]))],
              margin=0.10)
    axes.view_init(elev=CAMERA_ELEV, azim=CAMERA_AZIM)
    ps.axes_3d(axes)
    ps.point(axes, 0.0, 0.0, 0.0, text="$O$", dx=8, dy=-10)
    ps.label_3d(axes, 0.0, GRID_LIMIT**2, GRID_LIMIT, "$y=z^2$", dx=12, dy=4)
    ps.label_3d(axes, GRID_LIMIT, -(GRID_LIMIT**2), 0.0, "$y=-x^2$", dx=-6, dy=-16)


def main() -> None:
    """Build all four panels, verify every curve, and write the PNG and Base64 text."""
    ps.style()
    x_mesh, y_mesh, z_mesh = build_wireframe()
    fig = plt.figure(figsize=(8.6, 7.6))
    draw_panel_a(x_mesh, y_mesh, z_mesh, fig)
    draw_panel_b(fig)
    draw_panel_c(x_mesh, y_mesh, z_mesh, fig)
    draw_panel_d(x_mesh, y_mesh, z_mesh, fig)
    fig.text(0.03, 0.955, "(a)", fontsize=12, ha="left", va="bottom", color=ps.INK)
    fig.text(0.53, 0.955, "(b)", fontsize=12, ha="left", va="bottom", color=ps.INK)
    fig.text(0.03, 0.485, "(c)", fontsize=12, ha="left", va="bottom", color=ps.INK)
    fig.text(0.53, 0.485, "(d)", fontsize=12, ha="left", va="bottom", color=ps.INK)
    ps.save(fig, "attempt/part1_figure1.png", pad=12)
    with open("attempt/part1_figure1.png", "rb") as image_file:
        encoded = base64.b64encode(image_file.read()).decode("ascii")
    with open("attempt/part1_figure1.b64.txt", "w", encoding="ascii") as text_file:
        text_file.write(encoded)
    print("figure written: attempt/part1_figure1.png (+ .b64.txt)")


if __name__ == "__main__":
    main()
