"""Generate Chapter 3 (Potentials) concept diagrams."""
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, Rectangle, Wedge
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


def make_ch3_concept_mean_value_extremum():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.1))

    # Left: Mean-value property over sphere centered at P
    ax = axes[0]
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 0.98, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, ls="--", zorder=2))
    # Equator ellipse for 3D cue
    t = np.linspace(0, 2 * np.pi, 160)
    ax.plot(0.98 * np.cos(t), 0.05 + 0.25 * np.sin(t), color=BLUE, lw=1.0, ls=":", alpha=0.75, zorder=2)

    ax.scatter([0], [0.05], s=42, color=DARK, zorder=5)
    ax.text(-0.18, -0.14, r"$P$", fontsize=12.5, color=DARK, fontweight="bold")
    arrow(ax, (0, 0.05), (0.68, 0.74), color=GREEN, lw=1.5, mutation_scale=10)
    ax.text(0.24, 0.48, r"$R$", fontsize=12, color=GREEN)

    # Surface patch da
    patch = Ellipse((0.76, 0.56), 0.22, 0.14, angle=-40, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.4, zorder=4)
    ax.add_patch(patch)
    ax.text(0.92, 0.62, r"$da$", fontsize=11.5, color=AMBER, fontweight="bold")

    # External charge causing field outside
    charge_dot(ax, -1.45, 0.85, "+", r"$q_{\mathrm{ext}}$", offset=(-0.18, 0.16), radius=0.08)
    ax.text(0.0, 1.22, r"Charge-free ($\nabla^2 V = 0$)", ha="center", fontsize=10.5, color=SLATE)
    ax.text(0.0, -1.26, r"$V(P) = \frac{1}{4\pi R^2}\oint_{\mathcal{S}} V\,da$", ha="center", fontsize=11.5, color=DARK)

    # Right: Saddle / No interior extrema + First Uniqueness
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Domain V with fixed boundary values V|_S
    ang = np.linspace(0, 2 * np.pi, 200)
    vx = (1.12 + 0.12 * np.cos(2 * ang) + 0.06 * np.sin(3 * ang)) * np.cos(ang)
    vy = 0.05 + (0.85 + 0.08 * np.sin(2 * ang) - 0.05 * np.cos(3 * ang)) * np.sin(ang)
    ax.add_patch(Polygon(np.column_stack([vx, vy]), closed=True, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=2.0, alpha=0.75, zorder=2))

    # Saddle arrows at interior point
    ax.scatter([0], [0.05], s=36, color=DARK, zorder=5)
    arrow(ax, (0, 0.05), (0.52, 0.05), color=RED, lw=1.5, mutation_scale=9)
    arrow(ax, (0, 0.05), (-0.52, 0.05), color=RED, lw=1.5, mutation_scale=9)
    arrow(ax, (0, 0.58), (0, 0.14), color=BLUE, lw=1.5, mutation_scale=9)
    arrow(ax, (0, -0.48), (0, -0.04), color=BLUE, lw=1.5, mutation_scale=9)
    ax.text(0.56, 0.05, r"$V\downarrow$", va="center", fontsize=10.5, color=RED)
    ax.text(0.08, 0.56, r"$V\uparrow$", fontsize=10.5, color=BLUE)
    ax.text(-0.98, 0.92, r"$\mathcal{S}: V|_{\mathcal{S}}\;\mathrm{fixed}$", fontsize=10.8, color=PURPLE, fontweight="bold")
    ax.text(-0.82, -0.58, r"$\mathcal{V}$", fontsize=12.5, color=DARK)
    ax.text(0.0, -1.26, r"Extrema only on $\mathcal{S}$ (Uniqueness)", ha="center", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.1)
    save_fig(fig, "ch3-concept-mean-value-extremum")


def make_ch3_concept_image_sphere():
    fig, ax = plt.subplots(figsize=(6.0, 3.2))
    ax.set_xlim(-1.6, 3.4)
    ax.set_ylim(-1.45, 1.50)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    a = 2.55
    b = R ** 2 / a

    # Conducting sphere
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=2.0, alpha=0.75, zorder=2))
    ax.plot([-1.4, 3.2], [0, 0], color=MUTED, lw=1.1, ls=":")
    ax.scatter([0], [0], s=26, color=DARK, zorder=5)
    ax.text(-0.18, -0.22, r"$O$", fontsize=11.5, color=DARK)

    # Real charge q and image q'
    charge_dot(ax, a, 0, "+", r"$q$", offset=(0.12, 0.12), radius=0.09)
    charge_dot(ax, b, 0, "-", r"$q' = -\frac{R}{a}q$", offset=(-0.10, -0.34), radius=0.08, fontsize=10.8)

    # Optional center image q''
    ax.scatter([0], [0], s=34, color=GREEN, zorder=6)
    ax.text(-0.50, 0.42, r"$q''$ (if $V_0\neq 0$)", ha="center", fontsize=9.2, color=GREEN)
    arrow(ax, (-0.38, 0.32), (-0.04, 0.04), color=GREEN, lw=1.1, mutation_scale=8)

    # Point P on sphere surface
    th = np.deg2rad(54)
    P = (R * np.cos(th), R * np.sin(th))
    ax.scatter([P[0]], [P[1]], s=34, color=DARK, zorder=6)
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.3)
    ax.plot([P[0], a], [P[1], 0], color=RED, lw=1.5, ls="--")
    ax.plot([P[0], b], [P[1], 0], color=BLUE, lw=1.5, ls="--")

    ax.text(0.24, 0.50, r"$R$", fontsize=11.5, color=DARK)
    ax.text(1.65, 0.56, r"$\mathfrak{r}$", fontsize=12, color=RED)
    ax.text(0.58, 0.42, r"$\mathfrak{r}'$", fontsize=12, color=BLUE)
    angle_arc(ax, (0, 0), 0.30, 0, 54, label=r"$\theta$", fontsize=11)

    # Distance markers a and b
    double_arrow(ax, (0, -0.62), (b, -0.62), color=BLUE, lw=1.1, mutation_scale=8)
    ax.text(0.5 * b, -0.82, r"$b = \frac{R^2}{a}$", ha="center", fontsize=9.8, color=BLUE)
    double_arrow(ax, (0, -1.24), (a, -1.24), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0.5 * a, -1.42, r"$a$", ha="center", fontsize=11.5, color=SLATE)

    ax.text(0.95, 1.24, r"On $r=R$: $V = 0$ via $\frac{q}{\mathfrak{r}} + \frac{q'}{\mathfrak{r}'} = 0$", ha="center", fontsize=11.2, color=DARK)
    save_fig(fig, "ch3-concept-image-sphere")


def make_ch3_concept_separation_modes():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.1))

    # Left: Cartesian oscillatory vs exponential modes
    ax = axes[0]
    ax.set_xlim(-0.35, 3.3)
    ax.set_ylim(-0.35, 2.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Slot outline y=0, y=a, x=0
    ax.fill_between([0, 2.8], [0, 0], [1.65, 1.65], color=BLUE_SOFT, alpha=0.65, zorder=1)
    ax.plot([0, 2.8], [0, 0], color=DARK, lw=2.2)
    ax.plot([0, 2.8], [1.65, 1.65], color=DARK, lw=2.2)
    ax.plot([0, 0], [0, 1.65], color=RED, lw=2.8, zorder=4)
    ax.text(1.4, -0.22, r"$V = 0$ (oscillatory $\sin\frac{n\pi y}{a}$)", ha="center", fontsize=10.2, color=DARK)
    ax.text(1.4, 1.78, r"$V = 0$", ha="center", fontsize=10.5, color=DARK)
    ax.text(-0.28, 0.82, r"$V_0(y)$", rotation=90, va="center", fontsize=10.8, color=RED)

    # Sketch n=1 and n=2 standing wave profiles along y at x=0.4
    yy = np.linspace(0, 1.65, 80)
    ax.plot(0.25 + 0.35 * np.sin(np.pi * yy / 1.65), yy, color=BLUE, lw=1.7)
    ax.plot(0.25 + 0.22 * np.sin(2 * np.pi * yy / 1.65), yy, color=GREEN, lw=1.4, ls="--")

    # Exponential decay along x
    xx = np.linspace(0.65, 2.75, 80)
    ax.plot(xx, 0.82 + 0.60 * np.exp(-1.5 * (xx - 0.65)), color=PURPLE, lw=1.8)
    ax.text(1.85, 1.25, r"$e^{-n\pi x/a}$", fontsize=11, color=PURPLE)
    ax.text(1.5, 2.12, r"Cartesian: $X(x)Y(y)$", ha="center", fontsize=11.5, fontweight="bold", color=DARK)

    # Right: Spherical Legendre Polynomials P_l(x)
    ax = axes[1]
    ax.set_position([0.56, 0.16, 0.40, 0.72])
    x = np.linspace(-1, 1, 200)
    P0 = np.ones_like(x)
    P1 = x
    P2 = 0.5 * (3 * x ** 2 - 1)
    P3 = 0.5 * (5 * x ** 3 - 3 * x)
    ax.axhline(0, color=MUTED, lw=0.8)
    ax.axvline(0, color=MUTED, lw=0.8)
    ax.plot(x, P0, color=SLATE, lw=1.4, ls=":", label=r"$P_0=1$")
    ax.plot(x, P1, color=BLUE, lw=1.7, label=r"$P_1$")
    ax.plot(x, P2, color=RED, lw=1.7, label=r"$P_2$")
    ax.plot(x, P3, color=GREEN, lw=1.7, label=r"$P_3$")
    ax.set_xlim(-1.05, 1.05)
    ax.set_ylim(-1.15, 1.25)
    ax.set_xlabel(r"$x = \cos\theta$", fontsize=10.5, color=DARK)
    ax.set_title(r"Spherical: $P_l(\cos\theta)$ ($r^l$ vs $r^{-l-1}$)", fontsize=11, color=DARK, pad=6)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True, framealpha=0.9, ncol=2)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    save_fig(fig, "ch3-concept-separation-modes")


def make_ch3_concept_multipole_hierarchy():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.8))
    for ax in axes:
        ax.set_xlim(-1.5, 1.5)
        ax.set_ylim(-1.5, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

    # Panel 1: Monopole (1/r)
    ax = axes[0]
    charge_dot(ax, 0, 0.10, "+", r"$Q$", offset=(0.14, 0.14), radius=0.12)
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.20 * np.cos(ang), 0.10 + 0.20 * np.sin(ang)),
              (0.95 * np.cos(ang), 0.10 + 0.95 * np.sin(ang)), color=BLUE, lw=1.4, mutation_scale=9)
    ax.text(0, 1.25, r"Monopole ($n=0$)", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$V \propto \frac{1}{r},\quad E \propto \frac{1}{r^2}$", ha="center", fontsize=11, color=DARK)

    # Panel 2: Dipole (1/r^2)
    ax = axes[1]
    charge_dot(ax, 0, -0.35, "-", r"$-q$", offset=(-0.45, -0.05), radius=0.10)
    charge_dot(ax, 0, 0.55, "+", r"$+q$", offset=(-0.45, -0.05), radius=0.10)
    arrow(ax, (0.22, -0.32), (0.22, 0.52), color=GREEN, lw=2.2, mutation_scale=12)
    ax.text(0.32, 0.10, r"$\vec{p}=q\vec{d}$", fontsize=11.5, color=GREEN, fontweight="bold")
    # Curved dipole field loops
    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.12, 0.55), (sgn * 0.12, -0.35), color=BLUE, lw=1.3, mutation_scale=9, rad=sgn * 0.85, alpha=0.75)
    ax.text(0, 1.25, r"Dipole ($n=1$)", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$V \propto \frac{\cos\theta}{r^2},\quad E \propto \frac{1}{r^3}$", ha="center", fontsize=11, color=DARK)

    # Panel 3: Quadrupole (1/r^3)
    ax = axes[2]
    d = 0.45
    ax.plot([-d, d, d, -d, -d], [0.10 - d, 0.10 - d, 0.10 + d, 0.10 + d, 0.10 - d], color=SLATE, lw=1.1, ls="--")
    charge_dot(ax, d, 0.10 + d, "+", r"$+q$", offset=(0.12, 0.10), radius=0.09)
    charge_dot(ax, -d, 0.10 - d, "+", r"$+q$", offset=(-0.40, -0.18), radius=0.09)
    charge_dot(ax, -d, 0.10 + d, "-", r"$-q$", offset=(-0.40, 0.10), radius=0.09)
    charge_dot(ax, d, 0.10 - d, "-", r"$-q$", offset=(0.12, -0.18), radius=0.09)
    ax.text(0, 1.25, r"Quadrupole ($n=2$)", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$V \propto \frac{P_2}{r^3},\quad E \propto \frac{1}{r^4}$", ha="center", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-concept-multipole-hierarchy")


def make_ch3_concept_reciprocity_dipole():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.0))

    # Left: Green's Reciprocity Theorem
    ax = axes[0]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((-0.78, 0.25), 0.56, facecolor=RED_FILL, edgecolor=RED, lw=1.6))
    ax.text(-0.78, 0.25, r"$\rho_1 \to V_1$", ha="center", va="center", fontsize=11.5, color=RED_DARK)
    ax.add_patch(Circle((0.78, 0.25), 0.56, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.6))
    ax.text(0.78, 0.25, r"$\rho_2 \to V_2$", ha="center", va="center", fontsize=11.5, color=BLUE)

    double_arrow(ax, (-0.16, 0.25), (0.16, 0.25), color=DARK, lw=1.6, mutation_scale=10)
    ax.text(0, 1.15, "Green's Reciprocity", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0, -0.95, r"$\int \rho_1 V_2\,d\tau = \int \rho_2 V_1\,d\tau$", ha="center", fontsize=11.8, color=DARK)

    # Right: Pure Dipole Field + Contact Delta Term
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.4, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Small sphere around origin showing contact term
    ax.add_patch(Circle((0, 0.15), 0.34, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.5, ls="--", zorder=2))
    arrow(ax, (0, -0.05), (0, 0.42), color=RED, lw=2.4, mutation_scale=12, zorder=5)
    ax.text(0.14, 0.25, r"$\vec{p}$", fontsize=12.5, color=RED, fontweight="bold")
    # Downward delta contact arrow inside sphere
    arrow(ax, (-0.14, 0.28), (-0.14, -0.02), color=PURPLE, lw=2.0, mutation_scale=10, zorder=5)

    for sgn in (-1, 1):
        arrow(ax, (sgn * 0.16, 0.48), (sgn * 0.16, -0.18), color=BLUE, lw=1.4, mutation_scale=10, rad=sgn * 0.95)
        arrow(ax, (sgn * 0.28, 0.42), (sgn * 0.28, -0.12), color=BLUE, lw=1.2, mutation_scale=9, rad=sgn * 1.25, alpha=0.7)

    ax.text(0, 1.15, r"Exact Ideal Dipole $\vec{E}_{\mathrm{dip}}$", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0, -0.98, r"$\vec{E}_{\mathrm{dip}} = \frac{3(\vec{p}\cdot\hat{r})\hat{r}-\vec{p}}{4\pi\epsilon_0 r^3} - \frac{\vec{p}}{3\epsilon_0}\delta^3(\vec{r})$", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch3-concept-reciprocity-dipole")


if __name__ == "__main__":
    names = [
        "ch3-concept-mean-value-extremum",
        "ch3-concept-image-sphere",
        "ch3-concept-separation-modes",
        "ch3-concept-multipole-hierarchy",
        "ch3-concept-reciprocity-dipole",
    ]
    make_ch3_concept_mean_value_extremum()
    make_ch3_concept_image_sphere()
    make_ch3_concept_separation_modes()
    make_ch3_concept_multipole_hierarchy()
    make_ch3_concept_reciprocity_dipole()
    make_contact_sheet(names, "sheet_ch3_concepts", ncols=3)
    print("Generated Chapter 3 concept diagrams.")
