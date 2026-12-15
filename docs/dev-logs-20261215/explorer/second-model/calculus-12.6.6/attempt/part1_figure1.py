"""Figure 1: the parabolic cylinder y = z^2.

The figure answers one question: what does the surface y = z^2 look like, and
how do the generating parabola and its rulings generate it?

The panel shows a filled translucent blue-violet patch of the surface with a
fine dark mesh, the red generating parabola y = z^2 in the plane x = 0 (the
symmetric mid-plane of the missing coordinate x), and four teal rulings
parallel to the x-axis through points of that parabola.
"""

import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import plot_style as ps  # noqa: E402

OUT = HERE / "part1_figure1.png"

ps.style()

# Patch of the surface y = z^2.
LX = 2.0
LZ = 1.7
x_line = np.linspace(-LX, LX, 61)
z_line = np.linspace(-LZ, LZ, 49)
X, Z = np.meshgrid(x_line, z_line)
Y = Z ** 2

# Generating parabola in the plane x = 0 (the symmetric mid-plane of x).
z_gen = np.linspace(-LZ, LZ, 240)
gen_x = np.zeros_like(z_gen)
gen_y = z_gen ** 2
gen_z = z_gen

# Rulings parallel to the x-axis through points of the generating parabola.
RULINGS = (-1.5, -0.8, 0.8, 1.5)

# Quality check: every highlighted curve lies on the surface to machine
# precision.
assert np.abs(gen_y - gen_z ** 2).max() == 0.0, "the generating parabola is off the surface"
for c in RULINGS:
    ends_y = np.array([c ** 2, c ** 2])
    ends_z = np.array([c, c])
    assert np.abs(ends_y - ends_z ** 2).max() == 0.0, "a ruling is off the surface"

fig, ax = ps.figure_3d((3.4, 3.1))

for c in RULINGS:
    ps.curve(
        ax,
        np.array([-LX, LX]),
        np.array([c ** 2, c ** 2]),
        np.array([c, c]),
        color=ps.TRACE_TEAL,
        linewidth=1.2,
        zorder=4,
    )

ps.surface(ax, X, Y, Z, alpha=0.56, stride=3, zorder=3)
ps.curve(ax, gen_x, gen_y, gen_z, color=ps.TRACE_RED, linewidth=2.0, zorder=9)

ps.fit_3d(ax, [(X, Y, Z), (gen_x, gen_y, gen_z)], margin=0.10, zoom=1.26)
ax.view_init(elev=22, azim=30)
ps.axes_3d(ax, reach=(2.05, 1.55, 1.85), zorder=1, signed=True)
ps.label_3d(ax, 0.0, 2.80, -1.95, "$y = z^{2}$", dx=8, dy=2)

ps.save(fig, OUT, pad=12)

import base64  # noqa: E402

b64 = base64.b64encode(OUT.read_bytes()).decode("ascii")
(HERE / "part1_figure1.b64.txt").write_text(b64, encoding="ascii")
print(OUT)
print("png bytes:", OUT.stat().st_size)
