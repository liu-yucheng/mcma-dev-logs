"""Draw a 2x2 explanatory figure for the hyperbolic paraboloid y = z^2 - x^2/2.

Panel (a) shows the translucent saddle with its three central traces. Panels (b),
(c), and (d) isolate those traces in coordinate planes with a shared color code.
"""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
from PIL import Image

ATTEMPT_DIR = Path(__file__).resolve().parent
sys.path.insert(0, str(ATTEMPT_DIR))
import plot_style as ps

# One color for each section, used on the 3D surface and in its 2D panel.
TRACE_Y0 = "#d9730d"
TRACE_Z0 = "#138a8a"
TRACE_X0 = "#d12f2f"


def draw_saddle(ax, X, Z, Y):
    """Draw the translucent saddle with y vertical, its traces, and axes.

    The plotting coordinates are (x, z, y), so the plotted vertical axis is y.
    This is the usual textbook view of a saddle that opens up along z and down
    along x. The horizontal plane y = 0 then appears horizontal on the page.
    """
    ax.set_axis_off()
    ax.computed_zorder = False
    ps.surface(
        ax,
        X,
        Z,
        Y,
        face=ps.SURFACE_FACE,
        alpha=0.44,
        stride=3,
        wire=ps.SURFACE_WIRE,
        linewidth=0.30,
        zorder=3,
    )

    axial = np.linspace(-2.05, 2.05, 241)
    transverse = axial / np.sqrt(2.0)
    # Horizontal trace y = 0: the two lines z = +/- x / sqrt(2).
    ps.curve(ax, axial, transverse, np.zeros_like(axial),
             color=TRACE_Y0, linewidth=2.15, zorder=18)
    ps.curve(ax, axial, -transverse, np.zeros_like(axial),
             color=TRACE_Y0, linewidth=2.15, zorder=18)
    # Vertical section z = 0: y = -x^2 / 2.
    vertical_z0 = np.linspace(-2.05, 2.05, 241)
    ps.curve(ax, vertical_z0, np.zeros_like(vertical_z0), -vertical_z0**2 / 2.0,
             color=TRACE_Z0, linewidth=2.05, zorder=19)
    # Vertical section x = 0: y = z^2.
    vertical_x0 = np.linspace(-1.75, 1.75, 241)
    ps.curve(ax, np.zeros_like(vertical_x0), vertical_x0, vertical_x0**2,
             color=TRACE_X0, linewidth=2.05, zorder=19)

    ax.set_xlim(-2.45, 2.45)
    ax.set_ylim(-2.05, 2.05)
    ax.set_zlim(-2.45, 3.25)
    ax.set_box_aspect((1.0, 0.837, 1.163), zoom=1.22)
    ax.view_init(elev=25, azim=-56)

    ps.axes_3d(ax, names=("x", "z", "y"), reach=(2.12, 1.82, 2.72),
               labelpad=10, zorder=30)
    ps.point(ax, 0.0, 0.0, 0.0, size=9.0)
    return ax


def draw_horizontal_trace(ax):
    """Draw the y = 0 trace as the crossing lines z = +/- x/sqrt(2)."""
    x_values = np.linspace(-2.65, 2.65, 401)
    z_values = x_values / np.sqrt(2.0)
    ax.plot(x_values, z_values, color=TRACE_Y0, lw=2.25, zorder=5,
            solid_capstyle="round")
    ax.plot(x_values, -z_values, color=TRACE_Y0, lw=2.25, zorder=5,
            solid_capstyle="round")
    ps.axes_2d(ax, (-2.4, 2.4), (-2.4, 2.4), xlabel="x", ylabel="z",
               xticks=(-2, -1, 1, 2), yticks=(-2, -1, 1, 2))
    ax.text(1.02, 1.73, r"$z=\dfrac{x}{\sqrt{2}}$", color=TRACE_Y0,
            fontsize=11.5, ha="left", va="center", zorder=20)
    ax.text(0.86, -1.84, r"$z=-\dfrac{x}{\sqrt{2}}$", color=TRACE_Y0,
            fontsize=11.5, ha="left", va="center", zorder=20)
    return ax


def draw_section_z0(ax):
    """Draw the z = 0 section, the downward parabola y = -x^2/2."""
    x_values = np.linspace(-2.4, 2.4, 501)
    y_values = -x_values**2 / 2.0
    ax.plot(x_values, y_values, color=TRACE_Z0, lw=2.35, zorder=5,
            solid_capstyle="round")
    ps.axes_2d(ax, (-2.4, 2.4), (-3.1, 1.7), xlabel="x", ylabel="y",
               xticks=(-2, -1, 1, 2), yticks=(-2, -1, 1))
    ax.text(0.62, 0.82, r"$y=-\dfrac{x^2}{2}$", color=TRACE_Z0,
            fontsize=12.0, ha="left", va="center", zorder=20)
    return ax


def draw_section_x0(ax):
    """Draw the x = 0 section, the upward parabola y = z^2."""
    z_values = np.linspace(-2.4, 2.4, 501)
    y_values = z_values**2
    ax.plot(z_values, y_values, color=TRACE_X0, lw=2.35, zorder=5,
            solid_capstyle="round")
    ps.axes_2d(ax, (-2.4, 2.4), (-1.7, 3.1), xlabel="z", ylabel="y",
               xticks=(-2, -1, 1, 2), yticks=(-1, 1, 2))
    ax.text(0.36, 2.50, r"$y=z^2$", color=TRACE_X0,
            fontsize=12.0, ha="left", va="center", zorder=20)
    return ax


def main():
    """Build the composite figure and refresh its PNG and Base64 copies."""
    ps.style()

    x_values = np.linspace(-2.05, 2.05, 83)
    z_values = np.linspace(-1.75, 1.75, 83)
    X, Z = np.meshgrid(x_values, z_values)
    Y = Z**2 - X**2 / 2.0

    residual = X**2 + 2.0 * Y - 2.0 * Z**2
    assert np.max(np.abs(residual)) < 1e-12

    fig = plt.figure(figsize=(8.7, 9.25))
    left, right, top, bottom = 0.060, 0.985, 0.912, 0.045
    wspace, hspace = 0.16, 0.22
    grid = fig.add_gridspec(
        2,
        2,
        left=left,
        right=right,
        top=top,
        bottom=bottom,
        wspace=wspace,
        hspace=hspace,
    )
    column_width = (right - left) / (2.0 + wspace)
    row_height = (top - bottom) / (2.0 + hspace)
    heading_x = (left, left + column_width * (1.0 + wspace))
    heading_y = (top + 0.011, top - row_height * (1.0 + hspace) + 0.011)

    ax_a = fig.add_subplot(grid[0, 0], projection="3d")
    ax_b = fig.add_subplot(grid[0, 1])
    ax_c = fig.add_subplot(grid[1, 0])
    ax_d = fig.add_subplot(grid[1, 1])

    draw_saddle(ax_a, X, Z, Y)
    draw_horizontal_trace(ax_b)
    draw_section_z0(ax_c)
    draw_section_x0(ax_d)

    headings = (
        (0, 0, "(a) Translucent saddle with central traces"),
        (1, 0, "(b) Horizontal trace: $y=0$"),
        (0, 1, "(c) Vertical section: $z=0$"),
        (1, 1, "(d) Vertical section: $x=0$"),
    )
    for column, row, text in headings:
        fig.text(heading_x[column], heading_y[row], text,
                 ha="left", va="bottom", fontsize=10.5, color=ps.INK)

    output_path = ATTEMPT_DIR / "part1_figure1.png"
    ps.save(fig, str(output_path), pad=18)
    plt.close("all")

    width, height = Image.open(output_path).size
    base64_path = ATTEMPT_DIR / "part1_figure1.b64.txt"
    base64_path.write_text(
        base64.b64encode(output_path.read_bytes()).decode("ascii"),
        encoding="ascii",
    )
    print("Maximum surface residual:", float(np.max(np.abs(residual))))
    print("3D axis limits:",
          tuple(round(v, 3) for v in ax_a.get_xlim()),
          tuple(round(v, 3) for v in ax_a.get_ylim()),
          tuple(round(v, 3) for v in ax_a.get_zlim()))
    print("Saved:", output_path.name, "size:", (width, height))


if __name__ == "__main__":
    main()
