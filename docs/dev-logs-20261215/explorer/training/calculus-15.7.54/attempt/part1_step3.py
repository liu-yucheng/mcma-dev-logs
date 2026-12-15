"""Verify V(E) and the numerator by slicing E at a fixed height z."""

import numpy as np
import sympy as sp
from scipy import integrate


def main() -> None:
    """Use horizontal disk slices as an independent check of the volume and moment."""
    z = sp.symbols("z", real=True)
    radius_squared = 1 - z
    slice_area = sp.pi * radius_squared
    slice_second_moment = sp.pi * radius_squared**2 / 2

    volume_by_slices = sp.integrate(slice_area, (z, 0, 1))
    numerator_by_slices = sp.integrate(z * slice_second_moment, (z, 0, 1))
    average_by_slices = sp.simplify(numerator_by_slices / volume_by_slices)

    assert sp.simplify(volume_by_slices - sp.pi / 2) == 0
    assert sp.simplify(numerator_by_slices - sp.pi / 24) == 0
    assert sp.simplify(average_by_slices - sp.Rational(1, 12)) == 0

    volume_numeric, volume_error = integrate.quad(
        lambda height: np.pi * (1.0 - height),
        0.0,
        1.0,
        epsabs=1e-13,
        epsrel=1e-13,
    )
    numerator_numeric, numerator_error = integrate.quad(
        lambda height: np.pi * height * (1.0 - height) ** 2 / 2.0,
        0.0,
        1.0,
        epsabs=1e-13,
        epsrel=1e-13,
    )
    average_numeric = numerator_numeric / volume_numeric

    assert abs(volume_numeric - np.pi / 2.0) < 1e-13
    assert abs(numerator_numeric - np.pi / 24.0) < 1e-13
    assert abs(average_numeric - 1.0 / 12.0) < 1e-12

    print("At height z, the cross-section is a disk with radius^2 = 1 - z.")
    print("Slice area = pi (1 - z).")
    print("Slice integral of x^2 + y^2 = pi (1 - z)^2 / 2.")
    print(f"V(E) by slices = {volume_by_slices}")
    print(f"Numerator by slices = {numerator_by_slices}")
    print(f"Average by slices = {average_by_slices}")
    print(f"V(E) numerical = {volume_numeric:.15f}, error = {volume_error:.3e}")
    print(
        "Numerator numerical = "
        f"{numerator_numeric:.15f}, error = {numerator_error:.3e}"
    )
    print(f"Average numerical = {average_numeric:.15f}")


if __name__ == "__main__":
    main()
