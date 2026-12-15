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
    """Draw the hyperbolic paraboloid y = z^2 - x^2 with three traces."""
    ps.style()
    fig, ax = ps.figure_3d((3.5, 3.2))
    x = np.linspace(-1.35, 1.35, 71)
    z = np.linspace(-1.35, 1.35, 71)
    X, Z = np.meshgrid(x, z)
    Y = Z ** 2 - X ** 2
    ps.wireframe(ax, X, Y, Z, stride=2)
    t = np.linspace(-1.35, 1.35, 220)
    ps.curve(ax, t, np.zeros_like(t), t, color=ps.TRACE_RED, linewidth=1.7)
    ps.curve(ax, t, np.zeros_like(t), -t, color=ps.TRACE_RED, linewidth=1.7)
    ps.curve(ax, np.zeros_like(t), t ** 2, t, color=ps.TRACE_BLUE, linewidth=1.8)
    ps.curve(ax, t, -t ** 2, np.zeros_like(t), color=ps.TRACE_TEAL, linewidth=1.8)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.10, zoom=1.50)
    ax.view_init(elev=22, azim=32)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, 1.0, -0.6, 1.7, r"$y=z^2-x^2$", fontsize=9.5)
    save_figure(fig)
    print("residual", np.max(np.abs(Y - Z ** 2 + X ** 2)))


if __name__ == "__main__":
    main()
