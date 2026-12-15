"""Build the four-panel classification figure for 12.6.32.

Panel (a) shows the filled two-sheet hyperboloid with its vertices marked.
Panel (b) shows the generating cross-section ``x = 0``, the hyperbola
``y^2/4 - z^2 = 1`` drawn in the yz-plane with y horizontal, together with its
asymptotes ``z = ±y/2``. Panel (c) overlays the horizontal traces ``y = ±3`` and
``y = ±4`` on a pale wireframe to show how the sheets flare into ellipses whose
x-semiaxis is twice the z-semiaxis. Panel (d) overlays the vertical sections
``z = 0`` and ``x = 0`` to show the pair of hyperbolas that generates the sheets.

Each panel is rendered to a temporary dot-prefixed PNG, the four are stitched
into ``part1_figure1.png`` with panel letters, and the temporary files are
removed. The script then writes the base64 payload to
``part1_figure1.png.b64.txt`` for the standalone HTML page.
"""

import base64
from pathlib import Path

import numpy as np

import plot_style as ps

HERE = Path(__file__).resolve().parent
U_MAX = float(np.arccosh(2.4))
CAMERA = dict(elev=22, azim=30)
AXIS_REACH = (5.0, 5.3, 2.6)


def sheet_arrays(u_max: float, count_u: int, count_theta: int):
    """Return the (x, y, z) grids of the positive and the negative sheet."""
    u_values = np.linspace(0.0, u_max, count_u)
    theta_values = np.linspace(0.0, 2.0 * np.pi, count_theta)
    u_grid, theta_grid = np.meshgrid(u_values, theta_values, indexing="ij")
    x = 2.0 * np.sinh(u_grid) * np.cos(theta_grid)
    z = np.sinh(u_grid) * np.sin(theta_grid)
    y_plus = 2.0 * np.cosh(u_grid)
    return (x, y_plus, z), (x, -y_plus, z)


def trace_ellipse(k: float, count: int = 181):
    """Return the x, y, z coordinates of the trace ``y = k`` on both sheets."""
    theta = np.linspace(0.0, 2.0 * np.pi, count)
    semi_x = np.sqrt(k ** 2 - 4.0)
    x = semi_x * np.cos(theta)
    z = (semi_x / 2.0) * np.sin(theta)
    return (x, np.full_like(x, k), z), (x, np.full_like(x, -k), z)


def panel_filled(path: Path) -> None:
    """Render panel (a): the filled canonical surface with marked vertices."""
    plus, minus = sheet_arrays(U_MAX, 57, 88)
    fig, ax = ps.figure_3d(rect=(0.03, 0.05, 0.94, 0.90))
    ax.view_init(**CAMERA)
    ps.surface(ax, *plus, alpha=0.56, stride=3)
    ps.surface(ax, *minus, alpha=0.56, stride=3)
    vertices = (np.array([0.0, 0.0]), np.array([2.0, -2.0]), np.array([0.0, 0.0]))
    ps.fit_3d(ax, [plus, minus, vertices], margin=0.10)
    ps.axes_3d(ax, reach=AXIS_REACH, zorder=1)
    ps.point(ax, 0.0, 2.0, 0.0, "$2$", dx=12, dy=6, size=12)
    ps.point(ax, 0.0, -2.0, 0.0, "$-2$", dx=14, dy=2, size=12)
    ps.save(fig, path)


def panel_section(path: Path) -> None:
    """Render panel (b): the generating hyperbola in the plane x = 0."""
    # Symmetric u range: y = 2 cosh u is even and z = sinh u is odd, so one
    # pass draws each branch as a full connected curve through its vertex,
    # with the upper and the lower arms both present.
    u_values = np.linspace(-float(np.arccosh(2.5)), float(np.arccosh(2.5)), 401)
    y_branch = 2.0 * np.cosh(u_values)
    z_branch = np.sinh(u_values)
    fig, ax = ps.plt.subplots(figsize=(3.9, 2.3))
    fig.subplots_adjust(left=0.02, right=0.98, bottom=0.04, top=0.98)
    for sign in (1.0, -1.0):
        ax.plot(sign * y_branch, z_branch, color=ps.TRACE_BLUE, lw=2.0,
                zorder=3, solid_capstyle="round")
    for slope in (0.5, -0.5):
        y_line = np.array([-5.6, 5.6])
        ax.plot(y_line, slope * y_line, color=ps.WIRE_GRAY, lw=0.9,
                ls=(0, (5, 3)), zorder=1)
    ps.axes_2d(ax, (-5.6, 5.6), (-2.7, 2.7), xlabel="y", ylabel="z",
               xticks=(-2, 2))
    ax.text(-3.8, 2.52, r"$z = \pm y/2$", color="#8a8a8a", fontsize=10,
            ha="center", va="center")
    ax.text(-1.45, -1.62, r"$\dfrac{y^2}{4} - z^2 = 1$", color=ps.TRACE_BLUE,
            fontsize=11, ha="center", va="center")
    ps.save(fig, path)


def panel_traces(path: Path) -> None:
    """Render panel (c): horizontal traces y = ±3 and y = ±4 on a pale wireframe."""
    plus, minus = sheet_arrays(U_MAX, 51, 79)
    fig, ax = ps.figure_3d(rect=(0.03, 0.05, 0.94, 0.90))
    ax.view_init(**CAMERA)
    ps.wireframe(ax, *plus, stride=2)
    ps.wireframe(ax, *minus, stride=2)
    for k, color in ((3.0, ps.TRACE_RED), (4.0, ps.TRACE_BLUE)):
        upper, lower = trace_ellipse(k)
        ps.curve(ax, *upper, color=color, linewidth=1.8)
        ps.curve(ax, *lower, color=color, linewidth=1.8)
    ps.fit_3d(ax, [plus, minus], margin=0.10)
    ps.axes_3d(ax, reach=AXIS_REACH, zorder=12)
    ps.label_3d(ax, 0.0, -3.0, -np.sqrt(5.0) / 2.0, "$y = \\pm 3$",
                color=ps.TRACE_RED, dx=-30, dy=-14)
    ps.label_3d(ax, np.sqrt(12.0), 4.0, 0.0, "$y = \\pm 4$", color=ps.TRACE_BLUE,
                dx=14, dy=-16)
    ps.save(fig, path)


def panel_sections(path: Path) -> None:
    """Render panel (d): the vertical sections z = 0 and x = 0 on a pale wireframe."""
    plus, minus = sheet_arrays(U_MAX, 51, 79)
    # Symmetric u range: x = 2 sinh u and z = sinh u are odd, so each section
    # curve spans both arms of its hyperbola on every sheet instead of one.
    u_values = np.linspace(-U_MAX, U_MAX, 320)
    fig, ax = ps.figure_3d(rect=(0.03, 0.05, 0.94, 0.90))
    ax.view_init(**CAMERA)
    ps.wireframe(ax, *plus, stride=2)
    ps.wireframe(ax, *minus, stride=2)
    x_curve = 2.0 * np.sinh(u_values)
    z_curve = np.sinh(u_values)
    y_curve = 2.0 * np.cosh(u_values)
    for sign in (1.0, -1.0):
        ps.curve(ax, x_curve, sign * y_curve, np.zeros_like(u_values),
                 color=ps.TRACE_RED, linewidth=1.8)
        ps.curve(ax, np.zeros_like(u_values), sign * y_curve, z_curve,
                 color=ps.TRACE_BLUE, linewidth=1.8)
    ps.fit_3d(ax, [plus, minus], margin=0.10)
    ps.axes_3d(ax, reach=AXIS_REACH, zorder=12)
    ps.label_3d(ax, 2.0 * np.sinh(1.0), 2.0 * np.cosh(1.0), 0.0, "$z = 0$",
                color=ps.TRACE_RED, dx=30, dy=0)
    ps.label_3d(ax, 0.0, 2.0 * np.cosh(1.0), np.sinh(1.0), "$x = 0$",
                color=ps.TRACE_BLUE, dx=10, dy=2)
    ps.save(fig, path)


def assemble() -> None:
    """Stitch the four rendered panels into one figure with panel letters."""
    names = ("part1_figure1_a.png", "part1_figure1_b.png",
             "part1_figure1_c.png", "part1_figure1_d.png")
    letters = ("(a)", "(b)", "(c)", "(d)")
    rects = {"part1_figure1_a.png": (0.02, 0.51, 0.47, 0.45),
             "part1_figure1_b.png": (0.52, 0.70, 0.46, 0.26),
             "part1_figure1_c.png": (0.02, 0.04, 0.47, 0.45),
             "part1_figure1_d.png": (0.52, 0.04, 0.46, 0.45)}
    letters_at = ((0.04, 0.965), (0.54, 0.965), (0.04, 0.505), (0.54, 0.505))
    fig = ps.plt.figure(figsize=(8.6, 7.6))
    for name, letter, letter_at in zip(names, letters, letters_at):
        image = ps.plt.imread(HERE / name)
        axes = fig.add_axes(rects[name])
        axes.imshow(image)
        axes.set_axis_off()
        fig.text(letter_at[0], letter_at[1], letter, fontsize=13,
                 ha="left", va="center", color=ps.INK)
    fig.savefig(HERE / "part1_figure1.png", dpi=220, facecolor="white")
    ps.plt.close(fig)
    for name in names:
        (HERE / name).unlink()


def write_base64() -> None:
    """Write the base64 payload of the assembled figure."""
    payload = base64.b64encode((HERE / "part1_figure1.png").read_bytes()).decode("ascii")
    (HERE / "part1_figure1.png.b64.txt").write_text(payload, encoding="ascii")


def main() -> None:
    """Render every panel, assemble the composite, and emit the base64 file."""
    ps.style()
    panel_filled(HERE / "part1_figure1_a.png")
    panel_section(HERE / "part1_figure1_b.png")
    panel_traces(HERE / "part1_figure1_c.png")
    panel_sections(HERE / "part1_figure1_d.png")
    assemble()
    write_base64()
    print("part1_figure1: rendered and assembled")


if __name__ == "__main__":
    main()
