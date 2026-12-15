"""Plot the surface from its traces and highlight representative trace curves."""

import base64
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps


def save_figure(fig) -> None:
    """Save the PNG and write its Base64 text file."""
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")


def main() -> None:
    """Draw the hyperboloid 4x^2 - 16y^2 + z^2 = 16 and central traces."""
    ps.style()
    fig, ax = ps.figure_3d((3.5, 3.2))
    u = np.linspace(-0.95, 0.95, 61)
    v = np.linspace(0.0, 2.0 * np.pi, 101)
    U, V = np.meshgrid(u, v)
    X = 2.0 * np.cosh(U) * np.cos(V)
    Y = np.sinh(U)
    Z = 4.0 * np.cosh(U) * np.sin(V)
    ps.wireframe(ax, X, Y, Z, stride=2)
    t = np.linspace(0.0, 2.0 * np.pi, 400)
    ps.curve(ax, 2.0 * np.cos(t), np.zeros_like(t), 4.0 * np.sin(t),
             color=ps.TRACE_RED, linewidth=1.7)
    uu = np.linspace(-0.95, 0.95, 220)
    for sign in (1.0, -1.0):
        ps.curve(ax, sign * 2.0 * np.cosh(uu), np.sinh(uu), np.zeros_like(uu),
                 color=ps.TRACE_BLUE, linewidth=1.7)
        ps.curve(ax, np.zeros_like(uu), np.sinh(uu), sign * 4.0 * np.cosh(uu),
                 color=ps.TRACE_TEAL, linewidth=1.7)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.09, zoom=1.36)
    ax.view_init(elev=22, azim=31)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, 2.3, 0.5, 3.1, r"$4x^2-16y^2+z^2=16$", fontsize=9.5)
    save_figure(fig)
    print("residual", np.max(np.abs(4 * X ** 2 - 16 * Y ** 2 + Z ** 2 - 16)))


if __name__ == "__main__":
    main()
