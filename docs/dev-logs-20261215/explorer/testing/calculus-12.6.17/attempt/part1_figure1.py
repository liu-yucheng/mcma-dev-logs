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
    """Draw the ellipsoid 36x^2 + y^2 + 36z^2 = 36 and its central traces."""
    ps.style()
    fig, ax = ps.figure_3d((3.5, 3.2))
    phi = np.linspace(0.0, np.pi, 61)
    th = np.linspace(0.0, 2.0 * np.pi, 101)
    P, T = np.meshgrid(phi, th)
    X = np.sin(P) * np.cos(T)
    Y = 6.0 * np.cos(P)
    Z = np.sin(P) * np.sin(T)
    ps.wireframe(ax, X, Y, Z, stride=2)
    t = np.linspace(0.0, 2.0 * np.pi, 400)
    ps.curve(ax, np.cos(t), np.zeros_like(t), np.sin(t),
             color=ps.TRACE_RED, linewidth=1.7)
    ps.curve(ax, np.zeros_like(t), 6.0 * np.cos(t), np.sin(t),
             color=ps.TRACE_BLUE, linewidth=1.7)
    ps.curve(ax, np.cos(t), 6.0 * np.sin(t), np.zeros_like(t),
             color=ps.TRACE_TEAL, linewidth=1.7)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.09, zoom=1.38)
    ax.view_init(elev=22, azim=32)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, 0.15, 4.2, 1.3, r"$36x^2+y^2+36z^2=36$", fontsize=9.5)
    save_figure(fig)
    print("residual", np.max(np.abs(36 * X ** 2 + Y ** 2 + 36 * Z ** 2 - 36)))


if __name__ == "__main__":
    main()
