"""Generate Chapter 2 (Electrostatics) concept diagrams."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, FancyArrowPatch
from ed_diag_utils import (
    DARK, SLATE, MUTED, LIGHT_SLATE, RED, RED_FILL, RED_DARK,
    BLUE, BLUE_FILL, BLUE_SOFT, GREEN, GREEN_FILL, AMBER, AMBER_FILL,
    METAL_FILL, save_fig, arrow, double_arrow, charge_dot, angle_arc,
    make_contact_sheet,
)


def make_ch2_concept_distributions():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.7))
    for ax in axes:
        ax.set_xlim(-1.4, 1.5)
        ax.set_ylim(-1.4, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

    # Panel 1: Line charge dq = lambda dl'
    ax = axes[0]
    t = np.linspace(-0.85, 0.75, 80)
    wx = -0.35 + 0.35 * np.sin(1.8 * t)
    wy = t
    ax.plot(wx, wy, color=RED, lw=3.0, solid_capstyle="round", zorder=3)
    # Highlight element dl'
    idx = 42
    ax.plot(wx[idx - 3:idx + 4], wy[idx - 3:idx + 4], color=AMBER, lw=5.5, solid_capstyle="butt", zorder=4)
    p_src = (wx[idx], wy[idx])
    p_fld = (1.05, 0.85)
    arrow(ax, p_src, p_fld, color=BLUE, lw=1.8, mutation_scale=11)
    ax.scatter([p_fld[0]], [p_fld[1]], s=36, color=BLUE, zorder=6)
    ax.text(p_fld[0] + 0.08, p_fld[1] + 0.05, r"$P$", fontsize=12.5, color=BLUE)
    ax.text(0.35, 0.56, r"$\vec{\mathfrak{r}}$", fontsize=13, color=BLUE)
    ax.text(-0.98, 0.10, r"$dl'$", fontsize=12, color=AMBER, fontweight="bold")
    ax.text(-0.98, -0.55, r"$\lambda$", fontsize=13, color=RED)
    ax.text(0.05, -1.25, r"Line: $dq = \lambda\,dl'$", ha="center", fontsize=11.5, color=DARK)

    # Panel 2: Surface charge dq = sigma da'
    ax = axes[1]
    u = np.linspace(-0.9, 0.35, 25)
    surf = Polygon([(-1.05, -0.45), (-0.65, 0.65), (0.35, 0.75), (0.05, -0.35)],
                   closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.6, alpha=0.75, zorder=2)
    ax.add_patch(surf)
    patch = Polygon([(-0.48, -0.02), (-0.38, 0.24), (-0.12, 0.27), (-0.21, 0.01)],
                    closed=True, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.6, zorder=4)
    ax.add_patch(patch)
    p_src = (-0.30, 0.13)
    p_fld = (1.08, 0.88)
    arrow(ax, p_src, p_fld, color=BLUE, lw=1.8, mutation_scale=11)
    ax.scatter([p_fld[0]], [p_fld[1]], s=36, color=BLUE, zorder=6)
    ax.text(p_fld[0] + 0.08, p_fld[1] + 0.05, r"$P$", fontsize=12.5, color=BLUE)
    ax.text(0.38, 0.62, r"$\vec{\mathfrak{r}}$", fontsize=13, color=BLUE)
    ax.text(-0.42, -0.25, r"$da'$", fontsize=11.5, color=AMBER, fontweight="bold")
    ax.text(-0.85, 0.42, r"$\sigma$", fontsize=13, color=RED)
    ax.text(0.05, -1.25, r"Surface: $dq = \sigma\,da'$", ha="center", fontsize=11.5, color=DARK)

    # Panel 3: Volume charge dq = rho dtau'
    ax = axes[2]
    ang = np.linspace(0, 2 * np.pi, 200)
    bx = -0.38 + (0.62 + 0.08 * np.cos(2 * ang) - 0.05 * np.sin(3 * ang)) * np.cos(ang)
    by = 0.12 + (0.58 + 0.06 * np.sin(2 * ang) + 0.05 * np.cos(3 * ang)) * np.sin(ang)
    blob = Polygon(np.column_stack([bx, by]), closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.6, alpha=0.65, zorder=2)
    ax.add_patch(blob)
    # 3D cube dtau'
    dx, dy = -0.32, 0.10
    s = 0.17
    o = 0.07
    ax.add_patch(Polygon([(dx, dy), (dx + s, dy), (dx + s, dy + s), (dx, dy + s)],
                         closed=True, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.3, zorder=4))
    ax.add_patch(Polygon([(dx, dy + s), (dx + o, dy + s + o), (dx + s + o, dy + s + o), (dx + s, dy + s)],
                         closed=True, facecolor="#fde68a", edgecolor=AMBER, lw=1.1, zorder=4))
    ax.add_patch(Polygon([(dx + s, dy), (dx + s + o, dy + o), (dx + s + o, dy + s + o), (dx + s, dy + s)],
                         closed=True, facecolor="#fcd34d", edgecolor=AMBER, lw=1.1, zorder=4))
    p_src = (dx + 0.5 * s, dy + 0.5 * s)
    p_fld = (1.08, 0.88)
    arrow(ax, p_src, p_fld, color=BLUE, lw=1.8, mutation_scale=11)
    ax.scatter([p_fld[0]], [p_fld[1]], s=36, color=BLUE, zorder=6)
    ax.text(p_fld[0] + 0.08, p_fld[1] + 0.05, r"$P$", fontsize=12.5, color=BLUE)
    ax.text(0.36, 0.62, r"$\vec{\mathfrak{r}}$", fontsize=13, color=BLUE)
    ax.text(dx - 0.12, dy - 0.22, r"$d\tau'$", fontsize=11.5, color=AMBER, fontweight="bold")
    ax.text(-0.78, 0.45, r"$\rho$", fontsize=13, color=RED)
    ax.text(0.05, -1.25, r"Volume: $dq = \rho\,d\tau'$", ha="center", fontsize=11.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-concept-distributions")


def make_ch2_concept_wire_blocks():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Finite segment [-L, L]
    ax = axes[0]
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-0.6, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-1.55, 1.55], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.plot([-1.25, 1.25], [0, 0], color=RED, lw=3.2, zorder=3)
    ax.plot([-1.25, -1.25], [-0.08, 0.08], color=RED, lw=1.8)
    ax.plot([1.25, 1.25], [-0.08, 0.08], color=RED, lw=1.8)
    ax.text(-1.35, -0.26, r"$-L$", fontsize=11.5, color=DARK)
    ax.text(1.18, -0.26, r"$+L$", fontsize=11.5, color=DARK)
    ax.text(0.0, -0.28, r"$O$", ha="center", fontsize=11, color=SLATE)

    # Symmetric elements at -x, +x
    x0 = 0.72
    ax.plot([-x0 - 0.08, -x0 + 0.08], [0, 0], color=AMBER, lw=5.0, zorder=4)
    ax.plot([x0 - 0.08, x0 + 0.08], [0, 0], color=AMBER, lw=5.0, zorder=4)
    ax.text(-x0, -0.24, r"$-x$", ha="center", fontsize=10.5, color=AMBER)
    ax.text(x0, -0.24, r"$+x$", ha="center", fontsize=10.5, color=AMBER)

    P = (0, 1.25)
    ax.plot([0, 0], [0, 1.95], color=SLATE, lw=1.1, ls="--", zorder=2)
    ax.plot([-x0, 0], [0, 1.25], color=MUTED, lw=1.1, ls="--", zorder=2)
    ax.plot([x0, 0], [0, 1.25], color=MUTED, lw=1.1, ls="--", zorder=2)
    ax.scatter([P[0]], [P[1]], s=38, color=BLUE, zorder=6)
    ax.text(0.08, 1.18, r"$z$", fontsize=11.5, color=SLATE)
    ax.text(-0.52, 0.68, r"$\mathfrak{r}$", fontsize=11.5, color=SLATE)

    # dE vectors canceling horizontally
    arrow(ax, P, (0.42, 1.98), color=BLUE, lw=1.4, mutation_scale=10, alpha=0.65)
    arrow(ax, P, (-0.42, 1.98), color=BLUE, lw=1.4, mutation_scale=10, alpha=0.65)
    arrow(ax, P, (0.0, 2.08), color=BLUE, lw=2.3, mutation_scale=13, zorder=7)
    ax.text(0.10, 1.95, r"$\vec{E}$", fontsize=13, color=BLUE, fontweight="bold")
    ax.text(-0.68, 1.88, r"$d\vec{E}_-$", fontsize=10.5, color=BLUE)
    ax.text(0.45, 1.88, r"$d\vec{E}_+$", fontsize=10.5, color=BLUE)
    ax.text(0, -0.52, r"Finite Line: $E_z = \frac{1}{4\pi\epsilon_0}\frac{2\lambda L}{z\sqrt{z^2+L^2}}$", ha="center", fontsize=11, color=DARK)

    # Right: Infinite straight wire
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-0.6, 2.3)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-1.55, 1.55], [0.55, 0.55], color=RED, lw=3.2, zorder=3)
    ax.text(-1.62, 0.55, r"$\cdots$", fontsize=14, va="center", color=RED)
    ax.text(1.56, 0.55, r"$\cdots$", fontsize=14, va="center", color=RED)
    ax.text(-1.15, 0.72, r"$+\lambda\;\;(L\to\infty)$", fontsize=11.5, color=RED)

    for xx in [-0.7, 0.0, 0.7]:
        arrow(ax, (xx, 0.55), (xx, 1.55), color=BLUE, lw=1.8, mutation_scale=11)
        arrow(ax, (xx, 0.55), (xx, -0.15), color=BLUE, lw=1.8, mutation_scale=11)

    ax.plot([0, 0], [0.55, 1.25], color=GREEN, lw=1.6)
    ax.scatter([0], [1.25], s=32, color=DARK, zorder=6)
    ax.text(0.08, 0.88, r"$s$", fontsize=12, color=GREEN)
    ax.text(0.10, 1.48, r"$\vec{E} = \frac{\lambda}{2\pi\epsilon_0 s}\hat{s}$", fontsize=12, color=BLUE)
    ax.text(0, -0.52, r"Infinite Line ($L\gg z\to s$)", ha="center", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-concept-wire-building-blocks")


def make_ch2_concept_flux_curl():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Gauss's law arbitrary surface
    ax = axes[0]
    ax.set_xlim(-1.8, 2.0)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 220)
    sx = -0.15 + (1.05 + 0.14 * np.cos(2 * t) + 0.08 * np.sin(3 * t)) * np.cos(t)
    sy = 0.05 + (0.88 + 0.10 * np.sin(2 * t) - 0.06 * np.cos(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([sx, sy]), closed=True, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, ls="--", alpha=0.85, zorder=2))
    ax.text(-0.98, 0.82, r"$S$", fontsize=13, color=BLUE, fontweight="bold")

    charge_dot(ax, -0.42, 0.10, "+", r"$q_1$", offset=(-0.18, -0.28), radius=0.08)
    charge_dot(ax, 0.15, -0.22, "-", r"$q_2$", offset=(0.12, -0.15), radius=0.08)
    charge_dot(ax, 1.55, 0.35, "+", r"$q_3$ (ext)", offset=(-0.32, 0.18), radius=0.08)

    # Field rays from q1 out through S
    for ang in [0.55, 2.2, 3.8]:
        p1 = (-0.42 + 0.12 * np.cos(ang), 0.10 + 0.12 * np.sin(ang))
        p2 = (-0.42 + 1.05 * np.cos(ang), 0.10 + 1.05 * np.sin(ang))
        arrow(ax, p1, p2, color=RED, lw=1.2, mutation_scale=9, alpha=0.65)

    # Field rays from q3 passing through S (in and out -> net 0)
    for dy in [-0.30, -0.05]:
        arrow(ax, (1.42, 0.35 + dy * 0.5), (-1.45, 0.15 + dy * 1.4), color=MUTED, lw=1.2, mutation_scale=9, ls="-.")

    # da normal on S
    p_bnd = (0.72, 0.72)
    arrow(ax, p_bnd, (1.12, 1.08), color=GREEN, lw=1.8, mutation_scale=11)
    ax.text(1.06, 1.12, r"$d\vec{a}$", fontsize=12, color=GREEN)
    ax.text(0.05, -1.24, r"$\oint_S \vec{E}\cdot d\vec{a} = \frac{q_1 + q_2}{\epsilon_0}$ ($q_3$ gives $0$)", ha="center", fontsize=11, color=DARK)

    # Right: Curl-free / conservative field
    ax = axes[1]
    ax.set_xlim(-1.7, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    A = (-0.95, -0.45)
    B = (0.95, 0.65)
    ax.scatter([A[0], B[0]], [A[1], B[1]], s=45, color=DARK, zorder=6)
    ax.text(A[0] - 0.30, A[1] - 0.14, r"$\mathbf{a}$", fontsize=13, color=DARK)
    ax.text(B[0] + 0.10, B[1] + 0.08, r"$\mathbf{b}$", fontsize=13, color=DARK)

    # Two paths A -> B
    arrow(ax, A, B, color=BLUE, lw=1.9, mutation_scale=12, rad=-0.35)
    arrow(ax, A, B, color=RED, lw=1.9, mutation_scale=12, rad=0.38)
    ax.text(-0.42, 0.62, r"Path I", fontsize=11.5, color=BLUE)
    ax.text(0.32, -0.52, r"Path II", fontsize=11.5, color=RED)

    # Background E arrows
    for yy in [-0.75, 0.10, 0.92]:
        arrow(ax, (-1.45, yy), (-0.95, yy + 0.18), color=LIGHT_SLATE, lw=1.1, mutation_scale=9, alpha=0.8)
        arrow(ax, (0.85, yy - 0.1), (1.35, yy + 0.08), color=LIGHT_SLATE, lw=1.1, mutation_scale=9, alpha=0.8)
    ax.text(1.25, 0.95, r"$\vec{E}$", fontsize=12.5, color=MUTED)

    ax.text(0.05, -1.24, r"$\vec{\nabla}\times\vec{E} = \mathbf{0}\;\Longleftrightarrow\;\oint \vec{E}\cdot d\vec{l} = 0$", ha="center", fontsize=11.5, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-concept-flux-curl")


def make_ch2_concept_potential_path():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-0.3, 5.2)
    ax.set_ylim(-0.3, 3.1)
    ax.set_aspect("equal")
    ax.axis("off")

    # Equipotential curves (concentric arcs around bottom-left)
    center = (-0.6, -0.5)
    for r, lbl, c in [(2.1, r"$V_1$", GREEN), (3.1, r"$V_2$", GREEN), (4.1, r"$V_3$", GREEN)]:
        arc = Arc(center, 2 * r, 2 * r, angle=0, theta1=5, theta2=72, color=c, lw=1.4, ls="--", alpha=0.85)
        ax.add_patch(arc)
        ang = np.deg2rad(65)
        ax.text(center[0] + (r + 0.15) * np.cos(ang), center[1] + (r + 0.15) * np.sin(ang), lbl, fontsize=11.5, color=GREEN)

    O_pt = (3.45, 0.45)
    r_pt = (1.35, 1.55)
    ax.scatter([O_pt[0], r_pt[0]], [O_pt[1], r_pt[1]], s=45, color=DARK, zorder=6)
    ax.text(O_pt[0] + 0.10, O_pt[1] - 0.15, r"$\mathcal{O}$ (Ref., $V=0$)", fontsize=11.5, color=DARK)
    ax.text(r_pt[0] - 0.25, r_pt[1] + 0.15, r"$\vec{r}$", fontsize=13.5, color=DARK)

    # Path from O to r
    arrow(ax, O_pt, r_pt, color=RED, lw=2.0, mutation_scale=12, rad=0.28)
    ax.text(2.65, 2.08, r"$V(\vec{r}) = -\int_{\mathcal{O}}^{\vec{r}} \vec{E}\cdot d\vec{l}$", fontsize=11.8, color=RED)

    # E = -grad V perpendicular to equipotentials
    for r_e, ang_deg in [(2.1, 32), (3.1, 28), (4.1, 24)]:
        th = np.deg2rad(ang_deg)
        p1 = (center[0] + r_e * np.cos(th), center[1] + r_e * np.sin(th))
        p2 = (p1[0] + 0.58 * np.cos(th), p1[1] + 0.58 * np.sin(th))
        arrow(ax, p1, p2, color=BLUE, lw=1.7, mutation_scale=11)
    ax.text(4.02, 1.32, r"$\vec{E} = -\vec{\nabla}V \perp V$", fontsize=11.8, color=BLUE)

    save_fig(fig, "ch2-concept-potential-path")


def make_ch2_concept_energy():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Point charge assembly
    ax = axes[0]
    ax.set_xlim(-1.7, 1.9)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    q1 = (-0.75, 0.35)
    q2 = (0.35, 0.65)
    q3 = (-0.15, -0.52)
    charge_dot(ax, *q1, "+", r"$q_1$", offset=(-0.28, 0.14), radius=0.09)
    charge_dot(ax, *q2, "-", r"$q_2$", offset=(0.12, 0.12), radius=0.09)
    charge_dot(ax, *q3, "+", r"$q_3$", offset=(-0.28, -0.20), radius=0.09)

    ax.plot([q1[0], q2[0]], [q1[1], q2[1]], color=SLATE, lw=1.2, ls="--")
    ax.plot([q1[0], q3[0]], [q1[1], q3[1]], color=SLATE, lw=1.2, ls="--")
    ax.plot([q2[0], q3[0]], [q2[1], q3[1]], color=SLATE, lw=1.2, ls="--")
    ax.text(-0.22, 0.62, r"$r_{12}$", fontsize=10.5, color=SLATE)
    ax.text(-0.66, -0.18, r"$r_{13}$", fontsize=10.5, color=SLATE)
    ax.text(0.20, -0.02, r"$r_{23}$", fontsize=10.5, color=SLATE)

    arrow(ax, (1.60, -0.85), (q3[0] + 0.14, q3[1] - 0.04), color=GREEN, lw=1.6, ls=":", mutation_scale=11, rad=-0.2)
    ax.text(1.05, -0.68, r"from $\infty$", fontsize=11, color=GREEN)
    ax.text(0.05, -1.26, r"Assembly: $W = \frac{1}{2}\sum_i q_i V(\vec{r}_i)$", ha="center", fontsize=11.2, color=DARK)

    # Right: Field energy in all space
    ax = axes[1]
    ax.set_xlim(-1.7, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 1.05, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.6, ls="--", zorder=1))
    ax.add_patch(Circle((0, 0.05), 0.42, facecolor=RED_FILL, edgecolor=RED, lw=1.6, zorder=3))
    ax.text(0, 0.05, r"$\rho$", ha="center", va="center", fontsize=13, color=RED)

    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        p1 = (0.45 * np.cos(ang), 0.05 + 0.45 * np.sin(ang))
        p2 = (0.98 * np.cos(ang), 0.05 + 0.98 * np.sin(ang))
        arrow(ax, p1, p2, color=BLUE, lw=1.3, mutation_scale=9, alpha=0.8)

    ax.text(0.88, 0.85, r"$\mathcal{S}\to\infty$", fontsize=11.5, color=BLUE)
    ax.text(-1.25, 0.85, r"$\mathcal{V}$", fontsize=12.5, color=DARK)
    ax.text(0.05, -1.26, r"Field Energy: $W = \frac{\epsilon_0}{2}\int E^2\,d\tau$", ha="center", fontsize=11.2, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-concept-energy")


def make_ch2_concept_conductor_pressure():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: 5 rules of conductor
    ax = axes[0]
    ax.set_xlim(-1.7, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 220)
    cx = (1.08 + 0.14 * np.cos(2 * t) - 0.08 * np.sin(3 * t)) * np.cos(t)
    cy = 0.08 + (0.78 + 0.09 * np.sin(2 * t) + 0.05 * np.cos(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([cx, cy]), closed=True, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8, zorder=2))
    ax.text(0.0, 0.22, r"$\vec{E} = \mathbf{0},\;\rho = 0$", ha="center", fontsize=11.5, color=DARK, zorder=4)
    ax.text(0.0, -0.06, r"$V = \mathrm{const}$", ha="center", fontsize=11.5, color=GREEN, zorder=4)

    # Surface + charges and perpendicular E arrows
    for ang_deg in [20, 65, 115, 160, 225, 315]:
        th = np.deg2rad(ang_deg)
        r0 = 1.08 + 0.14 * np.cos(2 * th) - 0.08 * np.sin(3 * th)
        ry = 0.78 + 0.09 * np.sin(2 * th) + 0.05 * np.cos(3 * th)
        px, py = r0 * np.cos(th), 0.08 + ry * np.sin(th)
        ax.text(px * 0.88, 0.08 + (py - 0.08) * 0.88, r"$+$", ha="center", va="center", fontsize=9.5, color=RED, fontweight="bold", zorder=5)
        nx, ny = np.cos(th), np.sin(th)
        arrow(ax, (px, py), (px + 0.42 * nx, py + 0.42 * ny), color=BLUE, lw=1.5, mutation_scale=10)
    ax.text(1.05, 1.05, r"$\vec{E}_{\mathrm{out}}=\frac{\sigma}{\epsilon_0}\hat{n}$", fontsize=11.5, color=BLUE)
    ax.text(0.0, -1.25, "Electrostatic Conductor Properties", ha="center", fontsize=11, color=DARK)

    # Right: Patch pressure
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Metal bulk below y=0.1
    ax.add_patch(Polygon([(-1.4, -0.75), (1.4, -0.75), (1.4, 0.15), (-1.4, 0.15)],
                         closed=True, facecolor=METAL_FILL, edgecolor=DARK, lw=1.4, zorder=1))
    # Gap for patch
    ax.add_patch(Polygon([(-0.42, 0.05), (0.42, 0.05), (0.42, 0.22), (-0.42, 0.22)],
                         closed=True, facecolor="white", edgecolor="none", zorder=2))
    # Patch da
    ax.plot([-0.34, 0.34], [0.15, 0.15], color=RED, lw=4.0, zorder=4)
    ax.text(0.0, 0.30, r"patch $\sigma\,da$", ha="center", fontsize=11, color=RED)

    # E_other upward
    arrow(ax, (0.0, 0.52), (0.0, 1.15), color=BLUE, lw=2.0, mutation_scale=12, zorder=5)
    ax.text(0.12, 0.88, r"$\vec{E}_{\mathrm{other}} = \frac{\sigma}{2\epsilon_0}\hat{n}$", fontsize=11, color=BLUE)
    # E=0 inside
    ax.text(0.0, -0.40, r"$\vec{E}_{\mathrm{in}} = \vec{E}_{\mathrm{other}} + \vec{E}_{\mathrm{patch}} = \mathbf{0}$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.0, -1.25, r"Pressure: $P = \frac{\sigma^2}{2\epsilon_0} = \frac{\epsilon_0}{2}E^2$", ha="center", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-concept-conductor-pressure")


def make_ch2_concept_capacitor():
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.65, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 200)
    # Left conductor (+Q)
    lx = -1.15 + (0.68 + 0.08 * np.cos(2 * t)) * np.cos(t)
    ly = 0.10 + (0.72 + 0.06 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([lx, ly]), closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.8, zorder=3))
    ax.text(-1.18, 0.10, r"$+Q$" + "\n" + r"$V_+$", ha="center", va="center", fontsize=12, color=RED_DARK, zorder=5)

    # Right conductor (-Q)
    rx = 1.15 + (0.70 - 0.07 * np.cos(2 * t)) * np.cos(t)
    ry = 0.10 + (0.72 - 0.06 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([rx, ry]), closed=True, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, zorder=3))
    ax.text(1.18, 0.10, r"$-Q$" + "\n" + r"$V_-$", ha="center", va="center", fontsize=12, color=BLUE, zorder=5)

    # Field lines + to -
    for yy, rad in [(0.55, -0.18), (0.28, -0.06), (-0.08, 0.06), (-0.35, 0.18)]:
        arrow(ax, (-0.42, yy), (0.42, yy), color=MUTED, lw=1.3, mutation_scale=10, rad=rad)
    ax.text(0.0, 0.72, r"$\vec{E}$", ha="center", fontsize=12.5, color=MUTED)

    # Integration path from - to +
    arrow(ax, (0.55, -0.58), (-0.55, -0.58), color=GREEN, lw=1.9, ls="--", mutation_scale=11, rad=-0.25)
    ax.text(0.0, -1.04, r"$V = -\int_-^+ \vec{E}\cdot d\vec{l}$", ha="center", fontsize=11.5, color=GREEN)

    ax.text(0.0, -1.50, r"Capacitance: $C = \frac{Q}{V},\qquad W = \frac{1}{2}CV^2$", ha="center", fontsize=11.5, color=DARK)
    save_fig(fig, "ch2-concept-capacitor")


def make_ch2_two_wires_enhanced():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-2.85, 2.85)
    ax.set_ylim(-1.55, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-2.65, 0), (2.65, 0), color=MUTED, lw=1.3, mutation_scale=10)
    arrow(ax, (0, -1.35), (0, 1.55), color=MUTED, lw=1.3, mutation_scale=10)
    ax.text(2.70, -0.05, r"$y$", fontsize=13, color=SLATE)
    ax.text(0.08, 1.50, r"$z$", fontsize=13, color=SLATE)
    ax.text(-0.18, -0.22, r"$O$", fontsize=11, color=SLATE)

    a = 0.85
    ax.scatter([a], [0], s=58, color=RED, zorder=6)
    ax.scatter([-a], [0], s=58, color=BLUE, zorder=6)
    ax.text(a - 0.08, -0.28, r"$+\lambda$", fontsize=12.5, color=RED)
    ax.text(-a - 0.16, -0.28, r"$-\lambda$", fontsize=12.5, color=BLUE)
    ax.text(a + 0.05, 0.12, r"$a$", fontsize=11, color=RED)
    ax.text(-a - 0.18, 0.12, r"$-a$", fontsize=11, color=BLUE)

    # Sample point P(y,z) showing s+ and s-
    P = (0.45, 1.05)
    ax.scatter([P[0]], [P[1]], s=36, color=DARK, zorder=6)
    ax.plot([a, P[0]], [0, P[1]], color=RED, lw=1.2, ls="--")
    ax.plot([-a, P[0]], [0, P[1]], color=BLUE, lw=1.2, ls="--")
    ax.text(0.70, 0.56, r"$s_+$", fontsize=11.5, color=RED)
    ax.text(-0.38, 0.65, r"$s_-$", fontsize=11.5, color=BLUE)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$P(y,z)$", fontsize=11, color=DARK)

    # Circular cylindrical equipotentials
    for u in [0.72, 1.12]:
        y0 = a / np.tanh(u)
        R = a / np.sinh(u)
        ax.add_patch(plt.Circle((y0, 0), R, facecolor="none", edgecolor=RED, lw=1.2, alpha=0.65))
        ax.add_patch(plt.Circle((-y0, 0), R, facecolor="none", edgecolor=BLUE, lw=1.2, alpha=0.65))

    y0_ex = a / np.tanh(0.72)
    R_ex = a / np.sinh(0.72)
    ax.scatter([y0_ex], [0], s=20, color=RED, zorder=5)
    arrow(ax, (y0_ex, 0), (y0_ex + R_ex * 0.707, R_ex * 0.707), color=RED, lw=1.2, mutation_scale=9)
    ax.text(y0_ex + 0.25, 0.45, r"$R$", fontsize=11, color=RED)
    ax.text(1.65, 1.38, r"Center $(y_0, 0)$, radius $R$", fontsize=11.5, color=RED)
    save_fig(fig, "ch2-two-wires")


if __name__ == "__main__":
    names = [
        "ch2-concept-distributions",
        "ch2-concept-wire-building-blocks",
        "ch2-concept-flux-curl",
        "ch2-concept-potential-path",
        "ch2-concept-energy",
        "ch2-concept-conductor-pressure",
        "ch2-concept-capacitor",
        "ch2-two-wires",
    ]
    make_ch2_concept_distributions()
    make_ch2_concept_wire_blocks()
    make_ch2_concept_flux_curl()
    make_ch2_concept_potential_path()
    make_ch2_concept_energy()
    make_ch2_concept_conductor_pressure()
    make_ch2_concept_capacitor()
    make_ch2_two_wires_enhanced()
    make_contact_sheet(names, "sheet_concepts", ncols=3)
    print("Generated Chapter 2 concept diagrams.")
