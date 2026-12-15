"""Compute the mass and the center of mass for exercise 15.7.39."""
import sympy


def main() -> None:
    """Integrate the density over E under the plane z = 1 + x + y."""
    x, y, z, density = sympy.symbols("x y z rho")
    density = 2
    volume = sympy.integrate(sympy.integrate(sympy.integrate(1, (z, 0, 1 + x + y)),
                                             (y, 0, sympy.sqrt(x))), (x, 0, 1))
    mass = density * volume
    moment_yz = density * sympy.integrate(sympy.integrate(sympy.integrate(x, (z, 0, 1 + x + y)),
                                                          (y, 0, sympy.sqrt(x))), (x, 0, 1))
    moment_xz = density * sympy.integrate(sympy.integrate(sympy.integrate(y, (z, 0, 1 + x + y)),
                                                          (y, 0, sympy.sqrt(x))), (x, 0, 1))
    moment_xy = density * sympy.integrate(sympy.integrate(sympy.integrate(z, (z, 0, 1 + x + y)),
                                                          (y, 0, sympy.sqrt(x))), (x, 0, 1))
    print("volume        ", volume, float(volume))
    print("mass          ", mass, float(mass))
    print("moment yz (Mx)", moment_yz, float(moment_yz))
    print("moment xz (My)", moment_xz, float(moment_xz))
    print("moment xy (Mz)", moment_xy, float(moment_xy))
    print("x bar         ", sympy.nsimplify(moment_yz / mass), float(moment_yz / mass))
    print("y bar         ", sympy.nsimplify(moment_xz / mass), float(moment_xz / mass))
    print("z bar         ", sympy.nsimplify(moment_xy / mass), float(moment_xy / mass))


if __name__ == "__main__":
    main()
