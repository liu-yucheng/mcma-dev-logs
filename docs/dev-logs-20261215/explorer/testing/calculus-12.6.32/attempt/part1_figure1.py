"""Create a four-panel explanation of the two-sheet hyperboloid y^2/4-x^2/4-z^2=1."""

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
    """Draw the surface, a section, slices, and a signed vertical section."""
    ps.style()
    fig = plt.figure(figsize=(8.4, 7.6))
    axa = setup_3d(fig, [0.055, 0.565, 0.40, 0.35])
    axb = fig.add_axes([0.58, 0.57, 0.36, 0.32])
    axc = setup_3d(fig, [0.055, 0.12, 0.40, 0.35])
    axd = fig.add_axes([0.58, 0.12, 0.36, 0.32])
    u = np.linspace(-1.15, 1.15, 61)
    v = np.linspace(0.0, 2.0 * np.pi, 101)
    U, V = np.meshgrid(u, v)
    X = 2.0 * np.sinh(U) * np.cos(V)
    Z = np.sinh(U) * np.sin(V)
    Yp = 2.0 * np.cosh(U)
    Yn = -Yp
    for Y in (Yp, Yn):
        ps.surface(axa, X, Y, Z, alpha=0.55, stride=3)
    ps.fit_3d(axa, [(X, Yp, Z), (X, Yn, Z)], margin=0.12, zoom=1.30)
    axa.view_init(elev=22, azim=32)
    ps.axes_3d(axa, signed=True)
    axa.set_box_aspect((1, 1, 1), zoom=1.30)

    xx = np.linspace(-2.6, 2.6, 400)
    yb = np.sqrt(xx ** 2 + 4.0)
    axb.plot(xx, yb, color=ps.TRACE_RED, lw=1.7)
    axb.plot(xx, -yb, color=ps.TRACE_RED, lw=1.7)
    ps.axes_2d(axb, (-3.0, 3.0), (-4.0, 4.0), xlabel="x", ylabel="y", xticks=(-2, 2), yticks=(-4, 4))

    for Y in (Yp, Yn):
        ps.surface(axc, X, Y, Z, alpha=0.24, stride=4)
    slice_specs = ((3.0, ps.TRACE_RED), (4.0, ps.TRACE_TEAL))
    t = np.linspace(0, 2 * np.pi, 360)
    for yy, color in slice_specs:
        for sign in (1.0, -1.0):
            rx = np.sqrt(yy ** 2 - 4.0)
            rz = rx / 2.0
            ps.curve(axc, rx * np.cos(t), np.full_like(t, sign * yy), rz * np.sin(t),
                     color=color, linewidth=1.6, zorder=10)
    ps.fit_3d(axc, [(X, Yp, Z), (X, Yn, Z)], margin=0.12, zoom=1.30)
    axc.view_init(elev=22, azim=32)
    ps.axes_3d(axc, signed=True)
    axc.set_box_aspect((1, 1, 1), zoom=1.30)

    zz = np.linspace(-2.3, 2.3, 400)
    yd = 2.0 * np.sqrt(zz ** 2 + 1.0)
    axd.plot(yd, zz, color=ps.TRACE_BLUE, lw=1.7)
    axd.plot(-yd, zz, color=ps.TRACE_BLUE, lw=1.7)
    ps.axes_2d(axd, (-4.0, 4.0), (-3.0, 3.0), xlabel="y", ylabel="z", xticks=(-2, 2), yticks=(-2, 2))

    fig.text(0.25, 0.955, "(a) $y^2-x^2-4z^2=4$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.955, "(b) Section $z=0$", ha="center", va="center", fontsize=10)
    fig.text(0.25, 0.515, "(c) Slices $y=\pm3,\pm4$", ha="center", va="center", fontsize=10)
    fig.text(0.76, 0.515, "(d) Section $x=0$", ha="center", va="center", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("residuals", np.max(np.abs(Yp ** 2 / 4 - X ** 2 / 4 - Z ** 2 - 1)),
          np.max(np.abs(Yn ** 2 / 4 - X ** 2 / 4 - Z ** 2 - 1)))


if __name__ == "__main__":
    main()
