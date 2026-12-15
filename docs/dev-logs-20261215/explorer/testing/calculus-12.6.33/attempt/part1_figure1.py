"""Create a four-panel explanation of x^2+(y-2)^2/4+(z-3)^2=1."""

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
    """Draw the ellipsoid, an equatorial section, slices, and a meridian section."""
    ps.style()
    fig = plt.figure(figsize=(8.4, 7.6))
    axa = setup_3d(fig, [0.055, 0.565, 0.40, 0.35])
    axb = fig.add_axes([0.58, 0.57, 0.36, 0.32])
    axc = setup_3d(fig, [0.055, 0.12, 0.40, 0.35])
    axd = fig.add_axes([0.58, 0.12, 0.36, 0.32])
    phi = np.linspace(0.0, np.pi, 61)
    th = np.linspace(0.0, 2.0 * np.pi, 101)
    P, T = np.meshgrid(phi, th)
    X = np.sin(P) * np.cos(T)
    Y = 2.0 + 2.0 * np.cos(P)
    Z = 3.0 + np.sin(P) * np.sin(T)
    ps.surface(axa, X, Y, Z, alpha=0.55, stride=3)
    ps.fit_3d(axa, [(X, Y, Z)], margin=0.12, zoom=1.32)
    axa.view_init(elev=22, azim=32)
    ps.axes_3d(axa, signed=True)
    axa.set_box_aspect((1, 1, 1), zoom=1.32)

    t = np.linspace(0, 2 * np.pi, 400)
    axb.plot(np.cos(t), 2.0 + 2.0 * np.sin(t), color=ps.TRACE_RED, lw=1.7)
    ps.axes_2d(axb, (-1.6, 1.6), (-0.8, 4.8), xlabel="x", ylabel="y", xticks=(-1, 1), yticks=(2, 4))

    ps.surface(axc, X, Y, Z, alpha=0.26, stride=4)
    for y0, color in ((2.0, ps.TRACE_RED), (1.0, ps.TRACE_TEAL), (3.0, ps.TRACE_TEAL)):
        r = np.sqrt(1.0 - ((y0 - 2.0) ** 2) / 4.0)
        ps.curve(axc, r * np.cos(t), np.full_like(t, y0), 3.0 + r * np.sin(t),
                 color=color, linewidth=1.6, zorder=10)
    ps.fit_3d(axc, [(X, Y, Z)], margin=0.12, zoom=1.32)
    axc.view_init(elev=22, azim=32)
    ps.axes_3d(axc, signed=True)
    axc.set_box_aspect((1, 1, 1), zoom=1.32)

    axd.plot(2.0 + 2.0 * np.cos(t), 3.0 + np.sin(t), color=ps.TRACE_BLUE, lw=1.7)
    ps.axes_2d(axd, (-0.8, 4.8), (1.4, 4.6), xlabel="y", ylabel="z", xticks=(2, 4), yticks=(2, 3, 4))

    fig.text(0.25, 0.955, "(a) Ellipsoid centered at $(0,2,3)$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.955, "(b) Section $z=3$", ha="center", va="center", fontsize=10)
    fig.text(0.25, 0.515, "(c) Slices $y=1,2,3$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.515, "(d) Section $x=0$", ha="center", va="center", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("residual", np.max(np.abs(X ** 2 + ((Y - 2) ** 2) / 4 + (Z - 3) ** 2 - 1)))


if __name__ == "__main__":
    main()
