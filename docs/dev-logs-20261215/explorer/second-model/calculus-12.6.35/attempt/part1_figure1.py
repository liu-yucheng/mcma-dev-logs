"""Figure for Stewart 12.6 #35: 2x2 explanatory composite of the cone.

The surface is (y+1)^2 = (x-2)^2 + (z-1)^2, a cone with vertex (2,-1,1) and
axis parallel to the y-axis. Panel (a) shows the filled surface, panel (b)
the generating section in the plane x = 2, panel (c) the horizontal trace
circles, and panel (d) the rulings.
"""

import sys

import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, "attempt")
import plot_style as ps

VERTEX = (2.0, -1.0, 1.0)
RHO_MAX = 3.0
AXIS_SPANS = [(-5.04, 5.04), (-4.30, 2.28), (-4.12, 4.12)]


def original_equation(x: float, y: float, z: float) -> float:
    """Evaluate the original left-hand side of the exercise equation."""
    return x**2 - y**2 + z**2 - 4.0 * x - 2.0 * y - 2.0 * z + 4.0


def axes_signed(ax, names: tuple[str, str, str], spans: list[tuple[float, float]],
                labelpad: float = 11.0, line_zorder: int = 12,
                label_zorder: int = 13) -> None:
    """Draw signed axes through the origin with per-axis end values.

    The helper reproduces the arrow and label conventions of `plot_style.axes_3d`
    while allowing an asymmetric span on each axis, which the off-center vertex
    of this cone requires. Pass line_zorder=1 for a filled surface so that the
    surface hides the axis parts behind it.
    """
    origin2 = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    for axis_index, ((tail_value, tip_value), name) in enumerate(zip(spans, names)):
        tip = [0.0, 0.0, 0.0]
        tail = [0.0, 0.0, 0.0]
        tip[axis_index] = tip_value
        tail[axis_index] = tail_value
        tip2 = proj3d.proj_transform(*tip, ax.get_proj())[:2]
        ax.plot([tail[0], tip[0]], [tail[1], tip[1]], [tail[2], tip[2]],
                color=ps.INK, lw=0.9, zorder=line_zorder)
        vx, vy = tip2[0] - origin2[0], tip2[1] - origin2[1]
        norm = max(np.hypot(vx, vy), 1e-9)
        ax.annotate("", xy=tip2, xytext=(-13.0 * vx / norm, -13.0 * vy / norm),
                    textcoords="offset points",
                    arrowprops=dict(arrowstyle="-|>", color=ps.INK, lw=0.95,
                                    mutation_scale=8, shrinkA=0, shrinkB=0),
                    zorder=label_zorder)
        ax.annotate("$%s$" % name, xy=tip2,
                    xytext=(labelpad * vx / norm, labelpad * vy / norm),
                    textcoords="offset points", ha="center", va="center",
                    fontsize=12, color=ps.INK, zorder=label_zorder)


def dashed_axis(ax) -> None:
    """Draw the symmetry axis of the cone as a thin dashed ink line."""
    ax.plot([2.0, 2.0], [-4.3, 2.3], [1.0, 1.0], color=ps.INK, lw=0.9,
            ls=(0, (4, 3)), zorder=4)


def trace_circles(levels: list[float]) -> list[np.ndarray]:
    """Build the horizontal trace circles y = k with radius |k+1|."""
    angle = np.linspace(0.0, 2.0 * np.pi, 181)
    circles = []
    for level in levels:
        radius = abs(level + 1.0)
        x = 2.0 + radius * np.cos(angle)
        z = 1.0 + radius * np.sin(angle)
        y = np.full_like(angle, level)
        circles.append(np.column_stack([x, y, z]))
    return circles


def check_curves(circles: list[np.ndarray], levels: list[float]) -> None:
    """Confirm every highlighted curve lies on the surface (residual zero)."""
    worst = 0.0
    for circle, level in zip(circles, levels):
        residual = np.abs(original_equation(circle[:, 0], circle[:, 1],
                                            circle[:, 2])).max()
        expected = abs(level + 1.0)
        radius_error = np.abs(np.hypot(circle[:, 0] - 2.0, circle[:, 2] - 1.0)
                              - expected).max()
        worst = max(worst, residual)
        assert residual < 1e-9 and radius_error < 1e-9, "trace circle left the surface"
    angle = np.linspace(0.0, 2.0 * np.pi, 13)[:-1]
    for theta_value in angle:
        for nappe in (-1.0, 1.0):
            steps = np.linspace(0.0, 1.0, 20)
            rim = np.array([2.0 + 3.0 * np.cos(theta_value),
                            -1.0 + 3.0 * nappe, 1.0 + 3.0 * np.sin(theta_value)])
            points = np.array(VERTEX) + steps[:, None] * (rim - np.array(VERTEX))
            residual = np.abs(original_equation(points[:, 0], points[:, 1],
                                                points[:, 2])).max()
            worst = max(worst, residual)
            assert residual < 1e-9, "a ruling left the surface"
    line_y = np.linspace(-4.0, 2.0, 200)
    section = [(np.full_like(line_y, 2.0), line_y, 1.0 + (line_y + 1.0)),
               (np.full_like(line_y, 2.0), line_y, 1.0 - (line_y + 1.0))]
    for x_line, y_line, z_line in section:
        residual = np.abs(original_equation(x_line, y_line, z_line)).max()
        worst = max(worst, residual)
        assert residual < 1e-9, "a section line left the surface"
    print(f"curve residuals: max |F| over all highlighted curves = {worst:.2e}")


def main() -> None:
    """Build the four-panel composite and save it with its Base64 text."""
    ps.style()
    rho = np.linspace(0.0, RHO_MAX, 33)
    theta = np.linspace(0.0, 2.0 * np.pi, 65)
    rho_grid, theta_grid = np.meshgrid(rho, theta, indexing="ij")
    xu = 2.0 + rho_grid * np.cos(theta_grid)
    zu = 1.0 + rho_grid * np.sin(theta_grid)
    yu = -1.0 + rho_grid
    yl = -1.0 - rho_grid
    geometry = [(xu, yu, zu), (xu, yl, zu)]

    levels = [-2.0, 0.0, 1.0, 2.0]
    circles = trace_circles(levels)
    check_curves(circles, levels)

    figure = plt.figure(figsize=(8.8, 7.6))

    # Panel (a): canonical filled surface.
    ax_a = figure.add_axes([0.030, 0.545, 0.440, 0.400], projection="3d")
    ax_a.set_axis_off()
    ax_a.computed_zorder = False
    ps.surface(ax_a, xu, yl, zu, alpha=0.56, stride=3)
    ps.surface(ax_a, xu, yu, zu, alpha=0.56, stride=3)
    dashed_axis(ax_a)
    ps.fit_3d(ax_a, geometry, margin=0.08)
    ax_a.view_init(elev=22, azim=30)
    axes_signed(ax_a, ("x", "y", "z"), AXIS_SPANS, line_zorder=1)
    ps.point(ax_a, *VERTEX)
    ps.label_3d(ax_a, *VERTEX, "$V(2,-1,1)$", fontsize=12, dx=8, dy=14)

    # Panel (b): generating section in the plane x = 2.
    ax_b = figure.add_axes([0.530, 0.545, 0.440, 0.400])
    section_y = np.array([-4.0, 2.0])
    ax_b.plot(section_y, 1.0 + (section_y + 1.0), color=ps.TRACE_TEAL, lw=1.7,
              zorder=5)
    ax_b.plot(section_y, -(section_y), color=ps.TRACE_TEAL, lw=1.7, zorder=5)
    ps.axes_2d(ax_b, (-4.7, 2.7), (-2.7, 4.7), xlabel="y", ylabel="z",
               xticks=(-4, -2, 2), yticks=(-2, 2, 4))
    ax_b.plot([-1.0], [1.0], marker=".", color=ps.INK, markersize=5, zorder=9)
    ax_b.text(-1.10, 1.50, "$V$", fontsize=10, color=ps.INK)
    ax_b.text(1.35, 1.00, "$z-1=y+1$", color=ps.TRACE_TEAL, fontsize=10,
              ha="center", style="italic")
    ax_b.text(-1.80, 3.60, "$z-1=-(y+1)$", color=ps.TRACE_TEAL, fontsize=10,
              ha="center", style="italic")

    # Panel (c): horizontal trace circles on the pale wireframe.
    ax_c = figure.add_axes([0.030, 0.085, 0.440, 0.400], projection="3d")
    ax_c.set_axis_off()
    ax_c.computed_zorder = False
    ps.wireframe(ax_c, xu, yu, zu, stride=2)
    ps.wireframe(ax_c, xu, yl, zu, stride=2)
    dashed_axis(ax_c)
    for circle, level in zip(circles, levels):
        ax_c.plot(circle[:, 0], circle[:, 1], circle[:, 2], color=ps.TRACE_RED,
                  lw=1.7, zorder=9)
    ps.fit_3d(ax_c, geometry, margin=0.08)
    ax_c.view_init(elev=22, azim=30)
    axes_signed(ax_c, ("x", "y", "z"), AXIS_SPANS)
    ps.point(ax_c, *VERTEX, text="$V$", dx=8, dy=-9)
    ps.label_3d(ax_c, 2.0, 2.0, 4.0, "$y=2$", dx=10, dy=10, fontsize=9)
    ps.label_3d(ax_c, 2.0, -2.0, 2.0, "$y=-2$", dx=7, dy=4, fontsize=9)

    # Panel (d): rulings on the pale wireframe.
    ax_d = figure.add_axes([0.530, 0.085, 0.440, 0.400], projection="3d")
    ax_d.set_axis_off()
    ax_d.computed_zorder = False
    ps.wireframe(ax_d, xu, yu, zu, stride=2)
    ps.wireframe(ax_d, xu, yl, zu, stride=2)
    ruling_angles = np.linspace(0.0, 2.0 * np.pi, 13)[:-1]
    for theta_value in ruling_angles:
        # Rulings in the planes x = 2 or z = 1 have theta = 0, pi/2, pi, 3*pi/2,
        # which is exactly sin(4*theta) = 0.
        in_plane = abs(np.sin(4.0 * theta_value)) < 1e-9
        for nappe in (-1.0, 1.0):
            rim = (2.0 + 3.0 * np.cos(theta_value), -1.0 + 3.0 * nappe,
                   1.0 + 3.0 * np.sin(theta_value))
            ax_d.plot([VERTEX[0], rim[0]], [VERTEX[1], rim[1]],
                      [VERTEX[2], rim[2]], color=ps.TRACE_TEAL,
                      lw=1.6 if in_plane else 1.15, zorder=7 if in_plane else 6)
    ps.fit_3d(ax_d, geometry, margin=0.08)
    ax_d.view_init(elev=22, azim=30)
    axes_signed(ax_d, ("x", "y", "z"), AXIS_SPANS)
    ps.point(ax_d, *VERTEX, text="$V$", dx=2, dy=-16)

    figure.text(0.030, 0.955, "(a)", fontsize=12, color=ps.INK, ha="left")
    figure.text(0.530, 0.955, "(b)", fontsize=12, color=ps.INK, ha="left")
    figure.text(0.030, 0.495, "(c)", fontsize=12, color=ps.INK, ha="left")
    figure.text(0.530, 0.495, "(d)", fontsize=12, color=ps.INK, ha="left")

    ps.save(figure, "attempt/part1_figure1.png")
    import base64
    with open("attempt/part1_figure1.png", "rb") as handle:
        encoded = base64.b64encode(handle.read()).decode("ascii")
    with open("attempt/part1_figure1.b64.txt", "w", encoding="ascii") as handle:
        handle.write(encoded)
    print("saved attempt/part1_figure1.png and attempt/part1_figure1.b64.txt")


if __name__ == "__main__":
    main()
