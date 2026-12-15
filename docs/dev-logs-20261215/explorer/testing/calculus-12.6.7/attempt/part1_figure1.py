"""Plot both branches of the hyperbolic cylinder xy = 1."""

import base64
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps


def main() -> None:
    """Draw two translucent branches and the section in z = 0."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))
    z = np.linspace(-1.5, 1.5, 61)
    xp = np.linspace(0.38, 2.65, 81)
    xn = -xp
    Zp, Xp = np.meshgrid(z, xp)
    Zn, Xn = np.meshgrid(z, xn)
    Yp = 1.0 / Xp
    Yn = 1.0 / Xn
    ps.surface(ax, Xp, Yp, Zp, alpha=0.56, stride=2)
    ps.surface(ax, Xn, Yn, Zn, alpha=0.56, stride=2)
    xs = np.concatenate([np.linspace(0.38, 2.65, 180), np.linspace(-2.65, -0.38, 180)])
    ps.curve(ax, xs, 1.0 / xs, np.zeros_like(xs), color=ps.TRACE_RED, linewidth=1.7)
    ps.fit_3d(ax, [(Xp, Yp, Zp), (Xn, Yn, Zn)], margin=0.10)
    ax.view_init(elev=22, azim=32)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, 1.25, 0.8, 1.35, r"$xy=1$", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("max residual", max(np.max(np.abs(Xp * Yp - 1)), np.max(np.abs(Xn * Yn - 1))))


if __name__ == "__main__":
    main()
