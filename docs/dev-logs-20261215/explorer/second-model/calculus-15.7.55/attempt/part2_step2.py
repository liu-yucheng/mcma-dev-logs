"""Independent numerical evaluation of the maximum value of the triple integral.

Three numerical methods, none of which reuses the symbolic routes:

1. SciPy adaptive triple quadrature (tplquad) in the order dz, then dy, then dx over
   the projected bounds of the ellipsoid.
2. A midpoint Riemann sum on a fine tensor grid over the bounding box with an
   indicator mask for the ellipsoid.
3. A Monte Carlo estimate with a fresh generator seed.

All three must agree with the exact value 8*pi/(15*sqrt(6)).
"""

import numpy as np
from scipy.integrate import tplquad

EXACT = 8 * np.pi / (15 * np.sqrt(6.0))


def ellipsoid_quadrature() -> float:
    """Integrate f over the ellipsoid with SciPy adaptive quadrature, order z, y, x."""
    def integrand(z: float, y: float, x: float) -> float:
        """Evaluate the integrand in tplquad argument order (inner variable first)."""
        return 1 - x**2 - 2 * y**2 - 3 * z**2

    y_bound = lambda x: np.sqrt((1 - x**2) / 2)  # noqa: E731
    z_bound = lambda x, y: np.sqrt(max((1 - x**2 - 2 * y**2) / 3, 0.0))  # noqa: E731
    value, error = tplquad(
        integrand,
        -1.0, 1.0,
        lambda x: -y_bound(x), y_bound,
        lambda x, y: -z_bound(x, y), z_bound,
        epsabs=1e-12, epsrel=1e-12,
    )
    print(f"     tplquad                = {value:.12f}  (estimated abs error {error:.2e})")
    return value


def midpoint_riemann_sum(n_x: int = 420, n_y: int = 320, n_z: int = 260) -> float:
    """Integrate f over the ellipsoid with a masked midpoint rule on a tensor grid."""
    xs = np.linspace(-1.0, 1.0, n_x, endpoint=False) + 0.5 * (2.0 / n_x)
    ys = np.linspace(-1 / np.sqrt(2), 1 / np.sqrt(2), n_y, endpoint=False) + 0.5 * (2 / (np.sqrt(2) * n_y))
    zs = np.linspace(-1 / np.sqrt(3), 1 / np.sqrt(3), n_z, endpoint=False) + 0.5 * (2 / (np.sqrt(3) * n_z))
    dx = xs[1] - xs[0]
    dy = ys[1] - ys[0]
    dz = zs[1] - zs[0]
    grid = np.stack(np.meshgrid(xs, ys, zs, indexing="ij"), axis=-1)
    x, y, z = grid[..., 0], grid[..., 1], grid[..., 2]
    mask = x**2 + 2 * y**2 + 3 * z**2 <= 1.0
    values = np.where(mask, 1 - x**2 - 2 * y**2 - 3 * z**2, 0.0)
    value = float(values.sum() * dx * dy * dz)
    print(f"     midpoint sum {n_x}x{n_y}x{n_z}  = {value:.12f}")
    return value


def monte_carlo(samples: int = 4_000_000, seed: int = 55011) -> float:
    """Integrate f over the ellipsoid by rejection sampling in its bounding box."""
    rng = np.random.default_rng(seed)
    box_low = np.array([-1.0, -1 / np.sqrt(2.0), -1 / np.sqrt(3.0)])
    box_high = -box_low
    pts = rng.uniform(box_low, box_high, size=(samples, 3))
    mask = pts[:, 0] ** 2 + 2 * pts[:, 1] ** 2 + 3 * pts[:, 2] ** 2 <= 1.0
    f_vals = 1 - pts[:, 0] ** 2 - 2 * pts[:, 1] ** 2 - 3 * pts[:, 2] ** 2
    box_volume = float(np.prod(box_high - box_low))
    value = box_volume * float(np.mean(np.where(mask, f_vals, 0.0)))
    print(f"     Monte Carlo {samples:>9d}  = {value:.6f}")
    return value


def main() -> None:
    """Run all three numerical methods and compare against the exact value."""
    print("=== part2_step2: independent numerical evaluation ===")
    print(f"     exact value            = {EXACT:.12f}")
    results = {
        "tplquad": ellipsoid_quadrature(),
        "midpoint": midpoint_riemann_sum(),
        "monte carlo": monte_carlo(),
    }
    for name, value in results.items():
        deviation = abs(value - EXACT)
        print(f"     |{name} - exact|        = {deviation:.3e}")
        assert deviation < 5e-3, f"numerical method {name} disagrees with the exact value"
    print("=== all numerical methods agree with the exact value ===")


if __name__ == "__main__":
    main()
