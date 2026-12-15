"""Draw the elliptic cone y^2 = x^2 + z^2 / 9 as a 2x2 explanatory figure.

Panel (a) shows the canonical translucent double cone with the y-axis as its
axis. Panel (b) shows the horizontal trace ellipses at y = +-1 and y = +-2.
Panel (c) shows the vertical section z = 0, the pair of lines y = +-x.
Panel (d) shows the vertical section x = 0, the pair of lines z = +-3y.
"""

import base64
import sys
from pathlib import Path

ATTEMPT_DIRECTORY = Path(__file__).resolve().parent
sys.path.insert(0, str(ATTEMPT_DIRECTORY))

import matplotlib.pyplot as plt
import numpy as np
import plot_style as ps


def heading(fig, x, y, text):
    """Place a panel letter and heading outside the panel, top-left aligned."""
    fig.text(x, y, text, ha="left", va="bottom", fontsize=10.5, color=ps.INK)


def cone_mesh(truncation=2.2):
    """Return both nappes of the cone on the common plotting window."""
    angles = np.linspace(0.0, 2.0 * np.pi, 73)
    radii = np.linspace(0.0, truncation, 61)
    angle_grid, radius_grid = np.meshgrid(angles, radii)
    x_surface = radius_grid * np.cos(angle_grid)
    z_surface = 3.0 * radius_grid * np.sin(angle_grid)
    residual = np.abs(radius_grid**2 - x_surface**2 - z_surface**2 / 9.0)
    assert residual.max() < 1e-12
    return x_surface, z_surface, radius_grid


def check_geometry():
    """Verify that every highlighted trace lies on the cone."""
    t = np.linspace(0.0, 2.0 * np.pi, 721)
    residuals = []
    for level in (1.0, 2.0):
        x_trace, z_trace = level * np.cos(t), 3.0 * level * np.sin(t)
        residuals.append(np.abs(level**2 - x_trace**2 - z_trace**2 / 9.0).max())
    s = np.linspace(-2.2, 2.2, 401)
    residuals.append(np.abs(s**2 - s**2 - 0.0).max())
    residuals.append(np.abs(s**2 - 0.0 - (3.0 * s) ** 2 / 9.0).max())
    residuals.append(np.abs(s**2 - 0.0 - (-3.0 * s) ** 2 / 9.0).max())
    print("Maximum trace residual:", max(residuals))
    assert max(residuals) < 1e-12


def panel_a(fig, rect):
    """Panel (a): canonical translucent double cone."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    x_surface, z_surface, radius_grid = cone_mesh()

    for sign in (1.0, -1.0):
        ps.surface(ax, x_surface, sign * radius_grid, z_surface, alpha=0.56,
                   stride=3, zorder=3)

    ps.fit_3d(ax, [(x_surface, radius_grid, z_surface),
                   (x_surface, -radius_grid, z_surface)], margin=0.14, zoom=1.58)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, labelpad=11, zorder=1, signed=True)


def panel_b(fig, rect):
    """Panel (b): horizontal traces y = +-1 and y = +-2 in the xz-plane."""
    ax = fig.add_axes(rect)
    ps.axes_2d(ax, (-6.9, 6.9), (-6.9, 6.9), xlabel="x", ylabel="z")
    t = np.linspace(0.0, 2.0 * np.pi, 361)
    traces = [(1.0, ps.TRACE_RED, 2.0), (2.0, ps.TRACE_BLUE, 1.9)]
    for level, color, width in traces:
        ax.plot(level * np.cos(t), 3.0 * level * np.sin(t), color=color,
                lw=width, zorder=6, solid_capstyle="round")

    semiaxes = [(1.0, 0.0, "1", (-0.14, 0.45), "right"),
                (2.0, 0.0, "2", (-0.18, 0.45), "right"),
                (0.0, 3.0, "3", (0.32, 0.0), "left"),
                (0.0, 6.0, "6", (0.32, 0.0), "left")]
    for px, pz, text, offset, ha in semiaxes:
        ax.scatter([px], [pz], s=12, color=ps.INK, zorder=10)
        ax.text(px + offset[0], pz + offset[1], text, ha=ha, va="center",
                fontsize=9, color=ps.INK, zorder=11)

    ax.text(0.0, 1.15, r"$y = \pm 1$", ha="center", va="center", fontsize=9.5,
            color=ps.TRACE_RED, zorder=12,
            bbox=dict(boxstyle="round,pad=0.10", facecolor="white",
                      edgecolor="none", alpha=0.85))
    ax.text(2.45, 4.55, r"$y = \pm 2$", ha="left", va="center", fontsize=9.5,
            color=ps.TRACE_BLUE, zorder=12)


def panel_c(fig, rect):
    """Panel (c): vertical section z = 0, the two lines y = +-x."""
    ax = fig.add_axes(rect)
    ps.axes_2d(ax, (-2.5, 2.5), (-2.5, 2.5), xlabel="x", ylabel="y")
    s = np.linspace(-2.2, 2.2, 201)
    ax.plot(s, s, color=ps.TRACE_RED, lw=2.0, zorder=6, solid_capstyle="round")
    ax.plot(s, -s, color=ps.TRACE_TEAL, lw=2.0, zorder=6,
            solid_capstyle="round")
    ax.scatter([1.0, -1.0], [1.0, 1.0], s=14, color=ps.INK, zorder=10)
    ax.text(1.62, 1.42, r"$y = x$", ha="left", va="center", fontsize=10,
            color=ps.TRACE_RED)
    ax.text(-1.62, 1.42, r"$y = -x$", ha="right", va="center", fontsize=10,
            color=ps.TRACE_TEAL)


def panel_d(fig, rect):
    """Panel (d): vertical section x = 0, the two lines z = +-3y."""
    ax = fig.add_axes(rect)
    ps.axes_2d(ax, (-2.5, 2.5), (-7.0, 7.0), xlabel="y", ylabel="z")
    s = np.linspace(-2.15, 2.15, 201)
    ax.plot(s, 3.0 * s, color=ps.TRACE_RED, lw=2.0, zorder=6,
            solid_capstyle="round")
    ax.plot(s, -3.0 * s, color=ps.TRACE_TEAL, lw=2.0, zorder=6,
            solid_capstyle="round")
    ax.scatter([1.0, -1.0], [3.0, 3.0], s=14, color=ps.INK, zorder=10)
    ax.text(1.28, 3.25, r"$z = 3y$", ha="left", va="center", fontsize=10,
            color=ps.TRACE_RED, clip_on=False)
    ax.text(-1.28, 3.25, r"$z = -3y$", ha="right", va="center", fontsize=10,
            color=ps.TRACE_TEAL, clip_on=False)


def main() -> None:
    """Build and save the four-panel figure of the cone."""
    ps.style()
    check_geometry()
    fig = plt.figure(figsize=(7.6, 7.5))

    panel_a(fig, [0.02, 0.545, 0.46, 0.405])
    panel_b(fig, [0.555, 0.565, 0.40, 0.375])
    panel_c(fig, [0.03, 0.065, 0.44, 0.37])
    panel_d(fig, [0.56, 0.065, 0.40, 0.37])

    heading(fig, 0.03, 0.968,
            r"(a) Cone $y^2 = x^2 + z^2/9$ with the $y$-axis")
    heading(fig, 0.535, 0.968, r"(b) Horizontal traces $y = \pm 1, \pm 2$")
    heading(fig, 0.03, 0.478, r"(c) Section $z = 0$: the lines $y = \pm x$")
    heading(fig, 0.535, 0.478, r"(d) Section $x = 0$: the lines $z = \pm 3y$")

    output = ATTEMPT_DIRECTORY / "part1_figure1.png"
    ps.save(fig, str(output))
    encoded = base64.b64encode(output.read_bytes()).decode("ascii")
    (ATTEMPT_DIRECTORY / "part1_figure1.b64.txt").write_text(encoded,
                                                             encoding="ascii")
    print(f"Saved {output} ({output.stat().st_size} bytes)")
    print(f"Base64 characters: {len(encoded)}")


if __name__ == "__main__":
    main()
