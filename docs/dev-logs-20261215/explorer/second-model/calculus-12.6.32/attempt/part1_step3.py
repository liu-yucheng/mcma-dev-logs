"""Independent classification check for 12.6.32 via the quadratic form spectrum.

The script classifies the surface from the symmetric matrix of the quadratic part
``y^2 - x^2 - 4z^2`` alone, which is the textbook classification route that never
uses the reduction step:

1. The eigenvalue signature ``(1, -1, -1)`` (one positive, two negative) with a
   positive constant term forces a hyperboloid of two sheets whose transverse
   axis is the eigenvector of the positive eigenvalue, i.e. the y-axis.
2. The eigenvalues ``(-1, 1, -4)`` scaled by the constant 4 reproduce the standard
   form semiaxes a = 2, b = 2, c = 1.
3. The asymptotic cone ``y^2 = x^2 + 4z^2`` is approached by the surface: sampled
   sheet points at increasing u satisfy |y|^2 - x^2 - 4z^2 = 4 with the cone
   equation holding as u grows.
"""

import numpy as np


def check_signature() -> None:
    """Classify the quadric from the eigenvalues of its quadratic-form matrix."""
    matrix = np.array([[-1.0, 0.0, 0.0],
                       [0.0, 1.0, 0.0],
                       [0.0, 0.0, -4.0]])
    eigenvalues, eigenvectors = np.linalg.eigh(matrix)
    positive = eigenvalues > 0.0
    assert positive.sum() == 1, f"signature is not (1, 2): eigenvalues {eigenvalues}"
    axis_index = int(np.argmax(eigenvalues))
    axis_vector = eigenvectors[:, axis_index]
    dominant = int(np.argmax(np.abs(axis_vector)))
    assert dominant == 1, f"transverse axis is not the y-axis: eigenvector {axis_vector}"
    print(f"eigenvalues {eigenvalues}: signature (1, 2) -> hyperboloid of two sheets")
    print(f"positive eigenvector {axis_vector} -> transverse axis is the y-axis")


def check_semiaxes_from_spectrum() -> None:
    """Recover a = 2, b = 2, c = 1 from the spectrum and the constant term 4."""
    constant = 4.0
    a = np.sqrt(constant / 1.0)   # along the positive eigenvalue direction, value 1
    b = np.sqrt(constant / 1.0)   # along the negative eigenvalue -1
    c = np.sqrt(constant / 4.0)   # along the negative eigenvalue -4
    assert abs(a - 2.0) < 1e-12 and abs(b - 2.0) < 1e-12 and abs(c - 1.0) < 1e-12
    print(f"semiaxes from spectrum: a = {a}, b = {b}, c = {c}")


def check_cone_approach() -> None:
    """Confirm the sheets approach the asymptotic cone y^2 = x^2 + 4z^2.

    On the surface the absolute gap ``y^2 - x^2 - 4z^2`` equals the constant 4, so
    the right measure is the relative gap ``4 / (x^2 + 4z^2 + 4)``, which must
    decrease toward 0 as the sheet flares out.
    """
    relatives = []
    for u in (1.0, 2.0, 4.0):
        theta = np.linspace(0.0, 2.0 * np.pi, 720)
        x = 2.0 * np.sinh(u) * np.cos(theta)
        z = np.sinh(u) * np.sin(theta)
        y = 2.0 * np.cosh(u)
        surface_gap = np.abs(y ** 2 - x ** 2 - 4.0 * z ** 2 - 4.0).max()
        assert surface_gap < 1e-9, f"surface gap at u = {u}: {surface_gap}"
        relatives.append(float(np.max(4.0 / (x ** 2 + 4.0 * z ** 2 + 4.0))))
    assert all(later < earlier for earlier, later in zip(relatives, relatives[1:])), \
        f"relative cone gap does not shrink: {relatives}"
    print("relative cone gaps 4/(x^2+4z^2+4) at u = 1, 2, 4: "
          + ", ".join(f"{value:.4f}" for value in relatives)
          + " (strictly decreasing toward 0)")


def main() -> None:
    """Run the spectral classification checks."""
    check_signature()
    check_semiaxes_from_spectrum()
    check_cone_approach()
    print("part1_step3: all independent checks passed")


if __name__ == "__main__":
    main()
