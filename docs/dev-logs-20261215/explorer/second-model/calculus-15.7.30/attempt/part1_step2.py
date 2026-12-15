"""Independent numerical verification (SciPy nquad and NumPy Monte Carlo)."""

import numpy as np
from scipy import integrate

rng = np.random.default_rng(20261215)
target_v = 36 * np.pi
target_m = 162 * np.pi


def f(y, x):
    return 2 * np.sqrt(9.0 - y * y)  # inner dz length: full diameter


def g(z, x):
    return 2 * np.sqrt(9.0 - z * z)  # inner dy length: full diameter


# Volumes by three different iterated orders (each = area of inner 2D region x length 4).
v1 = integrate.nquad(f, [[-3, 3], [-2, 2]])[0]          # dz dy dx
v2 = integrate.nquad(g, [[-3, 3], [-2, 2]])[0]          # dy dz dx
v3 = integrate.dblquad(lambda z, y: 4.0, -3, 3,
                       lambda y: -np.sqrt(9 - y * y),
                       lambda y: np.sqrt(9 - y * y))[0]  # dx dy dz
for name, v in (("dzdydx", v1), ("dydzdx", v2), ("dxdydz", v3)):
    assert abs(v - target_v) < 1e-8, (name, v)
    print(f"VOLUME {name}: {v:.10f} vs {target_v:.10f}  OK")

# Moment of y^2+z^2 by two dblquad passes over the disk-slice description:
# inner z between +-sqrt(9-y^2) (y inner to dblquad), x constant outer.
m_y2 = integrate.dblquad(lambda y, x: 2.0 * y * y * np.sqrt(9.0 - y * y),
                         -2, 2, lambda x: -3.0, lambda x: 3.0)[0]
m_z2 = integrate.dblquad(lambda y, x: (2.0 / 3.0) * (9.0 - y * y) ** 1.5,
                         -2, 2, lambda x: -3.0, lambda x: 3.0)[0]
mom = m_y2 + m_z2
print(f"dblquad pieces: y^2 term {m_y2:.6f}, z^2 term {m_z2:.6f}")
assert abs(mom - target_m) < 1e-7, mom
print(f"MOMENT: {mom:.8f} vs {target_m:.8f}  OK")

# Monte Carlo over the bounding box [-2,2]x[-3,3]x[-3,3].
n = 4_000_000
px = rng.uniform(-2, 2, n)
py = rng.uniform(-3, 3, n)
pz = rng.uniform(-3, 3, n)
inside = (py * py + pz * pz) <= 9.0
box = 4.0 * 6.0 * 6.0
frac = inside.mean()
v_mc = box * frac
m_mc = box * np.mean((py * py + pz * pz) * inside)
se_v = box * np.sqrt(frac * (1 - frac) / n)
assert abs(v_mc - target_v) < 4 * se_v + 0.05, (v_mc, target_v)
assert abs(m_mc - target_m) < 0.35, (m_mc, target_m)
print(f"MONTE CARLO n={n}: V={v_mc:.3f} (se {se_v:.3f}), moment={m_mc:.3f}  OK")
print("ALL NUMERICAL CHECKS PASS")
