"""Draw a four-panel explanatory figure for the circular cylinder x^2 + z^2 = 1.

The composite answers four linked questions:
(a) what does a finite piece of the cylinder look like in space?
(b) what is the circular cross-section in the plane y = 0?
(c) do parallel slices at y = -1, 0, 1 have the same shape and size?
(d) which straight lines on the surface run parallel to the y-axis?

Every panel uses the shared white-background plotting style. Panel letters and
short headings sit outside the plotting areas. The output is one RGB PNG and
its Base64 text file, so the solution page embeds exactly one composite figure.
"""

import base64
from pathlib import Path

import matplotlib.patheffects as path_effects
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

import plot_style as ps

Y_HALF_LENGTH = 1.65
RULING_ORANGE = "#c4680a"


def build_surface(y_half_length: float, angular_count: int, axial_count: int):
    """Return a smooth parameter grid for the cylinder x^2 + z^2 = 1."""
    theta = np.linspace(0.0, 2.0 * np.pi, angular_count)
    y = np.linspace(-y_half_length, y_half_length, axial_count)
    theta_grid, y_grid = np.meshgrid(theta, y)
    x_grid = np.cos(theta_grid)
    z_grid = np.sin(theta_grid)
    residual = np.max(np.abs(x_grid**2 + z_grid**2 - 1.0))
    assert residual < 1e-12, "The surface grid must lie on x^2 + z^2 = 1."
    return theta, y, theta_grid, y_grid, x_grid, z_grid


def add_3d_axes(fig, rect):
    """Add one clean 3D axes to a composite figure."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    return ax


def panel_heading(fig, x: float, y: float, letter: str, text: str) -> None:
    """Place a bold panel letter and a short heading outside the plotting area."""
    fig.text(x, y, letter, fontsize=12.0, fontweight="bold", color=ps.INK,
             ha="left", va="top")
    fig.text(x + 0.035, y - 0.002, text, fontsize=11.4, color=ps.INK,
             ha="left", va="top")


def outlined_label(ax, x, y, z, text, color=ps.INK, fontsize=9.2,
                   dx=0.0, dy=0.0, ha="center", va="center"):
    """Label a projected 3D point with a white halo for legibility."""
    px, py = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    label = ax.annotate(
        text,
        xy=(px, py),
        xytext=(dx, dy),
        textcoords="offset points",
        fontsize=fontsize,
        color=color,
        zorder=30,
        ha=ha,
        va=va,
    )
    label.set_path_effects(
        [path_effects.withStroke(linewidth=2.6, foreground="white")]
    )
    return label


def draw_panel_a(fig, rect, theta, y_half_length, x_grid, y_grid, z_grid) -> None:
    """Draw the canonical translucent cylinder with the wireframe slice at y = 0."""
    ax = add_3d_axes(fig, rect)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        face=ps.SURFACE_FACE,
        alpha=0.55,
        stride=3,
        wire=ps.SURFACE_WIRE,
        linewidth=0.46,
        gradient=True,
        zorder=3,
    )

    for end_y in (-y_half_length, y_half_length):
        rim_x = np.cos(theta)
        rim_z = np.sin(theta)
        assert np.max(np.abs(rim_x**2 + rim_z**2 - 1.0)) < 1e-12, (
            "Each highlighted end circle must lie on the surface."
        )
        ps.curve(
            ax,
            rim_x,
            np.full_like(theta, end_y),
            rim_z,
            color=ps.SURFACE_WIRE,
            linewidth=0.85,
            zorder=6,
        )

    # Cross-section x^2 + z^2 = 1 in the interior plane y = 0. The ring and
    # its faint spokes read as a slice through the cylinder, not an end cap.
    ring_theta = np.linspace(0.0, 2.0 * np.pi, 361)
    ring_x = np.cos(ring_theta)
    ring_z = np.sin(ring_theta)
    ring_y = np.zeros_like(ring_theta)
    assert np.max(np.abs(ring_x**2 + ring_z**2 - 1.0)) < 1e-12, (
        "The y=0 slice must lie on x^2 + z^2 = 1."
    )

    for spoke_angle in (np.pi / 4.0, 3.0 * np.pi / 4.0):
        cx, cz = np.cos(spoke_angle), np.sin(spoke_angle)
        ax.plot(
            [-cx, cx],
            [0.0, 0.0],
            [-cz, cz],
            color=ps.TRACE_RED,
            lw=0.70,
            alpha=0.62,
            zorder=8,
        )
    inner_scale = 0.52
    ax.plot(
        inner_scale * ring_x,
        np.zeros_like(ring_theta),
        inner_scale * ring_z,
        color=ps.TRACE_RED,
        lw=0.70,
        alpha=0.65,
        ls=(0, (3.2, 2.4)),
        zorder=8,
    )
    ps.curve(
        ax,
        ring_x,
        ring_y,
        ring_z,
        color=ps.TRACE_RED,
        linewidth=1.7,
        zorder=9,
    )

    ps.fit_3d(ax, [(x_grid, y_grid, z_grid)], margin=0.12, zoom=1.34)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, reach=None, labelpad=13, zorder=12, signed=True)

    label_angle = np.deg2rad(150.0)
    outlined_label(
        ax,
        np.cos(label_angle),
        0.0,
        np.sin(label_angle),
        "$y=0$",
        color=ps.TRACE_RED,
        fontsize=10.0,
        dx=7.0,
        dy=6.0,
        ha="left",
        va="bottom",
    )


def draw_panel_b(fig, rect) -> None:
    """Draw the circular cross-section x^2 + z^2 = 1 in the xz-plane."""
    ax = fig.add_axes(rect)
    ring_theta = np.linspace(0.0, 2.0 * np.pi, 401)
    ring_x = np.cos(ring_theta)
    ring_z = np.sin(ring_theta)
    assert np.max(np.abs(ring_x**2 + ring_z**2 - 1.0)) < 1e-12, (
        "The 2D cross-section must lie on x^2 + z^2 = 1."
    )
    ax.plot(ring_x, ring_z, color=ps.TRACE_BLUE, lw=1.9, zorder=4)

    ps.axes_2d(ax, (-1.58, 1.58), (-1.58, 1.58), xlabel="x", ylabel="z",
               xticks=(), yticks=())

    # One radius from the center to a point of the circle.
    radius_angle = np.deg2rad(45.0)
    radius_x = np.cos(radius_angle)
    radius_z = np.sin(radius_angle)
    ax.plot([0.0, radius_x], [0.0, radius_z], color=ps.TRACE_RED, lw=1.35,
            zorder=5, solid_capstyle="round")
    ax.plot([radius_x], [radius_z], marker="o", ms=3.6, color=ps.TRACE_RED,
            zorder=6)
    ax.annotate(
        "$r=1$",
        xy=(0.56 * radius_x, 0.56 * radius_z),
        xytext=(-5.0, 8.0),
        textcoords="offset points",
        fontsize=10.2,
        color=ps.TRACE_RED,
        ha="right",
        va="bottom",
        zorder=7,
    )

    intercept_labels = (
        (1.0, 0.0, "$(1,0)$", 6.0, -5.0, "left", "top"),
        (-1.0, 0.0, "$(-1,0)$", -6.0, -5.0, "right", "top"),
        (0.0, 1.0, "$(0,1)$", 5.0, 5.0, "left", "bottom"),
        (0.0, -1.0, "$(0,-1)$", 5.0, -5.0, "left", "top"),
    )
    for px, pz, text, dx, dy, ha, va in intercept_labels:
        ax.plot([px], [pz], marker="o", ms=3.4, color=ps.INK, zorder=6)
        ax.annotate(text, xy=(px, pz), xytext=(dx, dy),
                    textcoords="offset points", fontsize=9.6, color=ps.INK,
                    ha=ha, va=va, zorder=7)


def draw_panel_c(fig, rect, x_grid, y_grid, z_grid) -> None:
    """Draw the same circle in the three parallel planes y = -1, 0, 1."""
    ax = add_3d_axes(fig, rect)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        face=ps.SURFACE_FACE,
        alpha=0.16,
        stride=3,
        wire=ps.SURFACE_WIRE,
        linewidth=0.32,
        gradient=True,
        zorder=2,
    )

    ring_theta = np.linspace(0.0, 2.0 * np.pi, 361)
    ring_x = np.cos(ring_theta)
    ring_z = np.sin(ring_theta)
    planes = (
        (-1.0, ps.TRACE_TEAL, "$y=-1$"),
        (0.0, ps.TRACE_RED, "$y=0$"),
        (1.0, ps.TRACE_BLUE, "$y=1$"),
    )
    for plane_y, color, _ in planes:
        ring_y = np.full_like(ring_theta, plane_y)
        assert np.max(np.abs(ring_x**2 + ring_z**2 - 1.0)) < 1e-12, (
            "Each parallel slice must lie on x^2 + z^2 = 1."
        )
        ps.curve(ax, ring_x, ring_y, ring_z, color=color, linewidth=1.75,
                 zorder=9)

    ps.fit_3d(ax, [(x_grid, y_grid, z_grid)], margin=0.12, zoom=1.32)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, reach=None, labelpad=13, zorder=12, signed=True)

    label_specs = (
        (-1.0, ps.TRACE_TEAL, "$y=-1$", np.deg2rad(100.0), -3.0, 8.0, "right", "bottom"),
        (0.0, ps.TRACE_RED, "$y=0$", np.deg2rad(90.0), 7.0, 6.0, "left", "bottom"),
        (1.0, ps.TRACE_BLUE, "$y=1$", np.deg2rad(100.0), 3.0, 8.0, "left", "bottom"),
    )
    for plane_y, color, text, angle, dx, dy, ha, va in label_specs:
        outlined_label(
            ax,
            np.cos(angle),
            plane_y,
            np.sin(angle),
            text,
            color=color,
            fontsize=9.8,
            dx=dx,
            dy=dy,
            ha=ha,
            va=va,
        )


def draw_panel_d(fig, rect, theta, y_half_length, x_grid, y_grid, z_grid) -> None:
    """Draw four selected straight rulings parallel to the y-axis."""
    ax = add_3d_axes(fig, rect)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        face=ps.SURFACE_FACE,
        alpha=0.22,
        stride=3,
        wire=ps.SURFACE_WIRE,
        linewidth=0.34,
        gradient=True,
        zorder=2,
    )
    for end_y in (-y_half_length, y_half_length):
        ps.curve(ax, np.cos(theta), np.full_like(theta, end_y), np.sin(theta),
                 color=ps.SURFACE_WIRE, linewidth=0.75, zorder=6)

    ruling_half_length = 1.92
    rulings = (
        (0.0, 0.0, ps.TRACE_RED, "$x=1,\\ z=0$"),
        (0.5 * np.pi, 0.0, ps.TRACE_BLUE, "$x=0,\\ z=1$"),
        (np.pi, 0.0, ps.TRACE_TEAL, "$x=-1,\\ z=0$"),
        (1.5 * np.pi, 0.0, RULING_ORANGE, "$x=0,\\ z=-1$"),
    )
    ruling_arrays = []
    for angle, _, color, _ in rulings:
        ruling_x = np.cos(angle)
        ruling_z = np.sin(angle)
        ruling_y = np.array([-ruling_half_length, ruling_half_length])
        assert abs(ruling_x**2 + ruling_z**2 - 1.0) < 1e-12, (
            "Each ruling must start on the circle x^2 + z^2 = 1."
        )
        ps.curve(
            ax,
            np.full_like(ruling_y, ruling_x),
            ruling_y,
            np.full_like(ruling_y, ruling_z),
            color=color,
            linewidth=1.7,
            zorder=10,
        )
        ruling_arrays.append((
            np.full_like(ruling_y, ruling_x),
            ruling_y,
            np.full_like(ruling_y, ruling_z),
        ))

    ps.fit_3d(
        ax,
        [(x_grid, y_grid, z_grid)] + ruling_arrays,
        margin=0.10,
        zoom=1.27,
    )
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, reach=None, labelpad=13, zorder=12, signed=True)

    label_offsets = (
        (-12.0, 0.0, "right", "center"),
        (-12.0, 0.0, "right", "center"),
        (-24.0, 0.0, "right", "center"),
        (-12.0, 0.0, "right", "center"),
    )
    for (angle, _, color, text), (dx, dy, ha, va) in zip(rulings, label_offsets):
        outlined_label(
            ax,
            np.cos(angle),
            -ruling_half_length,
            np.sin(angle),
            text,
            color=color,
            fontsize=8.8,
            dx=dx,
            dy=dy,
            ha=ha,
            va=va,
        )


def main() -> None:
    """Draw the four-panel composite and save the PNG and Base64 text."""
    ps.style()
    (
        theta,
        _,
        theta_grid,
        y_grid,
        x_grid,
        z_grid,
    ) = build_surface(Y_HALF_LENGTH, angular_count=61, axial_count=61)

    fig = plt.figure(figsize=(10.4, 8.8))

    panel_heading(fig, 0.020, 0.975, "(a)",
                  "Circular cylinder  $x^2+z^2=1$")
    draw_panel_a(fig, (0.012, 0.525, 0.468, 0.425), theta, Y_HALF_LENGTH,
                 x_grid, y_grid, z_grid)

    panel_heading(fig, 0.525, 0.975, "(b)",
                  "Cross-section in the plane $y=0$")
    draw_panel_b(fig, (0.565, 0.555, 0.380, 0.365))

    panel_heading(fig, 0.020, 0.487, "(c)",
                  "Parallel sections at $y=-1,\\ 0,\\ 1$")
    draw_panel_c(fig, (0.012, 0.028, 0.468, 0.425), x_grid, y_grid, z_grid)

    panel_heading(fig, 0.525, 0.487, "(d)",
                  "Rulings parallel to the $y$-axis")
    draw_panel_d(fig, (0.512, 0.028, 0.468, 0.425), theta, Y_HALF_LENGTH,
                 x_grid, y_grid, z_grid)

    output_path = Path("attempt/part1_figure1.png")
    ps.save(fig, output_path, pad=14)
    encoded = base64.b64encode(output_path.read_bytes()).decode("ascii")
    Path("attempt/part1_figure1.b64.txt").write_text(
        encoded, encoding="utf-8", newline="\n"
    )
    print(f"Saved {output_path} ({output_path.stat().st_size} bytes)")
    print(f"Base64 characters: {len(encoded)}")
    print(f"y range: [-{Y_HALF_LENGTH}, {Y_HALF_LENGTH}]")


if __name__ == "__main__":
    main()
