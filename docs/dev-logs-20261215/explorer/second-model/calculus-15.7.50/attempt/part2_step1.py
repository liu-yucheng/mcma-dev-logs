"""Verify the moments and the center of mass of E with SymPy and numerics.

Moments about the coordinate planes are M_yz = int x rho dV,
M_xz = int y rho dV, and M_xy = int z rho dV.  Expected exact values:
M_yz = 171 pi / 128, M_xz = 63 pi / 8, M_xy = 21/2, m = 56/5, hence
(xbar, ybar, zbar) = (855 pi / 7168, 315 pi / 448, 15/16).

Integration strategy: do the inner x-integral symbolically first, multiply
by the z-height sqrt(9-y^2) (or (9-y^2)/2 for M_xy), and finish with a 1-D
integral in y.  The direct triple integrals were also confirmed, but the
inner-first path keeps the SymPy work fast.
"""

import numpy as np
import sympy as sp
from scipy.integrate import tplquad

X, Y, Z = sp.symbols("x y z", real=True, nonnegative=True)
RHO = X**2 + Y**2
Z_TOP = sp.sqrt(9 - Y**2)


def exact_moments() -> dict:
    """Return the exact SymPy moments and the exact center of mass."""
    inner_x_rho = sp.integrate(RHO, (X, 0, Y / 3))
    inner_x_x = sp.integrate(X * RHO, (X, 0, Y / 3))
    inner_x_y = sp.integrate(Y * RHO, (X, 0, Y / 3))
    inner_z = sp.integrate(Z, (Z, 0, Z_TOP))
    print("int_0^{y/3} (x^2+y^2) dx      =", sp.simplify(inner_x_rho))
    print("int_0^{y/3} x (x^2+y^2) dx    =", sp.simplify(inner_x_x))
    print("int_0^{y/3} y (x^2+y^2) dx    =", sp.simplify(inner_x_y))
    print("int_0^{sqrt(9-y^2)} z dz      =", sp.simplify(inner_z))
    mass = sp.simplify(sp.integrate(inner_x_rho * Z_TOP, (Y, 0, 3),
                                    meijerg=False))
    moment_yz = sp.simplify(sp.integrate(inner_x_x * Z_TOP, (Y, 0, 3),
                                         meijerg=False))
    moment_xz = sp.simplify(sp.integrate(inner_x_y * Z_TOP, (Y, 0, 3),
                                         meijerg=False))
    moment_xy = sp.simplify(sp.integrate(inner_x_rho * inner_z, (Y, 0, 3),
                                         meijerg=False))
    xbar = sp.simplify(moment_yz / mass)
    ybar = sp.simplify(moment_xz / mass)
    zbar = sp.simplify(moment_xy / mass)
    values = {
        "m": mass, "M_yz": moment_yz, "M_xz": moment_xz, "M_xy": moment_xy,
        "xbar": xbar, "ybar": ybar, "zbar": zbar,
    }
    for name, value in values.items():
        print(f"{name} = {value} = {sp.N(value, 10)}")
    return values


def numerical_moments() -> dict:
    """Return the moments from scipy tplquad with the same bounds."""
    def integrate(f):
        """Integrate f(x, y, z) over E with tplquad (outermost y)."""
        value, _ = tplquad(
            lambda x_inner, z_mid, y_outer: f(x_inner, y_outer, z_mid),
            0.0, 3.0,
            lambda y_outer: 0.0,
            lambda y_outer: np.sqrt(9.0 - y_outer**2),
            lambda y_outer, z_mid: 0.0,
            lambda y_outer, z_mid: y_outer / 3.0,
        )
        return value

    values = {
        "m": integrate(lambda x, y, z: x**2 + y**2),
        "M_yz": integrate(lambda x, y, z: x * (x**2 + y**2)),
        "M_xz": integrate(lambda x, y, z: y * (x**2 + y**2)),
        "M_xy": integrate(lambda x, y, z: z * (x**2 + y**2)),
    }
    values["xbar"] = values["M_yz"] / values["m"]
    values["ybar"] = values["M_xz"] / values["m"]
    values["zbar"] = values["M_xy"] / values["m"]
    for name, value in values.items():
        print(f"numeric {name} = {value:.9f}")
    return values


def monte_carlo_center(samples: int = 6_000_000, seed: int = 157) -> None:
    """Estimate the center of mass with seeded uniform sampling in a box."""
    rng = np.random.default_rng(seed)
    box = np.column_stack(
        [rng.uniform(0.0, 1.0, samples), rng.uniform(0.0, 3.0, samples),
         rng.uniform(0.0, 3.0, samples)]
    )
    inside = (
        (box[:, 0] <= box[:, 1] / 3.0)
        & (box[:, 1] ** 2 + box[:, 2] ** 2 <= 9.0)
    )
    points = box[inside]
    density = points[:, 0] ** 2 + points[:, 1] ** 2
    weights = density / density.sum()
    center = np.average(points, axis=0, weights=weights)
    print("Monte Carlo center of mass =", np.round(center, 5))
    assert abs(center[0] - 0.3747) < 0.01
    assert abs(center[1] - 2.2089) < 0.01
    assert abs(center[2] - 0.9375) < 0.01


def main() -> None:
    """Run exact, quadrature, and sampling checks and cross-compare."""
    exact = exact_moments()
    expected = {
        "m": sp.Rational(56, 5), "M_yz": 171 * sp.pi / 128,
        "M_xz": 63 * sp.pi / 8, "M_xy": sp.Rational(21, 2),
        "xbar": 855 * sp.pi / 7168, "ybar": 315 * sp.pi / 448,
        "zbar": sp.Rational(15, 16),
    }
    for name, value in expected.items():
        assert sp.simplify(exact[name] - value) == 0, f"{name} mismatch"
    numeric = numerical_moments()
    for name in ("m", "M_yz", "M_xz", "M_xy"):
        assert abs(numeric[name] - float(expected[name].evalf())) < 1e-7, name
    for name in ("xbar", "ybar", "zbar"):
        assert abs(numeric[name] - float(expected[name].evalf())) < 1e-7, name
    # Consistency of the defining relations xbar*m = M_yz and so on.
    for coordinate, moment in (("xbar", "M_yz"), ("ybar", "M_xz"),
                               ("zbar", "M_xy")):
        product = sp.simplify(exact[coordinate] * exact["m"])
        assert sp.simplify(product - exact[moment]) == 0
    monte_carlo_center()
    print("center-of-mass checks agree: (855*pi/7168, 315*pi/448, 15/16)")
    print("rounded to three decimals: "
          f"({float(expected['xbar'].evalf()):.3f}, "
          f"{float(expected['ybar'].evalf()):.3f}, "
          f"{float(expected['zbar'].evalf()):.3f})")


if __name__ == "__main__":
    main()
