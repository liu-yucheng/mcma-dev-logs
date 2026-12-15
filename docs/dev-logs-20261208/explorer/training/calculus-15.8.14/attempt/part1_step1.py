"""Verify the intersection of the two paraboloids of the exercise.

The exercise asks for a drawing of the enclosed solid.  This module finds the height and the
radius where the two paraboloids meet, and checks that the upper surface stays above the lower
surface over the enclosed disk.
"""
import numpy as np
import sympy


def main() -> None:
    """Print the meeting circle and a sign check of the vertical gap."""
    radial_squared = sympy.symbols("rho2", positive=True)
    lower = radial_squared
    upper = 5 - radial_squared
    meeting = sympy.solve(sympy.Eq(lower, upper), radial_squared)[0]
    print("meeting radius squared:", meeting)
    print("meeting radius:", float(sympy.sqrt(meeting)))
    print("meeting height:", float(meeting))

    radial = np.linspace(0.0, 2.0, 401)
    gap = (5.0 - radial ** 2) - radial ** 2
    print("gap at r = 0:", float(gap[0]))
    print("gap at r = sqrt(2.5):", float(np.interp(np.sqrt(2.5), radial, gap)))
    print("gap changes sign at r =", float(radial[np.argmin(np.abs(gap))]))
    for value in (0.0, 0.5, 1.0, 1.5, 1.58):
        print("r =", value, "lower z =", value ** 2, "upper z =", 5.0 - value ** 2)


if __name__ == "__main__":
    main()
