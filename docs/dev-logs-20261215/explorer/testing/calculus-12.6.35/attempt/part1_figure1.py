"""Create a four-panel explanation of the cone (y+1)^2=(x-2)^2+(z-1)^2."""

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
    """Draw the double cone, circular traces, parallel slices, and a line section."""
    ps.style()
    fig = plt.figure(figsize=(8.4, 7.6))
    axa = setup_3d(fig, [0.055, 0.565, 0.40, 0.35])
    axb = fig.add_axes([0.58, 0.57, 0.36, 0.32])
    axc = setup_3d(fig, [0.055, 0.12, 0.40, 0.35])
    axd = fig.add_axes([0.58, 0.12, 0.36, 0.32])
    t = np.linspace(-2.0, 2.0, 61)
    v = np.linspace(0.0, 2.0 * np.pi, 101)
    T, V = np.meshgrid(t, v)
    X = 2.0 + T * np.cos(V)
    Y = -1.0 + T
    Z = 1.0 + T * np.sin(V)
    ps.surface(axa, X, Y, Z, alpha=0.55, stride=3)
    ps.fit_3d(axa, [(X, Y, Z)], margin=0.12, zoom=1.28)
    axa.view_init(elev=22, azim=32)
    ps.axes_3d(axa, signed=True)
    axa.set_box_aspect((1, 1, 1), zoom=1.28)

    tt = np.linspace(0, 2 * np.pi, 400)
    for r, color in ((1.0, ps.TRACE_RED), (2.0, ps.TRACE_BLUE), (3.0, ps.TRACE_TEAL)):
        axb.plot(2.0 + r * np.cos(tt), 1.0 + r * np.sin(tt), color=color, lw=1.5)
    ps.axes_2d(axb, (-1.5, 5.5), (-2.5, 4.5), xlabel="x", ylabel="z", xticks=(-1, 2, 5), yticks=(-2, 1, 4))

    ps.surface(axc, X, Y, Z, alpha=0.26, stride=4)
    for y0, color in ((-0.5, ps.TRACE_RED), (0.0, ps.TRACE_BLUE), (1.0, ps.TRACE_TEAL)):
        r = abs(y0 + 1.0)
        ps.curve(axc, 2.0 + r * np.cos(tt), np.full_like(tt, y0), 1.0 + r * np.sin(tt),
                 color=color, linewidth=1.6, zorder=10)
    ps.fit_3d(axc, [(X, Y, Z)], margin=0.12, zoom=1.28)
    axc.view_init(elev=22, azim=32)
    ps.axes_3d(axc, signed=True)
    axc.set_box_aspect((1, 1, 1), zoom=1.28)

    yy = np.linspace(-2.8, 0.8, 300)
    axd.plot(yy, 1.0 + (yy + 1.0), color=ps.TRACE_RED, lw=1.6)
    axd.plot(yy, 1.0 - (yy + 1.0), color=ps.TRACE_RED, lw=1.6)
    ps.axes_2d(axd, (-3.2, 1.4), (-2.0, 4.0), xlabel="y", ylabel="z", xticks=(-2,), yticks=(-1, 1, 3))

    fig.text(0.25, 0.955, "(a) $(y+1)^2=(x-2)^2+(z-1)^2$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.955, "(b) Circular traces in $x z$ plane for $y=-1,0,1,2$", ha="center", va="center", fontsize=10)
    fig.text(0.25, 0.515, "(c) Slices $y=-0.5,0,1$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.515, "(d) Two ruling lines", ha="center", va="center", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("residual", np.max(np.abs((Y + 1.0) ** 2 - (X - 2.0) ** 2 - (Z - 1.0) ** 2)))


if __name__ == "__main__":
    main()
