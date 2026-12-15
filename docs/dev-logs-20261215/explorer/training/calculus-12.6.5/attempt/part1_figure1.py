"""Draw the parabolic cylinder z = 1 - y^2 as a 2x2 explanatory figure.

Panel (a) shows the canonical translucent surface with the wireframe cross
section at x = 0. Panel (b) shows the yz cross-section parabola with its
vertex and intercepts. Panel (c) shows the parallel parabolas at x = -1, 0, 1.
Panel (d) shows straight rulings parallel to the x-axis.
"""

import base64
import sys
from pathlib import Path

sys.path.insert(0, "attempt")

import matplotlib.pyplot as plt
import numpy as np
import plot_style as ps
from mpl_toolkits.mplot3d import proj3d
from mpl_toolkits.mplot3d.art3d import Line3DCollection

Y_HALF = 1.3
Z_LOW = 1.0 - Y_HALF**2
WIRE_ORANGE = "#d9730d"


def tagged_label(ax, x, y, z, text, fontsize=9.0, dx=0, dy=0, ha="left"):
    """Place a 3D label with a small white backing so it stays readable."""
    p = proj3d.proj_transform(x, y, z, ax.get_proj())[:2]
    return ax.annotate(text, xy=p, xytext=(dx, dy), textcoords="offset points",
                       fontsize=fontsize, color=ps.INK, zorder=30, ha=ha,
                       va="center",
                       bbox=dict(boxstyle="round,pad=0.12", facecolor="white",
                                 edgecolor="none", alpha=0.84))


def heading(fig, x, y, text):
    """Place a panel letter and heading outside the panel, top-left aligned."""
    fig.text(x, y, text, ha="left", va="bottom", fontsize=10.5, color=ps.INK)


def new_3d_axes(fig, rect):
    """Create one clean 3D axes for a panel."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    return ax


def surface_grid():
    """Return the mesh of z = 1 - y^2 on the common plotting window."""
    y_values = np.linspace(-Y_HALF, Y_HALF, 91)
    x_values = np.linspace(-1.0, 1.0, 91)
    X, Y = np.meshgrid(x_values, y_values)
    Z = 1.0 - Y**2
    residual = np.abs(Y**2 + Z - 1.0)
    assert residual.max() < 1e-12
    return X, Y, Z


def parabola_at(x_value, y_values):
    """Return the parabolic trace on the surface at the plane x = x_value."""
    x = np.full_like(y_values, float(x_value))
    z = 1.0 - y_values**2
    assert np.abs(y_values**2 + z - 1.0).max() < 1e-12
    return x, y_values, z


def panel_a(fig, rect):
    """Panel (a): surface with the wireframe slice at x = 0 and its trace."""
    ax = new_3d_axes(fig, rect)
    X, Y, Z = surface_grid()
    ps.surface(ax, X, Y, Z, alpha=0.46, stride=4, linewidth=0.36, zorder=3)

    # Wireframe slice inside the parabola at x = 0.
    segments = []
    for y_value in np.linspace(-1.24, 1.24, 11):
        segments.append([(0.0, y_value, Z_LOW),
                         (0.0, y_value, 1.0 - y_value**2)])
    for z_value in np.linspace(-0.55, 0.92, 8):
        half_width = np.sqrt(max(1.0 - z_value, 0.0))
        segments.append([(0.0, -half_width, z_value),
                         (0.0, half_width, z_value)])
    slice_wire = Line3DCollection(segments, colors=WIRE_ORANGE, linewidths=0.55,
                                  alpha=0.85, zorder=6)
    ax.add_collection3d(slice_wire)

    y_line = np.linspace(-Y_HALF, Y_HALF, 181)
    ps.curve(ax, *parabola_at(0.0, y_line), color=ps.TRACE_RED, linewidth=2.2,
             zorder=9)

    ps.fit_3d(ax, [(X, Y, Z)], margin=0.16)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=1, signed=True, labelpad=10)
    tagged_label(ax, 0.0, 1.02, 0.0, r"$x = 0$", dx=8, dy=-2)


def panel_b(fig, rect):
    """Panel (b): the yz cross-section parabola with vertex and intercepts."""
    ax = fig.add_axes(rect)
    y_values = np.linspace(-Y_HALF, Y_HALF, 241)
    z_values = 1.0 - y_values**2
    ps.axes_2d(ax, (-1.55, 1.55), (-0.95, 1.35), xlabel="y", ylabel="z")
    ax.fill_between(y_values, -0.86, z_values, color="#e4e7ff", linewidth=0.0,
                    zorder=1)
    ax.plot(y_values, z_values, color=ps.SURFACE_WIRE, lw=2.1, zorder=6,
            solid_capstyle="round")

    for py, pz in ((0.0, 1.0), (1.0, 0.0), (-1.0, 0.0)):
        ax.scatter([py], [pz], s=16, color=ps.TRACE_RED, zorder=10)
    ax.annotate("vertex $(0, 1)$", xy=(0.0, 1.0), xytext=(10, 14),
                textcoords="offset points", ha="left", va="center", fontsize=9.5)
    ax.annotate("$(1, 0)$", xy=(1.0, 0.0), xytext=(4, -12),
                textcoords="offset points", ha="left", va="top", fontsize=9.5)
    ax.annotate("$(-1, 0)$", xy=(-1.0, 0.0), xytext=(-4, -12),
                textcoords="offset points", ha="right", va="top", fontsize=9.5)
    ax.text(-1.45, 1.10, r"$z = 1 - y^2$", fontsize=10.5, ha="left", va="center",
            color=ps.INK)


def panel_c(fig, rect):
    """Panel (c): parallel parabolic cross-sections at x = -1, 0, 1."""
    ax = new_3d_axes(fig, rect)
    X, Y, Z = surface_grid()
    ps.surface(ax, X, Y, Z, alpha=0.18, stride=6, linewidth=0.24, zorder=3)

    y_line = np.linspace(-Y_HALF, Y_HALF, 181)
    traces = [(-1.0, ps.CURVE_ORANGE, r"$x = -1$", Y_HALF, 10, -8, "left"),
              (0.0, ps.TRACE_RED, r"$x = 0$", Y_HALF, 0, -14, "center"),
              (1.0, ps.TRACE_TEAL, r"$x = 1$", -Y_HALF, -10, 2, "right")]
    for x_value, color, _text, _ya, _dx, _dy, _ha in traces:
        ps.curve(ax, *parabola_at(x_value, y_line), color=color, linewidth=2.1,
                 zorder=9)

    ps.fit_3d(ax, [(X, Y, Z)], margin=0.16)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=1, signed=True, labelpad=10)
    for x_value, _color, text, y_anchor, dx, dy, ha in traces:
        tagged_label(ax, x_value, y_anchor, Z_LOW, text, dx=dx, dy=dy, ha=ha)


def panel_d(fig, rect):
    """Panel (d): straight rulings parallel to the x-axis at selected y."""
    ax = new_3d_axes(fig, rect)
    X, Y, Z = surface_grid()
    ps.surface(ax, X, Y, Z, alpha=0.18, stride=6, linewidth=0.24, zorder=3)

    ruling_y = (-1.0, -0.5, 0.0, 0.5, 1.0)
    label_specs = {
        -1.0: (r"$y = -1$", 1.0, -8, -2, "right"),
        -0.5: (r"$y = -\frac{1}{2}$", 1.0, -8, 2, "right"),
        0.0: (r"$y = 0$", -1.0, 8, 2, "left"),
        0.5: (r"$y = \frac{1}{2}$", -1.0, 8, 2, "left"),
        1.0: (r"$y = 1$", -1.0, 8, -4, "left"),
    }
    for y_value in ruling_y:
        z_value = 1.0 - y_value**2
        assert abs(y_value**2 + z_value - 1.0) < 1e-12
        color = ps.TRACE_RED if abs(abs(y_value) - 1.0) < 1e-12 else WIRE_ORANGE
        ax.plot([-1.0, 1.0], [y_value, y_value], [z_value, z_value], color=color,
                lw=2.0, zorder=9, solid_capstyle="round")

    ps.fit_3d(ax, [(X, Y, Z)], margin=0.16)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=1, signed=True, labelpad=10)
    for y_value in ruling_y:
        z_value = 1.0 - y_value**2
        text, x_anchor, dx, dy, ha = label_specs[y_value]
        tagged_label(ax, x_anchor, y_value, z_value, text, dx=dx, dy=dy, ha=ha)


def main():
    """Build and save the four-panel figure of the surface."""
    ps.style()
    fig = plt.figure(figsize=(7.6, 7.5))

    panel_a(fig, [0.02, 0.545, 0.46, 0.405])
    panel_b(fig, [0.545, 0.585, 0.42, 0.34])
    panel_c(fig, [0.02, 0.055, 0.46, 0.405])
    panel_d(fig, [0.535, 0.055, 0.46, 0.405])

    heading(fig, 0.03, 0.968, r"(a) Surface with wireframe slice at $x = 0$")
    heading(fig, 0.535, 0.968, r"(b) Cross-section in the $yz$-plane")
    heading(fig, 0.03, 0.478, r"(c) Parallel parabolas at $x = -1, 0, 1$")
    heading(fig, 0.535, 0.478, r"(d) Straight rulings parallel to the $x$-axis")

    output_path = Path("attempt/part1_figure1.png")
    ps.save(fig, str(output_path))
    encoded = base64.b64encode(output_path.read_bytes()).decode("ascii")
    Path("attempt/part1_figure1.b64.txt").write_text(encoded, encoding="utf-8",
                                                     newline="\n")
    print(f"Saved {output_path} ({output_path.stat().st_size} bytes)")
    print(f"Base64 characters: {len(encoded)}")


if __name__ == "__main__":
    main()
