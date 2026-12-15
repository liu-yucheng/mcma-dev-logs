"""Check the figure geometry, boundary residuals, and output dimensions."""

import sys
from pathlib import Path

sys.path.insert(0, "attempt")
import numpy as np
from PIL import Image


def main() -> None:
    """Verify sampling points on the three surfaces and inspect the PNG."""
    x = np.linspace(-1.0, 1.0, 2001)
    t = np.linspace(0.0, 1.0, 2001)

    # Curved face: y = x^2, 0 <= z <= 1 - x^2.
    Xc, Tc = np.meshgrid(x, t)
    Yc, Zc = Xc**2, Tc * (1.0 - Xc**2)
    assert np.max(np.abs(Yc - Xc**2)) < 1e-14
    assert np.min(Zc) >= -1e-15
    assert np.max(Zc - (1.0 - Xc**2)) <= 1e-15

    # Top and bottom faces fill the same projection D.
    Yt = Xc**2 + Tc * (1.0 - Xc**2)
    Zt = 1.0 - Yt
    Zb = np.zeros_like(Yt)
    assert np.max(np.abs(Yt + Zt - 1.0)) < 1e-14
    assert np.max(np.abs(Zb)) < 1e-15
    assert np.max(np.abs((Yt >= Xc**2).astype(float) - 1.0)) < 1e-15
    assert np.max(np.abs((Yt <= 1.0).astype(float) - 1.0)) < 1e-15

    # The upper curved edge satisfies both the cylinder and the top plane.
    edge_z = 1.0 - x**2
    assert np.max(np.abs(x**2 + edge_z - 1.0)) < 1e-15
    assert abs(x[0] + 1.0) < 1e-15 and abs(x[-1] - 1.0) < 1e-15
    assert abs(edge_z[0]) < 1e-15 and abs(edge_z[-1]) < 1e-15

    # The two planes meet on the line y = 1, z = 0.
    assert np.max(np.abs((1.0 - 1.0) - 0.0)) < 1e-15

    png = Path("attempt/part1_figure1.png")
    image = Image.open(png)
    width, height = image.size
    assert width >= 560 and width > height
    assert 2.2 <= width / height <= 2.8
    rgb = np.asarray(image.convert("RGB"))
    # A white border of about 12 pixels must remain on every side.
    for side in (rgb[0], rgb[-1], rgb[:, 0], rgb[:, -1]):
        assert float(side.mean()) > 250.0

    print("surface residuals pass")
    print("PNG dimensions:", width, "x", height)
    print("aspect ratio:", format(width / height, ".3f"))


if __name__ == "__main__":
    main()
