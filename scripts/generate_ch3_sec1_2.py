"""Generate Chapter 3 Sections 3.1 & 3.2 problem diagrams (Prob. 3.1 - 3.12)."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, Rectangle
import ed_diag_utils
from ed_diag_utils import (
    DARK, SLATE, MUTED, LIGHT_SLATE, RED, RED_FILL, RED_DARK,
    BLUE, BLUE_FILL, BLUE_SOFT, GREEN, GREEN_FILL, AMBER, AMBER_FILL,
    PURPLE, PURPLE_FILL, METAL_FILL, save_fig, arrow, double_arrow,
    charge_dot, angle_arc, right_angle, ground_symbol, draw_ellipse_ring,
    make_contact_sheet,
)

ed_diag_utils.OUT_PNG = Path(
    r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview"
)
ed_diag_utils.OUT_PNG.mkdir(parents=True, exist_ok=True)


# -------------------- SECTION 3.1 (3.1 - 3.6) --------------------

def make_p3_01():
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    ax.set_xlim(-1.8, 2.2)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.18
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, alpha=0.85, zorder=1))
    # z-axis vertically
    arrow(ax, (0, -1.35), (0, 1.45), color=MUTED, lw=1.2, mutation_scale=10)
    ax.text(0.08, 1.38, r"$z$", fontsize=12.5, color=SLATE)
    ax.scatter([0], [0], s=24, color=DARK, zorder=5)
    ax.text(-0.20, -0.15, r"$O$", fontsize=11, color=DARK)

    # Interior charge q at (0, z) with z < R
    z_q = 0.52
    charge_dot(ax, 0, z_q, "+", r"$q$", offset=(-0.30, -0.02), radius=0.085)
    ax.text(-0.10, 0.25, r"$z < R$", ha="right", fontsize=10.2, color=RED)

    # Patch da at angle theta from +z axis
    th = np.deg2rad(48)
    P = (R * np.sin(th), R * np.cos(th))
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3)
    ax.plot([0, P[0]], [z_q, P[1]], color=GREEN, lw=1.6, ls="--")
    ax.scatter([P[0]], [P[1]], s=34, color=AMBER, zorder=6)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$da$", fontsize=12, color=AMBER, fontweight="bold")
    ax.text(0.54, 0.30, r"$R$", fontsize=11.5, color=DARK)
    ax.text(0.42, 0.78, r"$\mathfrak{r}$", fontsize=12, color=GREEN)
    angle_arc(ax, (0, 0), 0.32, 42, 90, label=r"$\theta$", fontsize=11)

    ax.text(0.0, -1.40, r"$\mathfrak{r} = \sqrt{z^2 + R^2 - 2zR\cos\theta}$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-01")


def make_p3_02():
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.set_xlim(-1.7, 2.2)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    # Isometric cube projections: front square and back square
    s = 0.85
    dx, dy = 0.42, 0.36
    front = [(-s, -s), (s, -s), (s, s), (-s, s)]
    back = [(x + dx, y + dy) for x, y in front]

    # Back edges (dashed)
    for i in range(4):
        p1, p2 = back[i], back[(i + 1) % 4]
        ls = "--" if i in (0, 3) else "-"
        col = LIGHT_SLATE if ls == "--" else SLATE
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=col, lw=1.2, ls=ls, zorder=1)
    # Connecting edges
    for i in range(4):
        ls = "--" if i == 0 else "-"
        col = LIGHT_SLATE if ls == "--" else SLATE
        ax.plot([front[i][0], back[i][0]], [front[i][1], back[i][1]], color=col, lw=1.2, ls=ls, zorder=1)
    # Front edges
    for i in range(4):
        p1, p2 = front[i], front[(i + 1) % 4]
        ax.plot([p1[0], p2[0]], [p1[1], p2[1]], color=DARK, lw=1.5, zorder=2)

    # 8 corner charges +q
    for idx, (x, y) in enumerate(front + back):
        lbl = r"$+q$" if idx in (1, 2, 5, 6) else None
        off = (0.10, -0.05) if idx in (1, 5) else (0.10, 0.06)
        charge_dot(ax, x, y, "+", lbl, offset=off, radius=0.075, fontsize=10.5, zorder=6)

    # Center saddle charge
    cx, cy = 0.5 * dx, 0.5 * dy
    charge_dot(ax, cx, cy, "+", r"center", offset=(-0.55, 0.14), radius=0.08, color=GREEN, fontsize=9.8, zorder=7)

    # Leak arrows through face centers (right, top, front, left, bottom)
    arrow(ax, (cx + 0.12, cy), (s + 0.5 * dx + 0.38, cy), color=BLUE, lw=2.0, mutation_scale=12, zorder=8)
    arrow(ax, (cx, cy + 0.12), (cx, s + 0.5 * dy + 0.35), color=BLUE, lw=2.0, mutation_scale=12, zorder=8)
    arrow(ax, (cx - 0.12, cy), (-s + 0.5 * dx - 0.38, cy), color=BLUE, lw=1.7, mutation_scale=11, ls="--", zorder=8)
    arrow(ax, (cx, cy - 0.12), (cx, -s + 0.5 * dy - 0.35), color=BLUE, lw=1.7, mutation_scale=11, ls="--", zorder=8)
    ax.text(s + 0.5 * dx + 0.42, cy + 0.08, "leak through\nface centers", fontsize=10, color=BLUE, fontweight="bold")
    ax.text(0.25, -1.32, "Center is a saddle point (no stable 3D minimum)", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch3-p3-02")


def make_p3_03():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    # Left: Spherical V(r) = -c/r + k
    ax = axes[0]
    r = np.linspace(0.35, 3.0, 200)
    ax.axhline(1.0, color=MUTED, lw=1.0, ls="--")
    ax.plot(r, 1.0 + 1.0 / r, color=RED, lw=2.0, label=r"$c < 0$ ($q>0$)")
    ax.plot(r, 1.0 - 1.0 / r, color=BLUE, lw=2.0, label=r"$c > 0$ ($q<0$)")
    ax.text(2.65, 1.10, r"$k$", fontsize=11, color=SLATE)
    ax.set_xlim(0, 3.1)
    ax.set_ylim(-1.6, 3.6)
    ax.set_xlabel(r"$r$", fontsize=11, color=DARK)
    ax.set_ylabel(r"$V(r)$", fontsize=11, color=DARK)
    ax.set_title(r"Spherical: $V(r) = -\frac{c}{r} + k$", fontsize=11.5, color=DARK)
    ax.legend(loc="upper right", fontsize=9, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    # Right: Cylindrical V(s) = c ln s + k
    ax = axes[1]
    s = np.linspace(0.20, 3.0, 200)
    ax.axhline(0.0, color=MUTED, lw=0.9, ls=":")
    ax.plot(s, -0.9 * np.log(s) + 0.4, color=RED, lw=2.0, label=r"$c < 0$ ($+\lambda$)")
    ax.plot(s, 0.9 * np.log(s) + 0.4, color=BLUE, lw=2.0, label=r"$c > 0$ ($-\lambda$)")
    ax.set_xlim(0, 3.1)
    ax.set_ylim(-1.6, 2.2)
    ax.set_xlabel(r"$s$", fontsize=11, color=DARK)
    ax.set_ylabel(r"$V(s)$", fontsize=11, color=DARK)
    ax.set_title(r"Cylindrical: $V(s) = c\ln s + k$", fontsize=11.5, color=DARK)
    ax.legend(loc="lower right", fontsize=9, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.4)
    save_fig(fig, "ch3-p3-03")


def make_p3_04():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    ax.set_xlim(-1.45, 3.3)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    z = 2.45
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, zorder=1))
    # z-axis horizontally to the right
    arrow(ax, (-1.3, 0), (3.1, 0), color=MUTED, lw=1.2, mutation_scale=10)
    ax.text(3.08, -0.18, r"$z$", fontsize=12.5, color=SLATE)
    ax.scatter([0], [0], s=26, color=DARK, zorder=5)
    ax.text(-0.20, -0.20, r"$O$", fontsize=11, color=DARK)

    # Exterior charge q at (z, 0)
    charge_dot(ax, z, 0, "+", r"$q$", offset=(0.12, 0.12), radius=0.09)
    # E_center arrow at O
    arrow(ax, (0, 0), (-0.72, 0), color=RED, lw=2.1, mutation_scale=12, zorder=6)
    ax.text(-0.42, 0.18, r"$\vec{E}_{\mathrm{ave}} = \vec{E}_{\mathrm{center}}$", ha="center", fontsize=9.8, color=RED)

    # Triangle (O, P, q)
    th = np.deg2rad(56)
    P = (R * np.cos(th), R * np.sin(th))
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.4)
    ax.plot([z, P[0]], [0, P[1]], color=GREEN, lw=1.6, ls="--")
    ax.scatter([P[0]], [P[1]], s=34, color=AMBER, zorder=6)
    ax.text(P[0] - 0.12, P[1] + 0.12, r"$da$", fontsize=11.5, color=AMBER, fontweight="bold")
    ax.text(0.14, 0.50, r"$R$", fontsize=11.5, color=DARK)
    ax.text(1.58, 0.56, r"$\mathfrak{r}$", fontsize=12, color=GREEN)
    ax.text(1.42, -0.24, r"$z$", fontsize=11.5, color=SLATE)

    # Angles theta at O and alpha at q
    angle_arc(ax, (0, 0), 0.30, 0, 56, label=r"$\theta$", fontsize=11)
    alpha_deg = np.rad2deg(np.arctan2(P[1], z - P[0]))
    angle_arc(ax, (z, 0), 0.42, 180 - alpha_deg, 180, label=r"$\alpha$", fontsize=11, color=GREEN)

    # dE vector past P
    u = np.array([P[0] - z, P[1]])
    u = u / np.linalg.norm(u)
    arrow(ax, P, (P[0] + 0.52 * u[0], P[1] + 0.52 * u[1]), color=BLUE, lw=1.8, mutation_scale=11)
    ax.text(P[0] + 0.48 * u[0] - 0.20, P[1] + 0.48 * u[1] + 0.10, r"$d\vec{E}$", fontsize=11.5, color=BLUE)

    save_fig(fig, "ch3-p3-04")


def make_p3_05():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 240)
    x = (1.55 + 0.12 * np.cos(2 * t) + 0.06 * np.sin(3 * t)) * np.cos(t)
    y = (1.02 + 0.09 * np.sin(2 * t) - 0.05 * np.cos(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([x, y]), closed=True, facecolor=BLUE_SOFT, edgecolor="none", alpha=0.85, zorder=1))

    # Left half: Dirichlet (V fixed, solid blue); Right half: Neumann (dV/dn fixed, dashed red)
    mid = len(t) // 2
    q1, q3 = len(t) // 4, 3 * len(t) // 4
    ax.plot(x[q1:q3 + 1], y[q1:q3 + 1], color=BLUE, lw=2.8, zorder=3)
    ax.plot(np.concatenate([x[q3:], x[:q1 + 1]]), np.concatenate([y[q3:], y[:q1 + 1]]), color=RED, lw=2.8, ls="--", zorder=3)

    ax.text(-1.55, 0.92, r"Dirichlet: $V$ fixed" + "\n" + r"($V_3 = 0$)", ha="center", fontsize=10.5, color=BLUE)
    ax.text(1.58, 0.92, r"Neumann: $\frac{\partial V}{\partial n}$ fixed" + "\n" + r"($E_{3\perp} = 0$)", ha="center", fontsize=10.5, color=RED)

    ax.text(0.0, 0.15, r"$\mathcal{V}$ with $\rho(\vec{r})$", ha="center", fontsize=12.5, color=DARK)
    ax.text(0.0, -0.25, r"$\nabla\cdot\vec{E}_3 = 0$", ha="center", fontsize=11.5, color=SLATE)
    ax.text(0.0, -1.28, r"$\int_{\mathcal{V}} E_3^2\,d\tau = -\oint_{\mathcal{S}} V_3\vec{E}_3\cdot d\vec{a} = 0$", ha="center", fontsize=11, color=DARK)

    save_fig(fig, "ch3-p3-05")


def make_p3_06():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 220)
    ox = (1.72 + 0.10 * np.cos(2 * t)) * np.cos(t)
    oy = 0.10 + (1.14 + 0.08 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([ox, oy]), closed=True, facecolor=PURPLE_FILL, edgecolor=DARK, lw=1.8, alpha=0.7, zorder=1))

    # Two conductors with constant V_{3,i} and Q_i
    for cx, cy, lbl_q, lbl_v in [(-0.68, -0.02, r"$Q_1$ ($\oint \vec{E}_3\cdot d\vec{a}=0$)", r"$V_{3,1}=\mathrm{const}$"),
                                  (0.72, -0.08, r"$Q_2$ ($\oint \vec{E}_3\cdot d\vec{a}=0$)", r"$V_{3,2}=\mathrm{const}$")]:
        ax.add_patch(Ellipse((cx, cy), 0.92, 0.56, facecolor=RED_FILL, edgecolor=RED, lw=1.7, zorder=3))
        ax.text(cx, cy + 0.02, lbl_v, ha="center", va="center", fontsize=9.5, color=RED_DARK, zorder=4)
        ax.text(cx, cy - 0.44, lbl_q, ha="center", fontsize=9.2, color=SLATE)

    ax.text(0.0, 0.68, r"$T = U = V_3 \equiv V_1 - V_2$ in $\mathcal{V}$ ($\nabla^2 V_3 = 0$)", ha="center", fontsize=10.0, color=DARK)
    ax.text(0.0, -1.28, r"$\int_{\mathcal{V}} E_3^2\,d\tau = -\sum_i V_{3,i}\oint_i \vec{E}_3\cdot d\vec{a} = 0$", ha="center", fontsize=11, color=DARK)
    save_fig(fig, "ch3-p3-06")


# -------------------- SECTION 3.2 (3.7 - 3.12) --------------------

def make_p3_07():
    fig, ax = plt.subplots(figsize=(5.5, 3.5))
    ax.set_xlim(-2.2, 2.4)
    ax.set_ylim(-1.75, 1.85)
    ax.set_aspect("equal")
    ax.axis("off")

    # Grounded xy-plane at z=0
    ax.fill_between([-1.9, 1.9], [-0.10, -0.10], [0.0, 0.0], color=METAL_FILL, alpha=0.85, zorder=1)
    ax.plot([-1.9, 1.9], [0, 0], color=DARK, lw=2.0, zorder=2)
    ground_symbol(ax, -1.55, 0.0, stem=0.25)
    ax.text(1.98, -0.04, r"$z = 0\; (V = 0)$", va="center", fontsize=10.5, color=DARK)

    # Vertical z-axis
    arrow(ax, (0, -1.65), (0, 1.75), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(0.10, 1.68, r"$z$", fontsize=12, color=SLATE)

    # Real charges: -2q at +d, +q at +3d (scale: d = 0.46)
    d = 0.46
    charge_dot(ax, 0, d, "-", r"$-2q$ ($z=+d$)", offset=(0.18, -0.05), radius=0.09)
    charge_dot(ax, 0, 3 * d, "+", r"$+q$ ($z=+3d$)", offset=(0.18, -0.05), radius=0.09)

    # Image charges: +2q at -d, -q at -3d
    charge_dot(ax, 0, -d, "+", r"$+2q$ ($z=-d$, image)", offset=(0.18, -0.05), radius=0.085, color=GREEN)
    charge_dot(ax, 0, -3 * d, "-", r"$-q$ ($z=-3d$, image)", offset=(0.18, -0.05), radius=0.085, color=GREEN)

    # Net force F on +q downward
    arrow(ax, (-0.18, 3 * d), (-0.18, 3 * d - 0.58), color=RED, lw=2.0, mutation_scale=12)
    ax.text(-0.30, 3 * d - 0.30, r"$\vec{F}$", ha="right", fontsize=12.5, color=RED, fontweight="bold")
    ax.text(-1.15, 0.85, "Real region\n($z > 0$)", ha="center", fontsize=10, color=SLATE)
    ax.text(-1.15, -0.85, "Image space\n($z < 0$)", ha="center", fontsize=10, color=GREEN)

    save_fig(fig, "ch3-p3-07")


def make_p3_08():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    ax.set_xlim(-1.45, 3.25)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    a = 2.45
    b = R ** 2 / a
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.9, alpha=0.75, zorder=2))
    ax.plot([-1.3, 3.05], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.text(-0.20, -0.18, r"$O$", fontsize=11, color=DARK)

    # q at (a,0), q' at (b,0), field point P(r,theta) outside sphere
    charge_dot(ax, a, 0, "+", r"$q$", offset=(0.12, 0.12), radius=0.085)
    charge_dot(ax, b, 0, "-", r"$q' = -\frac{R}{a}q$", offset=(-0.22, -0.34), radius=0.08, fontsize=10.5)

    P = (1.35, 1.12)
    ax.scatter([P[0]], [P[1]], s=36, color=DARK, zorder=6)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$P(r,\theta)$", fontsize=11.5, color=DARK)
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3)
    ax.plot([a, P[0]], [0, P[1]], color=RED, lw=1.5, ls="--")
    ax.plot([b, P[0]], [0, P[1]], color=BLUE, lw=1.5, ls="--")

    ax.text(0.56, 0.68, r"$r$", fontsize=11.5, color=DARK)
    ax.text(1.98, 0.62, r"$\mathfrak{r}$", fontsize=12, color=RED)
    ax.text(0.95, 0.45, r"$\mathfrak{r}'$", fontsize=12, color=BLUE)
    angle_arc(ax, (0, 0), 0.34, 0, np.rad2deg(np.arctan2(P[1], P[0])), label=r"$\theta$", fontsize=11)

    double_arrow(ax, (0, -1.18), (a, -1.18), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0.5 * a, -1.35, r"$a$", ha="center", fontsize=11.5, color=SLATE)
    ax.text(-0.98, 1.05, r"$V(R,\theta)=0$", ha="center", fontsize=10.2, color=DARK)
    ground_symbol(ax, -R, 0.0, stem=0.28)

    save_fig(fig, "ch3-p3-08")


def make_p3_09():
    fig, ax = plt.subplots(figsize=(5.8, 3.2))
    ax.set_xlim(-1.6, 3.2)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    a = 2.55
    b = R ** 2 / a
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.9, alpha=0.75, zorder=2))
    ax.plot([-1.35, 3.0], [0, 0], color=MUTED, lw=1.1, ls=":")

    # Center image q'' and off-center image q' and external q
    charge_dot(ax, 0, 0, "+", r"$q''$", offset=(-0.38, 0.14), radius=0.085, color=GREEN)
    charge_dot(ax, b, 0, "-", r"$q'$", offset=(-0.05, 0.16), radius=0.08, color=BLUE)
    charge_dot(ax, a, 0, "+", r"$q$", offset=(0.10, 0.14), radius=0.09, color=RED)

    # Force arrow on q toward sphere
    arrow(ax, (a - 0.12, 0.30), (a - 0.72, 0.30), color=RED, lw=1.9, mutation_scale=11)
    ax.text(a - 0.42, 0.44, r"$\vec{F}$", ha="center", fontsize=12, color=RED, fontweight="bold")

    double_arrow(ax, (0, -0.58), (b, -0.58), color=BLUE, lw=1.1, mutation_scale=8)
    ax.text(0.5 * b, -0.76, r"$b$", ha="center", fontsize=10.5, color=BLUE)
    double_arrow(ax, (0, -1.16), (a, -1.16), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0.5 * a, -1.34, r"$a$", ha="center", fontsize=11.5, color=SLATE)

    ax.text(-0.55, 1.15, r"Sphere at $V_0$: $q'' = 4\pi\epsilon_0 V_0 R$" + "\n" + r"Neutral sphere: $q'' = -q' = +\frac{R}{a}q$", ha="left", fontsize=10.2, color=DARK)
    save_fig(fig, "ch3-p3-09")


def make_p3_10():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    # Grounded xy-plane z=0 (cross-section in yz-plane)
    ax.fill_between([-2.1, 2.1], [-0.10, -0.10], [0, 0], color=METAL_FILL, alpha=0.85)
    ax.plot([-2.1, 2.1], [0, 0], color=DARK, lw=2.0)
    ground_symbol(ax, -1.75, 0.0, stem=0.25)
    arrow(ax, (0, -1.35), (0, 1.45), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(2.15, -0.04, r"$y$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.38, r"$z$", fontsize=12, color=SLATE)

    d = 0.85
    # Real line charge +lambda at (0, d) and image -lambda at (0, -d)
    charge_dot(ax, 0, d, "+", r"$+\lambda$ ($z=+d$)", offset=(0.15, 0.05), radius=0.09)
    charge_dot(ax, 0, -d, "-", r"$-\lambda$ ($z=-d$, image)", offset=(0.15, -0.10), radius=0.09, color=GREEN)

    P = (1.35, 0.65)
    ax.scatter([P[0]], [P[1]], s=34, color=DARK, zorder=6)
    ax.text(P[0] + 0.08, P[1] + 0.06, r"$(y,z)$", fontsize=11, color=DARK)
    ax.plot([0, P[0]], [d, P[1]], color=RED, lw=1.3, ls="--")
    ax.plot([0, P[0]], [-d, P[1]], color=GREEN, lw=1.3, ls="--")
    ax.text(0.82, 0.56, r"$s_+$", fontsize=11.5, color=RED)
    ax.text(0.85, -0.26, r"$s_-$", fontsize=11.5, color=GREEN)
    ax.text(-1.25, 0.16, r"$\sigma(y) = -\frac{\lambda d}{\pi(y^2+d^2)}$", fontsize=10.2, color=BLUE)

    save_fig(fig, "ch3-p3-10")


def make_p3_11():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    ax.set_xlim(-2.2, 2.3)
    ax.set_ylim(-1.65, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

    # Axes and conducting corner planes (x=0, y>=0 and y=0, x>=0)
    ax.plot([-1.9, 1.9], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.plot([0, 0], [-1.45, 1.55], color=MUTED, lw=1.1, ls=":")
    # Thick grounded corner
    ax.plot([0, 1.9], [0, 0], color=DARK, lw=2.8, zorder=3)
    ax.plot([0, 0], [0, 1.55], color=DARK, lw=2.8, zorder=3)
    ground_symbol(ax, 1.65, 0.0, stem=0.24)
    ax.text(2.00, -0.04, r"$x$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.50, r"$y$", fontsize=12, color=SLATE)

    a, b = 1.15, 0.88
    ax.plot([-a, a, a, -a, -a], [-b, -b, b, b, -b], color=LIGHT_SLATE, lw=1.0, ls="--")
    charge_dot(ax, a, b, "+", r"$+q\;(a,b)$", offset=(0.12, 0.10), radius=0.09, color=RED)
    charge_dot(ax, -a, b, "-", r"$-q\;(-a,b)$", offset=(-0.95, 0.14), radius=0.085, color=BLUE)
    charge_dot(ax, a, -b, "-", r"$-q\;(a,-b)$", offset=(0.12, -0.22), radius=0.085, color=BLUE)
    charge_dot(ax, -a, -b, "+", r"$+q\;(-a,-b)$", offset=(-1.12, -0.26), radius=0.085, color=GREEN)

    ax.text(0.55, 1.38, "Physical quadrant", fontsize=10, color=DARK, fontweight="bold")
    ax.text(0.0, -1.52, r"Works for wedge angle $\theta = 180^\circ/n$", ha="center", fontsize=10.5, color=SLATE)
    save_fig(fig, "ch3-p3-11")


def make_p3_12():
    fig, ax = plt.subplots(figsize=(5.8, 3.1))
    ax.set_xlim(-2.9, 2.9)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-2.7, 0), (2.7, 0), color=MUTED, lw=1.1, mutation_scale=9)
    arrow(ax, (0, -1.04), (0, 1.40), color=MUTED, lw=1.1, mutation_scale=9)
    ax.text(2.74, -0.05, r"$x$", fontsize=12, color=SLATE)
    ax.text(0.08, 1.35, r"$y$", fontsize=12, color=SLATE)

    d, R = 1.35, 0.85
    a = np.sqrt(d ** 2 - R ** 2)

    # Left pipe (-V_0) and Right pipe (+V_0)
    ax.add_patch(Circle((-d, 0), R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.2, alpha=0.8, zorder=2))
    ax.add_patch(Circle((d, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=2.2, alpha=0.8, zorder=2))
    ax.text(-d, R + 0.16, r"$-V_0$", ha="center", fontsize=11.5, color=BLUE, fontweight="bold")
    ax.text(d, R + 0.16, r"$+V_0$", ha="center", fontsize=11.5, color=RED_DARK, fontweight="bold")

    # Pipe centers +/- d and radius R
    ax.scatter([-d, d], [0, 0], s=22, color=DARK, zorder=4)
    ax.text(-d, -0.24, r"$-d$", ha="center", fontsize=10.5, color=DARK)
    ax.text(d, -0.24, r"$+d$", ha="center", fontsize=10.5, color=DARK)
    arrow(ax, (d, 0), (d + R * 0.707, R * 0.707), color=RED_DARK, lw=1.2, mutation_scale=9)
    ax.text(d + 0.36, 0.45, r"$R$", fontsize=11, color=RED_DARK)

    # Image line charges +/- lambda at +/- a = +/- sqrt(d^2 - R^2)
    charge_dot(ax, a, 0, "+", r"$+\lambda$", offset=(0.06, 0.14), radius=0.075, color=RED)
    charge_dot(ax, -a, 0, "-", r"$-\lambda$", offset=(-0.34, 0.14), radius=0.075, color=BLUE)
    ax.text(0, -1.25, r"Image line charges at $x = \pm a = \pm\sqrt{d^2 - R^2}$", ha="center", fontsize=10.8, color=DARK)

    save_fig(fig, "ch3-p3-12")


if __name__ == "__main__":
    names = [f"ch3-p3-{i:02d}" for i in range(1, 13)]
    make_p3_01()
    make_p3_02()
    make_p3_03()
    make_p3_04()
    make_p3_05()
    make_p3_06()
    make_p3_07()
    make_p3_08()
    make_p3_09()
    make_p3_10()
    make_p3_11()
    make_p3_12()
    make_contact_sheet(names, "sheet_ch3_sec1_2", ncols=4)
    print("Generated Chapter 3 Sections 3.1 & 3.2 diagrams.")
