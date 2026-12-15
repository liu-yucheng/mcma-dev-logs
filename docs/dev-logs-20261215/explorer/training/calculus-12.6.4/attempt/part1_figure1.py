"""Draw a four-panel explanatory figure for the elliptic cylinder 4*x^2 + y^2 = 4.

The composite answers four linked questions:
(a) what does a finite piece of the cylinder look like in space?
(b) what is the elliptical cross-section in the plane z = 0?
(c) do parallel slices at z = -1, 0, 1 have the same shape and size?
(d) which straight lines on the surface run parallel to the z-axis?

Every panel uses the shared white-background plotting style. Panel letters and
short headings sit outside the plotting areas. The output is one RGB PNG and
its Base64 text file, so the solution page embeds exactly one composite figure.
"""

import base64
from pathlib import Path
import sys

import matplotlib.patheffects as path_effects
import matplotlib.pyplot as plt
import numpy as np
from mpl_toolkits.mplot3d import proj3d

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps

Z_HALF_LENGTH = 1.55
RULING_ORANGE = "#c4680a"


def overlay_front_x_axis(ax) -> None:
    """Draw the exterior part of the positive x-axis in front of the cylinder."""
    limit = max(abs(value) for value in ax.get_xlim())
    reach = 0.92 * limit
    start = 1.0
    tip = np.array([reach, 0.0, 0.0])
    tip_2d = np.array(proj3d.proj_transform(*tip, ax.get_proj())[:2])
    start_2d = np.array(proj3d.proj_transform(start, 0.0, 0.0, ax.get_proj())[:2])
    ax.plot([start, reach], [0.0, 0.0], [0.0, 0.0], color=ps.INK, lw=0.9, zorder=14)

    vector = tip_2d - start_2d
    norm = max(float(np.hypot(vector[0], vector[1])), 1.0e-9)
    unit = vector / norm
    ax.annotate(
        "",
        xy=tip_2d,
        xytext=(-13.0 * unit[0], -13.0 * unit[1]),
        textcoords="offset points",
        arrowprops=dict(
            arrowstyle="-|>",
            color=ps.INK,
            lw=0.95,
            mutation_scale=8,
            shrinkA=0,
            shrinkB=0,
        ),
        zorder=16,
        annotation_clip=False,
    )
    x_label = ax.annotate(
        "$x$",
        xy=tip_2d,
        xytext=(10.0 * unit[0], 10.0 * unit[1]),
        textcoords="offset points",
        ha="center",
        va="center",
        fontsize=12,
        color=ps.INK,
        zorder=16,
        annotation_clip=False,
    )
    x_label.set_path_effects(
        [path_effects.withStroke(linewidth=2.0, foreground="white")]
    )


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


def draw_panel_a(fig, rect, theta, height, x_grid, y_grid, z_grid) -> None:
    """Draw the canonical translucent cylinder with the wireframe slice at z = 0."""
    ax = add_3d_axes(fig, rect)
    ps.surface(ax, x_grid, y_grid, z_grid, alpha=0.55, stride=3, linewidth=0.46)

    # Cross-section 4*x^2 + y^2 = 4 in the interior plane z = 0. The ring and
    # its faint spokes read as a slice through the cylinder, not an end cap.
    ring_theta = np.linspace(0.0, 2.0 * np.pi, 361)
    ring_x = np.cos(ring_theta)
    ring_y = 2.0 * np.sin(ring_theta)
    ring_z = np.zeros_like(ring_theta)
    assert np.max(np.abs(4.0 * ring_x**2 + ring_y**2 - 4.0)) < 1e-12, (
        "The z=0 slice must lie on 4*x^2 + y^2 = 4."
    )

    for spoke_angle in (np.pi / 4.0, 3.0 * np.pi / 4.0):
        cx, cy = np.cos(spoke_angle), 2.0 * np.sin(spoke_angle)
        ax.plot(
            [-cx, cx],
            [-cy, cy],
            [0.0, 0.0],
            color=ps.TRACE_RED,
            lw=0.70,
            alpha=0.62,
            zorder=8,
        )
    inner_scale = 0.52
    ax.plot(
        inner_scale * ring_x,
        inner_scale * ring_y,
        np.zeros_like(ring_theta),
        color=ps.TRACE_RED,
        lw=0.70,
        alpha=0.65,
        ls=(0, (3.2, 2.4)),
        zorder=8,
    )
    ps.curve(ax, ring_x, ring_y, ring_z, color=ps.TRACE_RED, linewidth=1.7,
             zorder=9)

    ps.fit_3d(ax, [(x_grid, y_grid, z_grid)], margin=0.08, zoom=1.35)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=1)
    overlay_front_x_axis(ax)

    label_angle = np.deg2rad(238.0)
    outlined_label(
        ax,
        np.cos(label_angle),
        2.0 * np.sin(label_angle),
        0.0,
        "$z=0$",
        color=ps.TRACE_RED,
        fontsize=9.8,
        dx=0.0,
        dy=9.0,
        ha="center",
        va="bottom",
    )


def draw_panel_b(fig, rect) -> None:
    """Draw the ellipse x^2 + y^2/4 = 1 in the xy-plane with semiaxes labeled."""
    ax = fig.add_axes(rect)
    ring_theta = np.linspace(0.0, 2.0 * np.pi, 401)
    ellipse_x = np.cos(ring_theta)
    ellipse_y = 2.0 * np.sin(ring_theta)
    assert np.max(np.abs(ellipse_x**2 + ellipse_y**2 / 4.0 - 1.0)) < 1e-12, (
        "The 2D cross-section must lie on x^2 + y^2/4 = 1."
    )
    ax.plot(ellipse_x, ellipse_y, color=ps.TRACE_BLUE, lw=1.9, zorder=4)

    ps.axes_2d(ax, (-1.62, 1.62), (-2.62, 2.62), xlabel="x", ylabel="y",
               xticks=(), yticks=())

    # Semiaxis a = 1 along x and semiaxis b = 2 along y.
    ax.plot([0.0, 1.0], [0.0, 0.0], color=ps.TRACE_RED, lw=1.5, zorder=5,
            solid_capstyle="round")
    ax.plot([0.0, 0.0], [0.0, 2.0], color=ps.TRACE_RED, lw=1.5, zorder=5,
            solid_capstyle="round")
    ax.plot([1.0], [0.0], marker="o", ms=3.4, color=ps.TRACE_RED, zorder=6)
    ax.plot([0.0], [2.0], marker="o", ms=3.4, color=ps.TRACE_RED, zorder=6)
    ax.annotate(
        "$a=1$",
        xy=(0.52, 0.0),
        xytext=(0.0, 8.0),
        textcoords="offset points",
        fontsize=10.0,
        color=ps.TRACE_RED,
        ha="center",
        va="bottom",
        zorder=7,
    )
    ax.annotate(
        "$b=2$",
        xy=(0.0, 1.02),
        xytext=(7.0, 0.0),
        textcoords="offset points",
        fontsize=10.0,
        color=ps.TRACE_RED,
        ha="left",
        va="center",
        zorder=7,
    )

    intercept_labels = (
        (1.0, 0.0, "$(1,0)$", 5.0, -5.0, "left", "top"),
        (-1.0, 0.0, "$(-1,0)$", -5.0, -5.0, "right", "top"),
        (0.0, 2.0, "$(0,2)$", 6.0, 4.0, "left", "bottom"),
        (0.0, -2.0, "$(0,-2)$", 6.0, -4.0, "left", "top"),
    )
    for px, py, text, dx, dy, ha, va in intercept_labels:
        ax.plot([px], [py], marker="o", ms=3.2, color=ps.INK, zorder=6)
        ax.annotate(text, xy=(px, py), xytext=(dx, dy),
                    textcoords="offset points", fontsize=9.4, color=ps.INK,
                    ha=ha, va=va, zorder=7)


def draw_panel_c(fig, rect, x_grid, y_grid, z_grid) -> None:
    """Draw the same ellipse in the three parallel planes z = -1, 0, 1."""
    ax = add_3d_axes(fig, rect)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        alpha=0.16,
        stride=3,
        linewidth=0.32,
        zorder=2,
    )

    ring_theta = np.linspace(0.0, 2.0 * np.pi, 361)
    ring_x = np.cos(ring_theta)
    ring_y = 2.0 * np.sin(ring_theta)
    planes = (
        (-1.0, ps.TRACE_TEAL, "$z=-1$"),
        (0.0, ps.TRACE_RED, "$z=0$"),
        (1.0, ps.TRACE_BLUE, "$z=1$"),
    )
    for plane_z, color, _ in planes:
        ring_z = np.full_like(ring_theta, plane_z)
        assert np.max(np.abs(4.0 * ring_x**2 + ring_y**2 - 4.0)) < 1e-12, (
            "Each parallel slice must lie on 4*x^2 + y^2 = 4."
        )
        ps.curve(ax, ring_x, ring_y, ring_z, color=color, linewidth=1.75,
                 zorder=9)

    ps.fit_3d(ax, [(x_grid, y_grid, z_grid)], margin=0.08, zoom=1.30)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=12, labelpad=13)

    # Put each label just outside the left edge of its ellipse in projection.
    ellipse_x = np.cos(ring_theta)
    ellipse_y = 2.0 * np.sin(ring_theta)
    projected_x = np.array([
        proj3d.proj_transform(px, py, 0.0, ax.get_proj())[0]
        for px, py in zip(ellipse_x, ellipse_y)
    ])
    left_index = int(np.argmin(projected_x))
    label_x = float(ellipse_x[left_index])
    label_y = float(ellipse_y[left_index])
    label_specs = (
        (-1.0, ps.TRACE_TEAL, "$z=-1$"),
        (0.0, ps.TRACE_RED, "$z=0$"),
        (1.0, ps.TRACE_BLUE, "$z=1$"),
    )
    for plane_z, color, text in label_specs:
        outlined_label(
            ax,
            label_x,
            label_y,
            plane_z,
            text,
            color=color,
            fontsize=9.8,
            dx=-9.0,
            dy=0.0,
            ha="right",
            va="center",
        )


def draw_panel_d(fig, rect, theta, height, x_grid, y_grid, z_grid) -> None:
    """Draw four selected straight rulings parallel to the z-axis."""
    ax = add_3d_axes(fig, rect)
    ps.surface(
        ax,
        x_grid,
        y_grid,
        z_grid,
        alpha=0.22,
        stride=3,
        linewidth=0.34,
        zorder=2,
    )

    ruling_half_length = 1.88
    rulings = (
        (0.0, ps.TRACE_RED, "$x=1,\\ y=0$"),
        (0.5 * np.pi, ps.TRACE_BLUE, "$x=0,\\ y=2$"),
        (np.pi, ps.TRACE_TEAL, "$x=-1,\\ y=0$"),
        (1.5 * np.pi, RULING_ORANGE, "$x=0,\\ y=-2$"),
    )
    ruling_arrays = []
    for angle, color, _ in rulings:
        ruling_x = np.cos(angle)
        ruling_y = 2.0 * np.sin(angle)
        ruling_z = np.array([-ruling_half_length, ruling_half_length])
        assert abs(4.0 * ruling_x**2 + ruling_y**2 - 4.0) < 1e-12, (
            "Each ruling must start on the ellipse 4*x^2 + y^2 = 4."
        )
        ps.curve(
            ax,
            np.full_like(ruling_z, ruling_x),
            np.full_like(ruling_z, ruling_y),
            ruling_z,
            color=color,
            linewidth=1.7,
            zorder=10,
        )
        ruling_arrays.append((
            np.full_like(ruling_z, ruling_x),
            np.full_like(ruling_z, ruling_y),
            ruling_z,
        ))

    ps.fit_3d(
        ax,
        [(x_grid, y_grid, z_grid)] + ruling_arrays,
        margin=0.08,
        zoom=1.26,
    )
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=12, labelpad=13)

    label_offsets = (
        (-8.0, 14.0, "right", "bottom"),
        (8.0, 6.0, "left", "bottom"),
        (8.0, 6.0, "left", "bottom"),
        (-8.0, 10.0, "right", "bottom"),
    )
    for (angle, color, text), (dx, dy, ha, va) in zip(rulings, label_offsets):
        outlined_label(
            ax,
            np.cos(angle),
            2.0 * np.sin(angle),
            ruling_half_length,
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
    theta = np.linspace(0.0, 2.0 * np.pi, 61)
    height = np.linspace(-Z_HALF_LENGTH, Z_HALF_LENGTH, 61)
    theta_grid, height_grid = np.meshgrid(theta, height)
    x_grid = np.cos(theta_grid)
    y_grid = 2.0 * np.sin(theta_grid)
    z_grid = height_grid
    assert np.max(np.abs(4.0 * x_grid**2 + y_grid**2 - 4.0)) < 1e-12, (
        "The surface grid must lie on 4*x^2 + y^2 = 4."
    )

    ps.style()
    fig = plt.figure(figsize=(10.4, 8.8))

    panel_heading(fig, 0.020, 0.975, "(a)",
                  "Elliptic cylinder  $4x^2+y^2=4$")
    draw_panel_a(fig, (0.012, 0.525, 0.468, 0.425), theta, height,
                 x_grid, y_grid, z_grid)

    panel_heading(fig, 0.525, 0.975, "(b)",
                  "Cross-section in the plane $z=0$")
    draw_panel_b(fig, (0.560, 0.535, 0.395, 0.405))

    panel_heading(fig, 0.020, 0.487, "(c)",
                  "Parallel sections at $z=-1,\\ 0,\\ 1$")
    draw_panel_c(fig, (0.012, 0.028, 0.468, 0.425), x_grid, y_grid, z_grid)

    panel_heading(fig, 0.525, 0.487, "(d)",
                  "Rulings parallel to the $z$-axis")
    draw_panel_d(fig, (0.512, 0.028, 0.468, 0.425), theta, height,
                 x_grid, y_grid, z_grid)

    output_path = Path(__file__).with_name("part1_figure1.png")
    ps.save(fig, output_path, pad=14)
    encoded = base64.b64encode(output_path.read_bytes()).decode("ascii")
    Path(__file__).with_name("part1_figure1.b64.txt").write_text(
        encoded, encoding="utf-8", newline="\n"
    )
    print(f"Saved {output_path} ({output_path.stat().st_size} bytes)")
    print(f"Base64 characters: {len(encoded)}")


if __name__ == "__main__":
    main()
