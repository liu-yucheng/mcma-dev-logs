"""Draw the elliptic paraboloid 4*x^2 - y + 2*z^2 = 0 as a 2 x 2 explanatory composite.

Panel (a) shows the canonical translucent 3D surface.
Panel (b) shows the horizontal traces y = k for k = 1, 2, 4 at their true heights.
Panels (c) and (d) show the vertical sections z = 0 and x = 0.
The three trace colors are shared by panels (b), (c), and (d).
"""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.lines import Line2D
from mpl_toolkits.mplot3d import proj3d
from PIL import Image

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps

TRACE_LEVELS = (1.0, 2.0, 4.0)
TRACE_COLORS = {
    1.0: "#d7263d",
    2.0: "#147d7d",
    4.0: "#e07a1f",
}
SECTION_COLOR = "#2d2a8c"
GUIDE_COLOR = "#8f8f8f"

FIG_WIDTH = 11.2
FIG_HEIGHT = 9.8


def draw_axis(
    ax: plt.Axes,
    tip: tuple[float, float, float],
    tail: tuple[float, float, float],
    name: str,
    label_padding: float = 12.0,
    front_start: tuple[float, float, float] | None = None,
) -> None:
    """Draw one axis, lifting its exposed front segment above the filled surface."""
    origin = proj3d.proj_transform(0.0, 0.0, 0.0, ax.get_proj())[:2]
    tip_2d = proj3d.proj_transform(*tip, ax.get_proj())[:2]
    ax.plot(
        [tail[0], tip[0]],
        [tail[1], tip[1]],
        [tail[2], tip[2]],
        color=ps.INK,
        linewidth=0.9,
        zorder=1,
    )
    if front_start is None:
        feature_zorder = 2
    else:
        feature_zorder = 5
        ax.plot(
            [front_start[0], tip[0]],
            [front_start[1], tip[1]],
            [front_start[2], tip[2]],
            color=ps.INK,
            linewidth=0.9,
            zorder=feature_zorder - 1,
        )
    direction_x = tip_2d[0] - origin[0]
    direction_y = tip_2d[1] - origin[1]
    length = max(np.hypot(direction_x, direction_y), 1e-9)
    ax.annotate(
        "",
        xy=tip_2d,
        xytext=(-13.0 * direction_x / length, -13.0 * direction_y / length),
        textcoords="offset points",
        arrowprops=dict(
            arrowstyle="-|>",
            color=ps.INK,
            linewidth=0.95,
            mutation_scale=8,
            shrinkA=0,
            shrinkB=0,
        ),
        zorder=feature_zorder,
    )
    ax.annotate(
        f"${name}$",
        xy=tip_2d,
        xytext=(
            label_padding * direction_x / length,
            label_padding * direction_y / length,
        ),
        textcoords="offset points",
        ha="center",
        va="center",
        fontsize=12,
        color=ps.INK,
        zorder=feature_zorder,
    )


def surface_grid(y_max: float) -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Sample y = 4*x^2 + 2*z^2 with a polar grid and check the implicit equation."""
    radial = np.linspace(0.0, np.sqrt(y_max), 61)
    angle = np.linspace(0.0, 2.0 * np.pi, 81)
    radial_grid, angle_grid = np.meshgrid(radial, angle, indexing="ij")
    x_grid = radial_grid * np.cos(angle_grid) / 2.0
    y_grid = radial_grid**2
    z_grid = radial_grid * np.sin(angle_grid) / np.sqrt(2.0)
    residual = np.abs(4.0 * x_grid**2 - y_grid + 2.0 * z_grid**2)
    assert float(residual.max()) < 1e-12
    assert np.isclose(float(y_grid.max()), y_max)
    assert np.isclose(float(np.abs(x_grid).max()), np.sqrt(y_max) / 2.0)
    assert np.isclose(float(np.abs(z_grid).max()), np.sqrt(y_max / 2.0))
    return x_grid, y_grid, z_grid


def add_3d_axes(fig: plt.Figure, rect: tuple[float, float, float, float]) -> plt.Axes:
    """Add one axis-free 3D axes with explicit depth ordering."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    return ax


def axis_reaches(ax: plt.Axes) -> tuple[float, float, float, float]:
    """Return the 92 percent reaches of the positive x, positive y, negative y, and z axes."""
    x_limits = ax.get_xlim()
    y_limits = ax.get_ylim()
    z_limits = ax.get_zlim()
    x_reach = 0.92 * max(abs(value) for value in x_limits)
    y_positive_reach = 0.92 * max(abs(value) for value in y_limits)
    y_negative_reach = 0.92 * abs(min(y_limits))
    z_reach = 0.92 * max(abs(value) for value in z_limits)
    return x_reach, y_positive_reach, y_negative_reach, z_reach


def draw_panel_a(
    fig: plt.Figure,
    rect: tuple[float, float, float, float],
) -> tuple[plt.Axes, float]:
    """Draw the canonical translucent paraboloid with the coordinate axes."""
    ax = add_3d_axes(fig, rect)
    y_max = 1.85
    x_grid, y_grid, z_grid = surface_grid(y_max)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        face=ps.SURFACE_FACE,
        alpha=0.56,
        stride=3,
        wire=ps.SURFACE_WIRE,
        linewidth=0.38,
        zorder=3,
    )

    # These invisible guides give an isotropic frame in which the surface fills
    # about 69 percent of the vertical box and each axis reaches 92 percent of its limit.
    guide = 1.138
    y_guide_low = -0.213
    y_guide_high = 2.063
    ps.fit_3d(
        ax,
        [
            (x_grid, y_grid, z_grid),
            (np.array([-guide, guide]), np.zeros(2), np.zeros(2)),
            (np.zeros(2), np.array([y_guide_low, y_guide_high]), np.zeros(2)),
            (np.zeros(2), np.zeros(2), np.array([-guide, guide])),
        ],
        margin=0.09,
        zoom=1.38,
    )
    ax.view_init(elev=22, azim=30)

    x_reach, y_positive_reach, y_negative_reach, z_reach = axis_reaches(ax)
    assert y_positive_reach > y_max
    assert x_reach > np.abs(x_grid).max()
    assert z_reach > np.abs(z_grid).max()

    draw_axis(ax, (x_reach, 0.0, 0.0), (-x_reach, 0.0, 0.0), "x")
    draw_axis(
        ax,
        (0.0, y_positive_reach, 0.0),
        (0.0, -y_negative_reach, 0.0),
        "y",
        label_padding=13.0,
        front_start=(0.0, 0.0, 0.0),
    )
    draw_axis(ax, (0.0, 0.0, z_reach), (0.0, 0.0, -z_reach), "z")
    ps.point(ax, 0.0, 0.0, 0.0, text="$(0,0,0)$", dx=-36, dy=22, size=7)
    return ax, float(np.abs(4.0 * x_grid**2 - y_grid + 2.0 * z_grid**2).max())


def draw_panel_b(
    fig: plt.Figure,
    rect: tuple[float, float, float, float],
) -> tuple[plt.Axes, float, float]:
    """Draw the 3D surface cut at y = 4.2 with the three colored horizontal traces."""
    ax = add_3d_axes(fig, rect)
    y_max = 4.2
    x_grid, y_grid, z_grid = surface_grid(y_max)
    surface_residual = float(
        np.abs(4.0 * x_grid**2 - y_grid + 2.0 * z_grid**2).max()
    )
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        face=ps.SURFACE_FACE,
        alpha=0.32,
        stride=4,
        wire=ps.SURFACE_WIRE,
        linewidth=0.28,
        zorder=3,
    )

    guide_xz = 1.50
    y_guide_low = -0.30
    y_guide_high = 4.45
    ps.fit_3d(
        ax,
        [
            (x_grid, y_grid, z_grid),
            (np.array([-guide_xz, guide_xz]), np.zeros(2), np.zeros(2)),
            (np.zeros(2), np.array([y_guide_low, y_guide_high]), np.zeros(2)),
            (np.zeros(2), np.zeros(2), np.array([-guide_xz, guide_xz])),
        ],
        margin=0.06,
        zoom=1.42,
    )
    ax.view_init(elev=20, azim=32)

    x_reach, y_positive_reach, y_negative_reach, z_reach = axis_reaches(ax)
    assert y_positive_reach > y_max
    assert x_reach > guide_xz
    assert z_reach > guide_xz

    draw_axis(ax, (x_reach, 0.0, 0.0), (-x_reach, 0.0, 0.0), "x")
    draw_axis(
        ax,
        (0.0, y_positive_reach, 0.0),
        (0.0, -y_negative_reach, 0.0),
        "y",
        label_padding=13.0,
        front_start=(0.0, 0.0, 0.0),
    )
    draw_axis(ax, (0.0, 0.0, z_reach), (0.0, 0.0, -z_reach), "z")

    theta = np.linspace(0.0, 2.0 * np.pi, 361)
    max_trace_residual = 0.0
    for level in TRACE_LEVELS:
        semi_x = np.sqrt(level) / 2.0
        semi_z = np.sqrt(level / 2.0)
        x_trace = semi_x * np.cos(theta)
        y_trace = np.full_like(theta, level)
        z_trace = semi_z * np.sin(theta)
        trace_residual = float(
            np.abs(4.0 * x_trace**2 - y_trace + 2.0 * z_trace**2).max()
        )
        max_trace_residual = max(max_trace_residual, trace_residual)
        assert trace_residual < 1e-12
        assert np.isclose(4.0 * semi_x**2, level, atol=1e-12)
        assert np.isclose(2.0 * semi_z**2, level, atol=1e-12)

        color = TRACE_COLORS[level]
        ax.plot(
            x_trace,
            y_trace,
            z_trace,
            color=color,
            linewidth=2.35,
            zorder=30,
            solid_capstyle="round",
        )

    return ax, surface_residual, max_trace_residual


def draw_trace_legend(fig: plt.Figure, y: float, x_start: float, width: float) -> None:
    """Draw one row of colored y = k entries with the exact two semiaxes."""
    entries = (
        (1.0, r"$y=1:\ a=1/2,\ b=1/\sqrt{2}$"),
        (2.0, r"$y=2:\ a=\sqrt{2}/2,\ b=1$"),
        (4.0, r"$y=4:\ a=1,\ b=\sqrt{2}$"),
    )
    line_width = 0.018
    for index, (level, text) in enumerate(entries):
        x = x_start + index * width
        fig.add_artist(
            Line2D(
                [x, x + line_width],
                [y, y],
                transform=fig.transFigure,
                color=TRACE_COLORS[level],
                linewidth=2.1,
                solid_capstyle="round",
            )
        )
        fig.text(
            x + line_width + 0.005,
            y,
            text,
            ha="left",
            va="center",
            fontsize=8.7,
            color=ps.INK,
        )


def draw_plane_axes(
    ax: plt.Axes,
    xlim: tuple[float, float],
    ylim: tuple[float, float],
    x_tail: float,
    x_tip: float,
    y_tail: float,
    y_tip: float,
    xname: str,
    yname: str,
    xticks: tuple[float, ...],
    xticklabels: tuple[str, ...],
    yticks: tuple[float, ...],
) -> None:
    """Draw arrowed coordinate axes with sparse tick labels in a vertical section."""
    x0, x1 = xlim
    y0, y1 = ylim
    ax.set_xlim(x0, x1)
    ax.set_ylim(y0, y1)
    ax.set_axis_off()
    ax.set_facecolor("white")
    ax.annotate(
        "",
        xy=(x_tip, 0.0),
        xytext=(x_tail, 0.0),
        arrowprops=dict(
            arrowstyle="-|>", color=ps.INK, lw=0.95, mutation_scale=9,
            shrinkA=0, shrinkB=0,
        ),
        zorder=10,
    )
    ax.annotate(
        "",
        xy=(0.0, y_tip),
        xytext=(0.0, y_tail),
        arrowprops=dict(
            arrowstyle="-|>", color=ps.INK, lw=0.95, mutation_scale=9,
            shrinkA=0, shrinkB=0,
        ),
        zorder=10,
    )
    ax.text(x_tip + 0.055, 0.0, f"${xname}$", ha="left", va="center", fontsize=12)
    ax.text(0.0, y_tip + 0.12, f"${yname}$", ha="center", va="bottom", fontsize=12)

    tick_x = 0.026 * (x1 - x0)
    tick_y = 0.026 * (y1 - y0)
    for value, label in zip(xticks, xticklabels):
        ax.plot(
            [value, value],
            [-tick_y, tick_y],
            color=ps.INK,
            lw=0.8,
            zorder=9,
            solid_capstyle="butt",
        )
        ax.text(value, -0.155, label, ha="center", va="top", fontsize=9.2)
    for value in yticks:
        ax.plot(
            [-tick_x, tick_x],
            [value, value],
            color=ps.INK,
            lw=0.8,
            zorder=9,
            solid_capstyle="butt",
        )
        ax.text(-0.060, value, f"{value:g}", ha="right", va="center", fontsize=9.2)
    ax.text(-0.060, -0.155, "0", ha="right", va="top", fontsize=9.2)


def draw_vertical_section(
    ax: plt.Axes,
    horizontal_axis: str,
    coefficient: float,
    heading: str,
) -> float:
    """Draw y = coefficient * u^2 and mark the three colored trace levels.

    `horizontal_axis` is "x" for the z = 0 section and "z" for the x = 0 section.
    """
    if horizontal_axis == "x":
        xlim = (-1.36, 1.46)
        x_tail, x_tip = -1.22, 1.20
        xticks = (-1.0, -0.5, 0.5, 1.0)
        xticklabels = ("-1", "-1/2", "1/2", "1")
    else:
        xlim = (-1.82, 1.97)
        x_tail, x_tip = -1.68, 1.68
        xticks = (-np.sqrt(2.0), -1.0, 1.0, np.sqrt(2.0))
        xticklabels = (r"$-\sqrt{2}$", "-1", "1", r"$\sqrt{2}$")
    ylim = (-0.55, 4.95)
    y_tail, y_tip = -0.34, 4.64
    draw_plane_axes(
        ax,
        xlim,
        ylim,
        x_tail,
        x_tip,
        y_tail,
        y_tip,
        horizontal_axis,
        "y",
        xticks,
        xticklabels,
        (1.0, 2.0, 3.0, 4.0),
    )

    u_max = np.sqrt((ylim[1] - 0.02) / coefficient)
    u = np.linspace(-u_max, u_max, 501)
    y_curve = coefficient * u**2
    ax.plot(u, y_curve, color=SECTION_COLOR, lw=2.35, zorder=6, solid_capstyle="round")
    ax.scatter([0.0], [0.0], s=22, color=ps.INK, zorder=9)
    ax.text(
        -0.12,
        4.55,
        heading,
        ha="right",
        va="center",
        fontsize=11.0,
        color=SECTION_COLOR,
    )

    max_level_residual = 0.0
    for level in TRACE_LEVELS:
        u_level = np.sqrt(level / coefficient)
        residual = abs(coefficient * u_level**2 - level)
        max_level_residual = max(max_level_residual, float(residual))
        assert residual < 1e-12
        ax.scatter(
            [-u_level, u_level],
            [level, level],
            s=44,
            color=TRACE_COLORS[level],
            edgecolors="white",
            linewidths=0.7,
            zorder=12,
        )
    return max_level_residual


def draw_panel_headings(fig: plt.Figure, coordinates: dict[str, tuple[float, float]]) -> None:
    """Write every panel heading outside its axes, above the corresponding panel."""
    headings = {
        "a": r"(a) Elliptic paraboloid $4x^2-y+2z^2=0$",
        "b": r"(b) Horizontal traces $y=k$: $a$ along $x$, $b$ along $z$",
        "c": r"(c) Vertical section $z=0$: $y=4x^2$",
        "d": r"(d) Vertical section $x=0$: $y=2z^2$",
    }
    for key, (x, y) in coordinates.items():
        fig.text(
            x,
            y,
            headings[key],
            ha="left",
            va="bottom",
            fontsize=12.2,
            fontweight="bold",
            color=ps.INK,
        )


def main() -> None:
    """Create, validate, and save the 2 x 2 explanatory composite."""
    ps.style()
    fig = plt.figure(figsize=(FIG_WIDTH, FIG_HEIGHT), facecolor="white")

    # Fixed panel rectangles in figure coordinates. Headings sit above each top edge.
    rect_a = (0.025, 0.478, 0.455, 0.438)
    rect_b = (0.520, 0.478, 0.460, 0.438)
    rect_c = (0.060, 0.050, 0.405, 0.372)
    rect_d = (0.555, 0.050, 0.405, 0.372)

    ax_a, residual_a = draw_panel_a(fig, rect_a)
    ax_b, surface_residual_b, trace_residual_b = draw_panel_b(fig, rect_b)

    ax_c = fig.add_axes(rect_c)
    residual_c = draw_vertical_section(ax_c, "x", 4.0, r"$y=4x^2$")
    ax_d = fig.add_axes(rect_d)
    residual_d = draw_vertical_section(ax_d, "z", 2.0, r"$y=2z^2$")

    draw_panel_headings(
        fig,
        {
            "a": (0.050, 0.952),
            "b": (0.545, 0.952),
            "c": (0.070, 0.435),
            "d": (0.565, 0.435),
        },
    )
    draw_trace_legend(fig, 0.922, 0.548, 0.145)

    output = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(fig, output, pad=20)
    with Image.open(output) as image:
        width, height = image.size
    encoded_path = output.with_name(output.stem + ".b64.txt")
    encoded_path.write_text(base64.b64encode(output.read_bytes()).decode("ascii"), encoding="ascii")

    observed = {level: (np.sqrt(level) / 2.0, np.sqrt(level / 2.0)) for level in TRACE_LEVELS}
    print(f"saved {output.name}: {width} x {height} px")
    print(f"saved {encoded_path.name}: {encoded_path.stat().st_size} bytes")
    print(f"surface sampling max residual (a, b): {residual_a:.3e}, {surface_residual_b:.3e}")
    print(f"trace level max residual (b): {trace_residual_b:.3e}")
    print(
        "semiaxes (x, z) for y = 1, 2, 4: "
        + ", ".join(f"({a:.6f}, {b:.6f})" for a, b in observed.values())
    )
    print(f"vertical-section level residuals (c, d): {residual_c:.3e}, {residual_d:.3e}")
    print(
        "panel limits: "
        f"a={tuple(round(float(v), 3) for v in ax_a.get_ylim())}, "
        f"b={tuple(round(float(v), 3) for v in ax_b.get_ylim())}, "
        f"c={tuple(round(float(v), 3) for v in ax_c.get_ylim())}, "
        f"d={tuple(round(float(v), 3) for v in ax_d.get_ylim())}"
    )


if __name__ == "__main__":
    main()
