"""Draw the solid between two paraboloids and three explanatory views."""

import base64
from pathlib import Path
import sys

import matplotlib.pyplot as plt
from matplotlib.gridspec import GridSpec
from matplotlib.lines import Line2D
from matplotlib.patches import Patch
import numpy as np

sys.path.insert(0, str(Path(__file__).resolve().parent))
import plot_style as ps

LOWER_BLUE = "#2f62c4"
LOWER_WIRE = "#173f86"
UPPER_RED = "#c94f3b"
UPPER_WIRE = "#8d2d20"
RIM_INK = "#1f1f1f"
GUIDE_INK = "#555555"


def style_cas_axes(ax) -> None:
    """Apply the white boxed frame used by the CAS rendering."""
    ax.set_axis_on()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1.0, 1.0, 1.0, 1.0))
        axis.pane.set_edgecolor("#a8a8a8")
        axis.pane.fill = False
        axis._axinfo["grid"]["color"] = (1.0, 1.0, 1.0, 0.0)
        axis._axinfo["grid"]["linewidth"] = 0.0
        axis._axinfo["axisline"]["color"] = (0.35, 0.35, 0.35, 1.0)
    ax.tick_params(labelsize=8, pad=-2, colors="#333333")
    ax.set_xlabel("$x$", fontsize=10, labelpad=-6, color="#333333")
    ax.set_ylabel("$y$", fontsize=10, labelpad=-6, color="#333333")
    ax.set_zlabel("$z$", fontsize=10, labelpad=-6, color="#333333")


def style_open_3d_axes(ax) -> None:
    """Apply a light open frame with readable labels for the two surfaces."""
    ax.set_axis_on()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1.0, 1.0, 1.0, 0.0))
        axis.pane.set_edgecolor("#b9b9b9")
        axis.pane.fill = False
        axis._axinfo["grid"]["color"] = (0.82, 0.82, 0.82, 0.65)
        axis._axinfo["grid"]["linewidth"] = 0.45
        axis._axinfo["axisline"]["color"] = (0.30, 0.30, 0.30, 1.0)
    ax.tick_params(labelsize=8.5, pad=0, colors="#222222")
    ax.set_xlabel("$x$", fontsize=11, labelpad=1)
    ax.set_ylabel("$y$", fontsize=11, labelpad=1)
    ax.set_zlabel("$z$", fontsize=11, labelpad=1)


def style_plane_axes(ax) -> None:
    """Apply a light grid and open spines to a two-dimensional panel."""
    ax.set_axisbelow(True)
    ax.grid(True, color="#dddddd", linewidth=0.6, linestyle="--", alpha=0.8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.spines["left"].set_color("#555555")
    ax.spines["bottom"].set_color("#555555")
    ax.tick_params(labelsize=9.5, colors="#222222", width=0.7, length=3.5)


def build_solid_surface(radius: float):
    """Return the two paraboloid caps joined along the circular rim."""
    radial_lower = np.linspace(0.0, radius, 42)
    radial_upper = np.linspace(radius, 0.0, 42)[1:]
    radial = np.concatenate([radial_lower, radial_upper])
    angle = np.linspace(0.0, 2.0 * np.pi, 65)
    angle_grid, radial_grid = np.meshgrid(angle, radial)

    x_surface = radial_grid * np.cos(angle_grid)
    y_surface = radial_grid * np.sin(angle_grid)
    z_surface = np.empty_like(radial_grid)
    lower_rows = radial_lower.size
    z_surface[:lower_rows, :] = radial_lower[:, None] ** 2
    z_surface[lower_rows:, :] = 5.0 - radial_upper[:, None] ** 2
    return x_surface, y_surface, z_surface, lower_rows


def add_panel_a(fig, slot, radius: float, height: float) -> None:
    """Panel (a): the closed solid in the existing CAS style."""
    x_surface, y_surface, z_surface, lower_rows = build_solid_surface(radius)
    lower_residual = np.max(
        np.abs(
            z_surface[:lower_rows, :]
            - (x_surface[:lower_rows, :] ** 2 + y_surface[:lower_rows, :] ** 2)
        )
    )
    upper_residual = np.max(
        np.abs(
            z_surface[lower_rows:, :]
            - (
                5.0
                - x_surface[lower_rows:, :] ** 2
                - y_surface[lower_rows:, :] ** 2
            )
        )
    )
    assert lower_residual < 1e-12
    assert upper_residual < 1e-12

    rim_angle = np.linspace(0.0, 2.0 * np.pi, 361)
    rim_x = radius * np.cos(rim_angle)
    rim_y = radius * np.sin(rim_angle)
    rim_z = np.full_like(rim_angle, height)
    assert np.max(np.abs(rim_x**2 + rim_y**2 - 2.5)) < 1e-13

    ax = fig.add_subplot(slot, projection="3d")
    ps.cas_surface(ax, x_surface, y_surface, z_surface, stride=3, linewidth=0.26)
    ax.plot(rim_x, rim_y, rim_z, color="#353535", linewidth=1.0, zorder=30)
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-3.2, 3.2)
    ax.set_zlim(-0.7, 5.7)
    ax.set_xticks([-2.0, 0.0, 2.0])
    ax.set_yticks([-2.0, 0.0, 2.0])
    ax.set_zticks([0.0, 2.5, 5.0])
    ax.set_zticklabels(["0", "2.5", "5"])
    ax.set_box_aspect((1.0, 1.0, 1.0), zoom=1.04)
    ax.view_init(elev=20, azim=32)
    style_cas_axes(ax)
    ax.set_title(
        "(a) Closed solid bounded by both paraboloids",
        fontsize=12.5,
        fontweight="bold",
        pad=8,
    )
    return lower_residual, upper_residual


def add_panel_b(fig, slot, radius: float, height: float) -> None:
    """Panel (b): both paraboloid surfaces, translucent, with their rim."""
    reach = 1.74
    radial = np.linspace(0.0, reach, 44)
    angle = np.linspace(0.0, 2.0 * np.pi, 65)
    angle_grid, radial_grid = np.meshgrid(angle, radial)
    x_surface = radial_grid * np.cos(angle_grid)
    y_surface = radial_grid * np.sin(angle_grid)
    z_lower = radial_grid**2
    z_upper = 5.0 - radial_grid**2

    ax = fig.add_subplot(slot, projection="3d")
    ax.set_axis_on()
    ax.computed_zorder = False
    ps.surface(
        ax,
        x_surface,
        y_surface,
        z_lower,
        face=LOWER_BLUE,
        alpha=0.52,
        stride=3,
        wire=LOWER_WIRE,
        linewidth=0.32,
        zorder=2,
    )
    ps.surface(
        ax,
        x_surface,
        y_surface,
        z_upper,
        face=UPPER_RED,
        alpha=0.48,
        stride=3,
        wire=UPPER_WIRE,
        linewidth=0.32,
        zorder=3,
    )

    rim_angle = np.linspace(0.0, 2.0 * np.pi, 361)
    rim_x = radius * np.cos(rim_angle)
    rim_y = radius * np.sin(rim_angle)
    rim_z = np.full_like(rim_angle, height)
    ax.plot(rim_x, rim_y, rim_z, color=RIM_INK, linewidth=1.9, zorder=30)

    ax.set_xlim(-2.15, 2.15)
    ax.set_ylim(-2.15, 2.15)
    ax.set_zlim(-0.35, 5.35)
    ax.set_xticks([-2.0, 0.0, 2.0])
    ax.set_yticks([-2.0, 0.0, 2.0])
    ax.set_zticks([0.0, 2.5, 5.0])
    ax.set_zticklabels(["0", "2.5", "5"])
    ax.set_box_aspect((1.0, 1.0, 0.92), zoom=1.10)
    ax.view_init(elev=18, azim=-52)
    style_open_3d_axes(ax)

    handles = [
        Patch(
            facecolor=LOWER_BLUE,
            edgecolor=LOWER_WIRE,
            alpha=0.62,
            label=r"$z=x^2+y^2$ (opens up)",
        ),
        Patch(
            facecolor=UPPER_RED,
            edgecolor=UPPER_WIRE,
            alpha=0.62,
            label=r"$z=5-x^2-y^2$ (opens down)",
        ),
        Line2D(
            [0],
            [0],
            color=RIM_INK,
            linewidth=1.9,
            label=r"intersection circle: $x^2+y^2=5/2,\ z=5/2$",
        ),
    ]
    ax.legend(
        handles=handles,
        loc="upper left",
        bbox_to_anchor=(-0.02, 0.99),
        frameon=True,
        facecolor="white",
        edgecolor="none",
        framealpha=0.86,
        borderpad=0.25,
        handlelength=1.35,
        handletextpad=0.5,
        labelspacing=0.32,
        fontsize=9.2,
    )
    ax.set_title(
        "(b) The two bounding surfaces and their intersection",
        fontsize=12.5,
        fontweight="bold",
        pad=8,
    )


def add_panel_c(fig, slot, radius: float, height: float) -> None:
    """Panel (c): lens-shaped meridian section in the r-z plane."""
    ax = fig.add_subplot(slot)
    r_curve = np.linspace(0.0, 1.92, 400)
    z_lower = r_curve**2
    z_upper = 5.0 - r_curve**2
    r_region = np.linspace(0.0, radius, 300)
    z_region_lower = r_region**2
    z_region_upper = 5.0 - r_region**2

    ax.fill_between(
        r_region,
        z_region_lower,
        z_region_upper,
        color="#f7c9a3",
        alpha=0.62,
        zorder=1,
    )
    ax.plot(r_curve, z_lower, color=LOWER_BLUE, linewidth=2.2, zorder=4)
    ax.plot(r_curve, z_upper, color=UPPER_RED, linewidth=2.2, zorder=4)
    ax.plot(
        [radius, radius],
        [0.0, height],
        color=GUIDE_INK,
        linewidth=1.0,
        linestyle=(0, (4, 3)),
        zorder=3,
    )
    ax.plot(
        [0.0, radius],
        [height, height],
        color=GUIDE_INK,
        linewidth=1.0,
        linestyle=(0, (4, 3)),
        zorder=3,
    )
    ax.scatter(
        [radius],
        [height],
        s=46,
        color=RIM_INK,
        edgecolor="white",
        linewidth=0.9,
        zorder=8,
    )

    ax.annotate(
        r"$(r,z)=\left(\sqrt{5/2},\;5/2\right)$",
        xy=(radius, height),
        xytext=(1.68, 4.32),
        fontsize=10.5,
        color="#111111",
        ha="left",
        va="center",
        arrowprops=dict(
            arrowstyle="-|>",
            color=RIM_INK,
            linewidth=1.0,
            shrinkA=2,
            shrinkB=4,
            mutation_scale=10,
        ),
        zorder=10,
    )
    ax.text(
        0.84,
        1.95,
        r"$z=r^2$",
        fontsize=13,
        color=LOWER_BLUE,
        ha="left",
        va="center",
        zorder=9,
    )
    ax.text(
        0.18,
        4.05,
        r"$z=5-r^2$",
        fontsize=13,
        color=UPPER_RED,
        ha="left",
        va="center",
        zorder=9,
    )
    ax.text(
        1.66,
        0.48,
        r"$r=\sqrt{5/2}$",
        fontsize=11,
        color="#222222",
        ha="left",
        va="center",
        zorder=9,
    )

    ax.set_xlim(0.0, 2.45)
    ax.set_ylim(0.0, 5.65)
    ax.set_xticks([0.0, 1.0, 2.0])
    ax.set_xticklabels(["0", "1", "2"])
    ax.set_yticks([0.0, 2.5, 5.0])
    ax.set_yticklabels(["0", r"$5/2$", "5"])
    ax.set_xlabel("$r$", fontsize=13, labelpad=3)
    ax.set_ylabel("$z$", fontsize=13, labelpad=2)
    ax.set_box_aspect(0.93)
    style_plane_axes(ax)
    ax.set_title(
        r"(c) Meridian cross-section in the $r$-$z$ plane",
        fontsize=12.5,
        fontweight="bold",
        pad=8,
    )


def add_panel_d(fig, slot, radius: float, height: float) -> None:
    """Panel (d): horizontal-slice radius as a function of height."""
    ax = fig.add_subplot(slot)
    z = np.linspace(0.0, 5.0, 501)
    r_rising = np.sqrt(z)
    r_falling = np.sqrt(np.maximum(5.0 - z, 0.0))
    z_left = np.linspace(0.0, 2.5, 301)
    z_right = np.linspace(2.5, 5.0, 301)

    ax.fill_between(
        z_left,
        0.0,
        np.sqrt(z_left),
        color="#cfe0f8",
        alpha=0.70,
        zorder=1,
    )
    ax.fill_between(
        z_right,
        0.0,
        np.sqrt(5.0 - z_right),
        color="#f8d5cb",
        alpha=0.70,
        zorder=1,
    )
    ax.plot(
        z,
        r_rising,
        color="#7d9bd8",
        linewidth=1.5,
        linestyle=(0, (5, 3)),
        zorder=2,
    )
    ax.plot(
        z,
        r_falling,
        color="#d89383",
        linewidth=1.5,
        linestyle=(0, (5, 3)),
        zorder=2,
    )
    ax.plot(z_left, np.sqrt(z_left), color=LOWER_BLUE, linewidth=2.6, zorder=4)
    ax.plot(z_right, np.sqrt(5.0 - z_right), color=UPPER_RED, linewidth=2.6, zorder=4)
    ax.plot(
        [0.0, 2.5],
        [radius, radius],
        color=GUIDE_INK,
        linewidth=0.95,
        linestyle=(0, (2, 2.5)),
        zorder=3,
    )

    sample_z = np.array([0.5, 1.5, 2.5, 3.5, 4.5])
    sample_r = np.minimum(np.sqrt(sample_z), np.sqrt(5.0 - sample_z))
    ax.scatter(
        sample_z,
        sample_r,
        s=38,
        color=RIM_INK,
        edgecolor="white",
        linewidth=0.8,
        zorder=8,
    )
    for value_z, value_r in zip(sample_z, sample_r):
        if np.isclose(value_z, 2.5):
            continue
        ax.annotate(
            f"{value_r:.2f}",
            xy=(value_z, value_r),
            xytext=(0, 9),
            textcoords="offset points",
            ha="center",
            va="bottom",
            fontsize=9.2,
            color="#111111",
            zorder=10,
        )
    ax.annotate(
        "maximum radius\n" + r"$\sqrt{5/2}\approx 1.58$",
        xy=(2.5, radius),
        xytext=(1.25, 1.80),
        ha="center",
        va="center",
        fontsize=9.5,
        color="#111111",
        arrowprops=dict(
            arrowstyle="-|>",
            color=RIM_INK,
            linewidth=0.9,
            shrinkA=2,
            shrinkB=4,
            mutation_scale=9,
        ),
        zorder=10,
    )
    ax.text(
        0.18,
        1.36,
        r"$r=\sqrt{z}$",
        fontsize=12.5,
        color=LOWER_BLUE,
        ha="left",
        va="center",
        zorder=9,
    )
    ax.text(
        4.12,
        1.18,
        r"$r=\sqrt{5-z}$",
        fontsize=12.5,
        color=UPPER_RED,
        ha="left",
        va="center",
        zorder=9,
    )

    ax.set_xlim(-0.12, 5.18)
    ax.set_ylim(0.0, 2.10)
    ax.set_xticks([0.0, 1.0, 2.0, 3.0, 4.0, 5.0])
    ax.set_xticklabels(["0", "1", "2", "3", "4", "5"])
    ax.set_yticks([0.0, 0.5, 1.0, 1.5])
    ax.set_yticklabels(["0", "0.5", "1.0", "1.5"])
    ax.set_xlabel("$z$", fontsize=13, labelpad=3)
    ax.set_ylabel("$r$", fontsize=13, labelpad=2)
    ax.set_box_aspect(0.76)
    style_plane_axes(ax)
    ax.set_title(
        "(d) Horizontal-slice radius versus height",
        fontsize=12.5,
        fontweight="bold",
        pad=8,
    )


def main() -> None:
    """Draw the four-panel figure, save the PNG, and write its Base64 text."""
    ps.style()
    radius = np.sqrt(2.5)
    height = 2.5

    fig = plt.figure(figsize=(12.8, 10.6), facecolor="white")
    grid = GridSpec(
        2,
        2,
        figure=fig,
        left=0.050,
        right=0.982,
        top=0.945,
        bottom=0.060,
        wspace=0.195,
        hspace=0.255,
    )

    lower_residual, upper_residual = add_panel_a(fig, grid[0, 0], radius, height)
    add_panel_b(fig, grid[0, 1], radius, height)
    add_panel_c(fig, grid[1, 0], radius, height)
    add_panel_d(fig, grid[1, 1], radius, height)

    output = Path(__file__).resolve().parent / "part1_figure1.png"
    ps.save(fig, output)
    payload = base64.b64encode(output.read_bytes()).decode("ascii")
    (output.with_suffix(".b64.txt")).write_text(payload, encoding="ascii")
    print("saved", output)
    print("lower residual =", lower_residual)
    print("upper residual =", upper_residual)


if __name__ == "__main__":
    main()
