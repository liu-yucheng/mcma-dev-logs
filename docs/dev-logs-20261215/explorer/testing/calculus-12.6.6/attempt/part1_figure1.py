"""Plot the parabolic cylinder y = z^2 and its mid-plane section."""

import base64
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps


def main() -> None:
    """Draw the translucent surface and highlight the generating parabola."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))
    x = np.linspace(-1.45, 1.45, 61)
    z = np.linspace(-1.75, 1.75, 81)
    X, Z = np.meshgrid(x, z)
    Y = Z ** 2
    ps.surface(ax, X, Y, Z, alpha=0.56, stride=2)
    curve_z = np.linspace(-1.75, 1.75, 220)
    ps.curve(ax, np.zeros_like(curve_z), curve_z ** 2, curve_z,
             color=ps.TRACE_TEAL, linewidth=1.7)
    ps.fit_3d(ax, [(X, Y, Z)], margin=0.10)
    ax.view_init(elev=20, azim=32)
    ps.axes_3d(ax, signed=True)
    ps.label_3d(ax, -1.0, 2.2, 1.2, r"$y=z^2$", fontsize=10)
    out = HERE / "part1_figure1.png"
    ps.save(fig, str(out))
    (HERE / "part1_figure1.b64.txt").write_text(
        base64.b64encode(out.read_bytes()).decode("ascii"), encoding="ascii")
    print("max residual", np.max(np.abs(Y - Z ** 2)))


if __name__ == "__main__":
    main()
