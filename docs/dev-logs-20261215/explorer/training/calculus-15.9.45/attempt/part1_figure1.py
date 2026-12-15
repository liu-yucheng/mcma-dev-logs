"""Draw the bumpy sphere as a four-panel composite figure.

Panel (a) keeps the boxed CAS-style 3D surface with a unit-sphere ghost.
Panel (b) shows the equatorial cross-section at phi = pi / 2.
Panel (c) shows the meridional section at theta = pi / 12.
Panel (d) plots the meridional radial profile r(phi) on a Cartesian grid.
"""

import base64
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

import plot_style as ps

OUTPUT_PNG = Path(__file__).with_name("part1_figure1.png")
OUTPUT_BASE64 = Path(__file__).with_name("part1_figure1.b64.txt")

BUMP_AMPLITUDE = 0.2
MERIDIAN_THETA = np.pi / 12.0


def build_surface() -> tuple[np.ndarray, np.ndarray, np.ndarray]:
    """Return Cartesian coordinates of the bumpy sphere on a fine grid."""
    theta = np.linspace(0.0, 2.0 * np.pi, 241)
    phi = np.linspace(0.0, np.pi, 121)
    theta_grid, phi_grid = np.meshgrid(theta, phi)
    radius = (
        1.0
        + BUMP_AMPLITUDE
        * np.sin(6.0 * theta_grid)
        * np.sin(5.0 * phi_grid)
    )
    x = radius * np.sin(phi_grid) * np.cos(theta_grid)
    y = radius * np.sin(phi_grid) * np.sin(theta_grid)
    z = radius * np.cos(phi_grid)
    return x, y, z


def style_cas_3d(ax) -> None:
    """Apply the boxed CAS frame style used by the original figure."""
    ax.set_axis_on()
    for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
        axis.pane.set_facecolor((1.0, 1.0, 1.0, 1.0))
        axis.pane.set_edgecolor("#a8a8a8")
        axis.pane.fill = False
        axis._axinfo["grid"]["color"] = (1.0, 1.0, 1.0, 0.0)
        axis._axinfo["grid"]["linewidth"] = 0.0
        axis._axinfo["axisline"]["color"] = (0.35, 0.35, 0.35, 1.0)
    ax.tick_params(labelsize=7.0, pad=-2, colors="#333333")


def draw_3d_panel(fig, slot) -> None:
    """Panel (a): CAS bumpy sphere with a dashed unit-sphere ghost."""
    ax = fig.add_subplot(slot, projection="3d")
    ax.computed_zorder = False
    x, y, z = build_surface()
    ps.cas_surface(ax, x, y, z, stride=3)

    # Dashed great circles of the unit sphere give the base radius rho = 1.
    t = np.linspace(0.0, 2.0 * np.pi, 361)
    zero = np.zeros_like(t)
    for xs, ys, zs in (
        (np.cos(t), np.sin(t), zero),
        (np.cos(t), zero, np.sin(t)),
        (zero, np.cos(t), np.sin(t)),
    ):
        ax.plot(xs, ys, zs, color="#555555", lw=0.9, dashes=(4, 3),
                alpha=0.60, zorder=20)

    style_cas_3d(ax)
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_zlim(-1.4, 1.4)
    ax.set_xticks([-1.0, 0.0, 1.0])
    ax.set_yticks([-1.0, 0.0, 1.0])
    ax.set_zticks([-1.0, 0.0, 1.0])
    ax.set_xticklabels(["-1", "0", "1"])
    ax.set_yticklabels(["-1", "0", "1"])
    ax.set_zticklabels(["-1", "0", "1"])
    for tick in (
        ax.get_xticklabels() + ax.get_yticklabels() + ax.get_zticklabels()
    ):
        tick.set_clip_on(False)
        tick.set_fontsize(8.0)
        tick.set_color("#333333")
    ax.set_box_aspect((1.0, 1.0, 1.0), zoom=0.84)
    ax.view_init(elev=22, azim=30)
    ax.set_xlabel("$x$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_ylabel("$y$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_zlabel("$z$", fontsize=8, labelpad=-7, color="#333333")
    ax.set_title("(a) Bumpy sphere (CAS view); dashed: unit sphere $\\rho=1$",
                 fontsize=10.5, pad=-2)


def polar_grid_style(ax) -> None:
    """Use light gray polar grid lines and a thin outer circle."""
    ax.set_axisbelow(True)
    ax.grid(True, color="#d2d2d2", linewidth=0.6)
    ax.spines["polar"].set_color("#8a8a8a")
    ax.spines["polar"].set_linewidth(0.8)


def draw_equatorial_panel(fig, slot) -> None:
    """Panel (b): polar cross-section at phi = pi / 2."""
    ax = fig.add_subplot(slot, projection="polar")
    theta = np.linspace(0.0, 2.0 * np.pi, 1441)
    radius = 1.0 + BUMP_AMPLITUDE * np.sin(6.0 * theta)

    ax.plot(theta, np.ones_like(theta), color="#6f6f6f", lw=1.1,
            dashes=(4, 3), zorder=2)
    ax.fill(theta, radius, color="#9db9e8", alpha=0.18, zorder=1)
    ax.plot(theta, radius, color="#1f3d8f", lw=2.2, zorder=4)

    theta_max = np.pi / 12.0 + np.arange(6) * np.pi / 3.0
    theta_min = np.pi / 4.0 + np.arange(6) * np.pi / 3.0
    ax.scatter(theta_max, np.full(theta_max.shape, 1.2), color="#b22c2c",
               s=20, zorder=6)
    ax.scatter(theta_min, np.full(theta_min.shape, 0.8), color="#c25a12",
               s=20, zorder=6)

    ax.set_rmax(1.62)
    ax.set_rticks([0.8, 1.0, 1.2])
    ax.set_yticklabels([])
    ax.set_thetagrids(
        np.arange(0.0, 360.0, 45.0),
        labels=[f"{int(angle)}°" for angle in np.arange(0.0, 360.0, 45.0)],
        fontsize=8,
    )
    polar_grid_style(ax)

    ax.annotate(
        "outer lobe\n$r = 1.2$",
        xy=(np.pi / 12.0, 1.2),
        xytext=(np.deg2rad(42.0), 1.44),
        fontsize=8.8,
        color="#8e1f1f",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#8e1f1f", lw=0.8),
        zorder=8,
    )
    ax.annotate(
        "inner valley\n$r = 0.8$",
        xy=(np.pi / 4.0, 0.8),
        xytext=(np.deg2rad(46.0), 0.42),
        fontsize=8.8,
        color="#9a430a",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#9a430a", lw=0.8),
        zorder=8,
    )
    ax.set_title("(b) Equatorial section at $\\phi=\\pi/2$:\n"
                 "$r(\\theta)=1+0.2\\sin 6\\theta$ (dashed: $\\rho=1$)",
                 fontsize=10.5, pad=14)


def draw_meridian_polar_panel(fig, slot) -> None:
    """Panel (c): meridional cross-section at theta = pi / 12."""
    ax = fig.add_subplot(slot, projection="polar")
    ax.set_theta_zero_location("N")
    ax.set_theta_direction(-1)

    psi = np.linspace(0.0, 2.0 * np.pi, 1441)
    phi = np.where(psi <= np.pi, psi, 2.0 * np.pi - psi)
    radius = 1.0 + BUMP_AMPLITUDE * np.sin(5.0 * phi)

    ax.plot(psi, np.ones_like(psi), color="#6f6f6f", lw=1.1,
            dashes=(4, 3), zorder=2)
    ax.fill(psi, radius, color="#f0c49b", alpha=0.28, zorder=1)
    ax.plot(psi, radius, color="#a34a0a", lw=2.2, zorder=4)

    phi_max = np.array([np.pi / 10.0, np.pi / 2.0, 9.0 * np.pi / 10.0])
    phi_min = np.array([3.0 * np.pi / 10.0, 7.0 * np.pi / 10.0])
    psi_max = np.concatenate((phi_max, 2.0 * np.pi - phi_max))
    psi_min = np.concatenate((phi_min, 2.0 * np.pi - phi_min))
    ax.scatter(psi_max, np.full(psi_max.shape, 1.2), color="#b22c2c",
               s=18, zorder=6)
    ax.scatter(psi_min, np.full(psi_min.shape, 0.8), color="#c25a12",
               s=18, zorder=6)

    ax.set_rmax(1.62)
    ax.set_rticks([0.8, 1.0, 1.2])
    ax.set_yticklabels([])
    ax.set_xticks([0.0, np.pi / 2.0, np.pi, 1.5 * np.pi])
    ax.set_xticklabels([])
    polar_grid_style(ax)

    ax.text(0.0, 0.46, "north\n$\\phi=0$", ha="center", va="center",
            fontsize=8.6, color="#333333",
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.85,
                      pad=1.2), zorder=9)
    ax.text(np.pi, 0.46, "south\n$\\phi=\\pi$", ha="center", va="center",
            fontsize=8.6, color="#333333",
            bbox=dict(facecolor="white", edgecolor="none", alpha=0.85,
                      pad=1.2), zorder=9)

    ax.annotate(
        "max $r = 1.2$",
        xy=(np.pi / 2.0, 1.2),
        xytext=(np.deg2rad(42.0), 1.36),
        fontsize=8.8,
        color="#8e1f1f",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#8e1f1f", lw=0.8),
        zorder=9,
    )
    ax.annotate(
        "min $r = 0.8$",
        xy=(3.0 * np.pi / 10.0, 0.8),
        xytext=(3.0 * np.pi / 10.0, 0.38),
        fontsize=8.8,
        color="#9a430a",
        ha="center",
        va="center",
        arrowprops=dict(arrowstyle="-", color="#9a430a", lw=0.8),
        zorder=9,
    )
    ax.set_title("(c) Meridional section at $\\theta=\\pi/12$:\n"
                 "$r(\\phi)=1+0.2\\sin 5\\phi$ (dashed: $\\rho=1$)",
                 fontsize=10.5, pad=14)


def draw_profile_panel(fig, slot) -> None:
    """Panel (d): Cartesian plot of r(phi) from the north to the south pole."""
    ax = fig.add_subplot(slot)
    ax.set_axisbelow(True)
    ax.grid(True, color="#e0e0e0", linewidth=0.6)

    phi = np.linspace(0.0, np.pi, 1001)
    radius = 1.0 + BUMP_AMPLITUDE * np.sin(5.0 * phi)
    ax.plot(phi, radius, color="#a34a0a", lw=2.2, zorder=4)
    ax.axhline(1.0, color="#6f6f6f", lw=1.0, dashes=(4, 3), zorder=2)
    ax.axhline(1.2, color="#d9a1a1", lw=0.8, dashes=(2, 3), zorder=2)
    ax.axhline(0.8, color="#e0b48d", lw=0.8, dashes=(2, 3), zorder=2)

    phi_max = np.array([np.pi / 10.0, np.pi / 2.0, 9.0 * np.pi / 10.0])
    phi_min = np.array([3.0 * np.pi / 10.0, 7.0 * np.pi / 10.0])
    for value in np.concatenate((phi_max, phi_min)):
        ax.axvline(value, color="#e3e3e3", lw=0.7, zorder=1)
    ax.scatter(phi_max, np.full(phi_max.shape, 1.2), color="#b22c2c",
               s=26, zorder=6)
    ax.scatter(phi_min, np.full(phi_min.shape, 0.8), color="#c25a12",
               s=26, zorder=6)

    ax.set_xlim(0.0, np.pi)
    ax.set_ylim(0.62, 1.38)
    ax.set_xticks([0.0, np.pi / 2.0, np.pi])
    ax.set_xticklabels(["$0$", "$\\pi/2$", "$\\pi$"], fontsize=9)
    ax.set_yticks([0.8, 1.0, 1.2])
    ax.set_yticklabels(["$0.8$", "$1.0$", "$1.2$"], fontsize=9)
    ax.set_xlabel("$\\phi$ (north $\\to$ south)", fontsize=10)
    ax.set_ylabel("$r$", fontsize=11)
    ax.tick_params(colors="#333333", length=3)
    for spine in ax.spines.values():
        spine.set_color("#999999")
        spine.set_linewidth(0.8)

    ax.annotate("max $r = 1.2$", xy=(np.pi / 2.0, 1.2),
                xytext=(np.pi / 2.0, 1.305), fontsize=8.8,
                color="#8e1f1f", ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color="#8e1f1f", lw=0.8),
                zorder=9)
    ax.annotate("min $r = 0.8$", xy=(3.0 * np.pi / 10.0, 0.8),
                xytext=(3.0 * np.pi / 10.0, 0.705), fontsize=8.8,
                color="#9a430a", ha="center", va="center",
                arrowprops=dict(arrowstyle="-", color="#9a430a", lw=0.8),
                zorder=9)
    ax.set_title("(d) Radial profile $r$ vs $\\phi$:\n"
                 "$r(\\phi)=1+0.2\\sin 5\\phi$",
                 fontsize=10.5, pad=8)


def main() -> None:
    """Create the four-panel figure and write its PNG and Base64 files."""
    ps.style()
    fig = plt.figure(figsize=(10.4, 10.2))
    grid = fig.add_gridspec(
        2,
        2,
        left=0.035,
        right=0.965,
        top=0.935,
        bottom=0.045,
        wspace=0.16,
        hspace=0.24,
    )

    draw_3d_panel(fig, grid[0, 0])
    draw_equatorial_panel(fig, grid[0, 1])
    draw_meridian_polar_panel(fig, grid[1, 0])
    draw_profile_panel(fig, grid[1, 1])

    fig.savefig(OUTPUT_PNG, dpi=200, facecolor="white", bbox_inches="tight",
                pad_inches=0.12)
    plt.close(fig)
    image_bytes = OUTPUT_PNG.read_bytes()
    OUTPUT_BASE64.write_text(base64.b64encode(image_bytes).decode("ascii"),
                             encoding="ascii")
    print(f"Saved {OUTPUT_PNG} ({len(image_bytes)} bytes)")
    print(f"Saved {OUTPUT_BASE64}")


if __name__ == "__main__":
    main()
