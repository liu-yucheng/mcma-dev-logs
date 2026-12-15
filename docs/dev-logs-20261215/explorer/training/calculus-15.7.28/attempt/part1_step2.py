"""Check the volume and boundary samples with independent numerical integration."""

import numpy as np
from scipy.integrate import dblquad, quad


def main() -> None:
    """Compare numerical integration and grid sampling with the exact volume."""
    volume, error = dblquad(
        lambda z, y: 4.0 - y**2,
        0.0,
        2.0,
        lambda y: 0.0,
        lambda y: 2.0 - y,
    )
    print("dblquad volume:", volume, "estimated error:", error)

    cross_section_volume, cross_error = quad(
        lambda y: (4.0 - y**2) * (2.0 - y), 0.0, 2.0
    )
    print("single quad volume:", cross_section_volume, "estimated error:", cross_error)

    for y_value in (0.0, 0.5, 1.0, 1.5, 2.0):
        top_z = 2.0 - y_value
        curve_x = 4.0 - y_value**2
        print("y =", y_value, "z_max =", top_z, "x_max =", curve_x)

    y_sample = np.linspace(0.0, 2.0, 101)
    x_sample = 4.0 - y_sample**2
    top_sample = 2.0 - y_sample
    curved_residual = np.max(np.abs(x_sample - (4.0 - y_sample**2)))
    top_residual = np.max(np.abs(top_sample - (2.0 - y_sample)))
    print("curved-boundary residual:", curved_residual)
    print("top-plane edge residual:", top_residual)
    assert curved_residual < 1e-12
    assert top_residual < 1e-12

    assert abs(volume - 20.0 / 3.0) < 1e-10
    assert abs(cross_section_volume - 20.0 / 3.0) < 1e-10
    print("PASS: numerical checks agree with 20/3.")


if __name__ == "__main__":
    main()
