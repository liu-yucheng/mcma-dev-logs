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
    """Draw the elliptic paraboloid z = -4x^2 - 9y^2 and three trace families."""
    ps.style()
    fig, ax = ps.figure_3d((3.5, 3.2))
    x = np.linspace(-0.90, 0.90, 61)
    y = np.linspace(-0.60, 0.60, 61)
    X, Y = np.meshgrid(x, y)
    Z = -4.0 * X ** 2 - 9.0 * Y ** 2
    ps.wireframe(ax, X, Y, Z, stride=2)
    th = np.linspace(0.0, 2.0 * np.pi, 300)
    k = -3.0
    rx = np.sqrt(-k / 4.0)
    ry = np.sqrt(-k / 9.0)
    ps.curve(ax, rx * np.cos(th), ry * np.sin(th), np.full_like(th, k),
             color=ps.TRACE_RED, linewidth=1.8)
    yy = np.linspace(-0.60, 0.60, 180)
    ps.curve(ax, np.zeros_like(yy), yy, -9.0 * yy ** 2,
             color=ps.TRACE_BLUE, linewidth=1.8)
    xx = np.linspace(-0.90, 0.90, 180)
    ps.curve(ax, xx, np.zeros_like(xx), -4.0 * xx ** 2,
             color=ps.TRACE_TEAL, linewidth=1.8)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.10, zoom=1.45)
    ax.view_init(elev=20, azim=32)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, 0.62, 0.34, -2.1, r"$z=-4x^2-9y^2$", fontsize=9.5)
    save_figure(fig)
    print("residual", np.max(np.abs(Z + 4.0 * X ** 2 + 9.0 * Y ** 2)))


if __name__ == "__main__":
    main()
