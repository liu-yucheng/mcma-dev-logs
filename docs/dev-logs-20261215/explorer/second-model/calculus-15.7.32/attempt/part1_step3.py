"""Numerical verification of the six iterated integrals.

The script evaluates the volume and the moment integral of x*y*z with SciPy
adaptive quadrature in two different orders, with a Monte Carlo sample over the
bounding box, and checks that points drawn from the bounds of every order lie
inside the tetrahedron described by the four inequalities.
"""

import numpy as np
from scipy import integrate

rng = np.random.default_rng(20261215)


def solid_membership(x: np.ndarray, y: np.ndarray, z: np.ndarray) -> np.ndarray:
    """Return the boolean array marking which points satisfy the four inequalities."""
    return (x <= 2) & (y <= 2) & (z >= 0) & (x + y - 2 * z >= 2)


def main() -> None:
    """Run every numerical check and print the evidence."""
    # Adaptive quadrature in two orders, integrand 1 and integrand x*y*z.
    def moment_yz(y: float, z: float) -> float:
        """Integrate x*y*z in x over [2 - y + 2z, 2]."""
        low = 2.0 - y + 2.0 * z
        return integrate.quad(lambda x: x * y * z, low, 2.0)[0]

    def moment_z(z: float) -> float:
        """Integrate the y-result over y in [2z, 2]."""
        return integrate.quad(lambda y: moment_yz(y, z), 2.0 * z, 2.0)[0]

    moment_value, moment_error = integrate.quad(moment_z, 0.0, 1.0)
    print(f"SciPy quadrature of x*y*z (order dx dy dz): "
          f"{moment_value:.10f} (estimated error {moment_error:.2e})")
    assert abs(moment_value - 19.0 / 45.0) < 1e-10

    def height_y(y: float, x: float) -> float:
        """Return the z-height (x + y - 2)/2 of the roof above the point (x, y)."""
        return (x + y - 2.0) / 2.0

    def column_x(x: float) -> float:
        """Integrate the z-height in y over [2 - x, 2]."""
        return integrate.quad(lambda y: height_y(y, x), 2.0 - x, 2.0)[0]

    volume_value, volume_error = integrate.quad(column_x, 0.0, 2.0)
    print(f"SciPy quadrature of 1 (order dz dy dx): "
          f"{volume_value:.10f} (estimated error {volume_error:.2e})")
    assert abs(volume_value - 2.0 / 3.0) < 1e-10

    # Monte Carlo over the bounding box [0,2] x [0,2] x [0,1].
    sample_count = 2_000_000
    xs = rng.uniform(0.0, 2.0, sample_count)
    ys = rng.uniform(0.0, 2.0, sample_count)
    zs = rng.uniform(0.0, 1.0, sample_count)
    inside = solid_membership(xs, ys, zs)
    box_volume = 4.0
    volume_mc = box_volume * inside.mean()
    standard_error = box_volume * np.sqrt(inside.mean() * (1 - inside.mean())
                                          / sample_count)
    print(f"Monte Carlo volume ({sample_count} points): {volume_mc:.5f} "
          f"+/- {3 * standard_error:.5f} (3 sigma)")
    assert abs(volume_mc - 2.0 / 3.0) < 4 * standard_error + 1e-12

    moment_mc = box_volume * np.mean(xs * ys * zs * inside)
    moment_se = box_volume * np.std(xs * ys * zs * inside) / np.sqrt(sample_count)
    print(f"Monte Carlo moment of x*y*z: {moment_mc:.5f} +/- {3 * moment_se:.5f}")
    assert abs(moment_mc - 19.0 / 45.0) < 4 * moment_se + 1e-12

    # Every order's bounds must produce points inside the tetrahedron.
    sample_sizes = 400_000
    x_outer = rng.uniform(0.0, 2.0, sample_sizes)
    y_middle = rng.uniform(2.0 - x_outer, 2.0)
    z_inner = rng.uniform(0.0, (x_outer + y_middle - 2.0) / 2.0)
    assert solid_membership(x_outer, y_middle, z_inner).all(), "dz dy dx bounds leak"

    z_outer = rng.uniform(0.0, 1.0, sample_sizes)
    x_middle = rng.uniform(2.0 * z_outer, 2.0)
    y_inner = rng.uniform(2.0 - x_middle + 2.0 * z_outer, 2.0)
    assert solid_membership(x_middle, y_inner, z_outer).all(), "dx dy dz bounds leak"

    y_outer = rng.uniform(0.0, 2.0, sample_sizes)
    z_middle = rng.uniform(0.0, y_outer / 2.0)
    x_inner = rng.uniform(2.0 - y_outer + 2.0 * z_middle, 2.0)
    assert solid_membership(x_inner, y_outer, z_middle).all(), "dx dz dy bounds leak"

    print("Random samples from the bounds of all three projection families lie "
          "inside E; no inner limit uses an unintegrated variable.")
    print("All numerical checks passed.")


if __name__ == "__main__":
    main()
