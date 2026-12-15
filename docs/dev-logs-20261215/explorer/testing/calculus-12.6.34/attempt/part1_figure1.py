"""Create a four-panel explanation of x=4(y-2)^2+(z-2)^2."""

import base64
import sys
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps


def setup_3d(fig, rect):
    """Create one clean 3D axes in the requested rectangle."""
    ax = fig.add_axes(rect, projection="3d")
    ax.set_axis_off()
    ax.computed_zorder = False
    return ax


def main() -> None:
    """Draw the paraboloid, its trace ellipses, parallel slices, and a section."""
    ps.style()
    fig = plt.figure(figsize=(8.4, 7.6))
    axa = setup_3d(fig, [0.055, 0.565, 0.40, 0.35])
    axb = fig.add_axes([0.58, 0.57, 0.36, 0.32])
    axc = setup_3d(fig, [0.055, 0.12, 0.40, 0.35])
    axd = fig.add_axes([0.58, 0.12, 0.36, 0.32])
    rr = np.linspace(0.0, 1.15, 61)
    v = np.linspace(0.0, 2.0 * np.pi, 101)
    R, V = np.meshgrid(rr, v)
    Y = 2.0 + R * np.cos(V)
    Z = 2.0 + 2.0 * R * np.sin(V)
    X = 4.0 * R ** 2
    ps.surface(axa, X, Y, Z, alpha=0.55, stride=3)
    ps.fit_3d(axa, [(X, Y, Z)], margin=0.12, zoom=1.34)
    axa.view_init(elev=22, azim=32)
    ps.axes_3d(axa, signed=True)
    axa.set_box_aspect((1, 1, 1), zoom=1.34)

    t = np.linspace(0, 2 * np.pi, 400)
    colors = (ps.TRACE_RED, ps.TRACE_BLUE, ps.TRACE_TEAL)
    for k, color in zip((1.0, 4.0, 9.0), colors):
        axb.plot(2.0 + 0.5 * np.sqrt(k) * np.cos(t), 2.0 + np.sqrt(k) * np.sin(t),
                 color=color, lw=1.5, label="$x=%g$" % k)
    axb.legend(loc="upper right", fontsize=7.4, frameon=False, handlelength=1.2)
    ps.axes_2d(axb, (-0.3, 5.4), (-2.0, 6.0), xlabel="y", ylabel="z", xticks=(2, 4), yticks=(2, 4))

    ps.surface(axc, X, Y, Z, alpha=0.26, stride=4)
    for x0, color in ((1.0, ps.TRACE_RED), (4.0, ps.TRACE_TEAL)):
        ry = np.sqrt(x0) / 2.0
        rz = np.sqrt(x0)
        ps.curve(axc, np.full_like(t, x0), 2.0 + ry * np.cos(t), 2.0 + rz * np.sin(t),
                 color=color, linewidth=1.6, zorder=10)
    ps.fit_3d(axc, [(X, Y, Z)], margin=0.12, zoom=1.34)
    axc.view_init(elev=22, azim=32)
    ps.axes_3d(axc, signed=True)
    axc.set_box_aspect((1, 1, 1), zoom=1.34)

    yy = np.linspace(0.9, 3.1, 400)
    axd.plot(yy, 4.0 * (yy - 2.0) ** 2, color=ps.TRACE_BLUE, lw=1.7)
    ps.axes_2d(axd, (0.5, 3.5), (-0.4, 5.0), xlabel="y", ylabel="x", xticks=(1, 2, 3), yticks=(2, 4))

    fig.text(0.25, 0.955, "(a) $x=4(y-2)^2+(z-2)^2$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.955, "(b) Trace family", ha="center", va="center", fontsize=10)
    fig.text(0.25, 0.515, "(c) Slices $x=1,4$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.515, "(d) Section $z=2$", ha="center", va="center", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("residual", np.max(np.abs(X - 4.0 * (Y - 2.0) ** 2 - (Z - 2.0) ** 2)))


if __name__ == "__main__":
    main()
