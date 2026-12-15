"""Plot the sinusoidal cylinder z = sin y and its section in x = 0."""

import base64
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps


def main() -> None:
    """Draw the surface and one contrasting sinusoidal generating curve."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))
    y = np.linspace(-1.5 * np.pi, 1.5 * np.pi, 101)
    x = np.linspace(-2.0, 2.0, 61)
    X, Y = np.meshgrid(x, y)
    Z = np.sin(Y)
    ps.surface(ax, X, Y, Z, alpha=0.56, stride=3)
    cy = np.linspace(-1.5 * np.pi, 1.5 * np.pi, 400)
    ps.curve(ax, np.zeros_like(cy), cy, np.sin(cy),
             color=ps.TRACE_RED, linewidth=1.6)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.09)
    ax.view_init(elev=20, azim=30)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, -1.9, -4.1, 1.25, r"$z=\sin y$", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("max residual", np.max(np.abs(Z - np.sin(Y))))


if __name__ == "__main__":
    main()
