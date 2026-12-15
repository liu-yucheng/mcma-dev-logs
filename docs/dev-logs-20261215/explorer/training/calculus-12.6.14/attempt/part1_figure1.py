"""Draw the trace wireframe of the ellipsoid 25x^2 + 4y^2 + z^2 = 100."""

import base64
from pathlib import Path
import sys

import numpy as np

sys.path.insert(0, "attempt")
import plot_style as ps


def main() -> None:
    """Create the trace figure and write its Base64 text file."""
    ps.style()
    fig, ax = ps.figure_3d((3.4, 3.1))

    phi = np.linspace(0.0, np.pi, 61)
    theta = np.linspace(0.0, 2.0 * np.pi, 61)
    phi_grid, theta_grid = np.meshgrid(phi, theta, indexing="ij")
    wire_x = 2.0 * np.sin(phi_grid) * np.cos(theta_grid)
    wire_y = 5.0 * np.sin(phi_grid) * np.sin(theta_grid)
    wire_z = 10.0 * np.cos(phi_grid)
    wire_residual = np.max(np.abs(25.0 * wire_x**2 + 4.0 * wire_y**2 + wire_z**2 - 100.0))
    assert wire_residual < 1e-10
    ps.wireframe(ax, wire_x, wire_y, wire_z, stride=2, linewidth=0.42)

    sample = np.linspace(0.0, 2.0 * np.pi, 601)
    red_x, red_y, red_z = 2.0 * np.cos(sample), 5.0 * np.sin(sample), np.zeros_like(sample)
    blue_x, blue_y, blue_z = 2.0 * np.cos(sample), np.zeros_like(sample), 10.0 * np.sin(sample)
    teal_x, teal_y, teal_z = np.zeros_like(sample), 5.0 * np.cos(sample), 10.0 * np.sin(sample)

    for trace_x, trace_y, trace_z in (
        (red_x, red_y, red_z),
        (blue_x, blue_y, blue_z),
        (teal_x, teal_y, teal_z),
    ):
        residual = np.max(np.abs(25.0 * trace_x**2 + 4.0 * trace_y**2 + trace_z**2 - 100.0))
        assert residual < 1e-10
        assert np.count_nonzero(np.isclose(trace_x, 0.0)) + np.count_nonzero(np.isclose(trace_y, 0.0)) + (
            np.count_nonzero(np.isclose(trace_z, 0.0))
        ) >= len(sample)

    ps.curve(ax, red_x, red_y, red_z, color=ps.TRACE_RED, linewidth=1.9)
    ps.curve(ax, blue_x, blue_y, blue_z, color=ps.TRACE_BLUE, linewidth=1.9)
    ps.curve(ax, teal_x, teal_y, teal_z, color=ps.TRACE_TEAL, linewidth=1.9)

    ps.fit_3d(ax, [(wire_x, wire_y, wire_z)], margin=0.12, zoom=1.38)
    ax.view_init(elev=22, azim=30)
    ps.axes_3d(ax, zorder=12, signed=True)

    image_path = Path("attempt/part1_figure1.png")
    ps.save(fig, str(image_path))
    encoded = base64.b64encode(image_path.read_bytes()).decode("ascii")
    Path("attempt/part1_figure1.b64.txt").write_text(encoded + "\n", encoding="ascii")
    print(f"wireframe max residual: {wire_residual:.3e}")
    print(f"saved {image_path} ({image_path.stat().st_size} bytes)")


if __name__ == "__main__":
    main()
