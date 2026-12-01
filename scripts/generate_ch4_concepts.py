"""Generate Chapter 4 (Electric Fields in Matter) concept diagrams."""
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


def make_ch4_concept_polarization():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.0))

    # Left: Induced dipole (stretching of electron cloud)
    ax = axes[0]
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    for yy in [-0.95, 0.95]:
        arrow(ax, (-1.55, yy), (1.65, yy), color=BLUE, lw=1.4, mutation_scale=10, alpha=0.65)
    ax.text(1.45, 1.12, r"$\vec{E}$", fontsize=12, color=BLUE, fontweight="bold")

    # Shifted electron cloud (-q) centered at x=-0.25, nucleus (+q) at x=+0.25
    ax.add_patch(Circle((-0.25, 0.05), 0.68, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, alpha=0.8, zorder=2))
    ax.text(-0.58, 0.35, r"$-q$", fontsize=11.5, color=BLUE, fontweight="bold")
    ax.scatter([-0.25], [0.05], s=20, color=BLUE, zorder=4)
    charge_dot(ax, 0.28, 0.05, "+", r"$+q$", offset=(0.10, 0.14), radius=0.085, color=RED, zorder=5)

    double_arrow(ax, (-0.25, -0.22), (0.28, -0.22), color=DARK, lw=1.2, mutation_scale=8)
    ax.text(0.02, -0.44, r"$d$", ha="center", fontsize=11, color=DARK)
    arrow(ax, (-0.25, -0.78), (0.28, -0.78), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(0.02, -0.98, r"$\vec{p} = \alpha\vec{E}$", ha="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(0.0, 1.24, "Induced Dipoles (Stretching)", ha="center", fontsize=11, fontweight="bold", color=DARK)

    # Right: Permanent dipoles aligning -> macroscopic P
    ax = axes[1]
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((-1.25, -0.68), 2.50, 1.40, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=1.7, alpha=0.55, zorder=1))
    for xx in [-0.78, 0.0, 0.78]:
        for yy in [-0.30, 0.32]:
            arrow(ax, (xx - 0.22, yy), (xx + 0.22, yy), color=RED, lw=1.8, mutation_scale=10, zorder=3)
            ax.scatter([xx - 0.22], [yy], s=22, color=BLUE, zorder=4)
            ax.scatter([xx + 0.22], [yy], s=22, color=RED, zorder=4)
    arrow(ax, (-1.45, 0.96), (1.45, 0.96), color=BLUE, lw=1.6, mutation_scale=11)
    ax.text(1.52, 0.96, r"$\vec{E}$", va="center", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(0.0, 1.24, r"Alignment & Polarization $\vec{P}$", ha="center", fontsize=11, fontweight="bold", color=DARK)
    ax.text(0.0, -1.05, r"$\vec{P} \equiv \frac{\text{dipole moment}}{\text{unit volume}},\quad \vec{N} = \vec{p}\times\vec{E}$", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-concept-polarization")


def make_ch4_concept_bound_charges():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.0))

    # Left: Oblique slice -> sigma_b = P . n_hat
    ax = axes[0]
    ax.set_xlim(-1.8, 2.0)
    ax.set_ylim(-1.25, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Polarized cylinder/tube sliced obliquely at right end
    tube = Polygon([(-1.25, -0.48), (0.55, -0.48), (0.95, 0.48), (-1.25, 0.48)],
                   closed=True, facecolor=BLUE_SOFT, edgecolor=DARK, lw=1.8, zorder=1)
    ax.add_patch(tube)
    # Dipoles inside pointing right
    for yy in [-0.24, 0.0, 0.24]:
        for xx in [-0.95, -0.35, 0.25]:
            arrow(ax, (xx, yy), (xx + 0.36, yy), color=MUTED, lw=1.2, mutation_scale=8)
    # Bound + charges on oblique right face
    for t in [0.18, 0.50, 0.82]:
        px = 0.55 + t * 0.40
        py = -0.48 + t * 0.96
        ax.text(px + 0.10, py - 0.04, r"$+$", fontsize=10.5, color=RED, fontweight="bold")
    # Normal n-hat and P vector
    mid = (0.75, 0.0)
    arrow(ax, mid, (1.35, -0.25), color=GREEN, lw=2.0, mutation_scale=11, zorder=5)
    arrow(ax, mid, (1.40, 0.0), color=RED, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(1.42, -0.32, r"$\hat{n}$", fontsize=11.5, color=GREEN, fontweight="bold")
    ax.text(1.46, 0.04, r"$\vec{P}$", fontsize=11.5, color=RED, fontweight="bold")
    angle_arc(ax, mid, 0.36, -22, 0, label=r"$\theta$", fontsize=10)
    ax.text(-0.15, 0.78, "Oblique End Face", ha="center", fontsize=11, fontweight="bold", color=DARK)
    ax.text(0.0, -0.96, r"$\sigma_b = \vec{P}\cdot\hat{n} = P\cos\theta$", ha="center", fontsize=11.2, color=DARK)

    # Right: Nonuniform P -> rho_b = -div P
    ax = axes[1]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.25, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 180)
    vx = (0.95 + 0.08 * np.cos(2 * t)) * np.cos(t)
    vy = 0.05 + (0.72 + 0.06 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([vx, vy]), closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.65, zorder=1))
    # Outgoing P arrows across boundary
    for ang in np.linspace(-0.8, 0.8, 5):
        px, py = 0.85 * np.cos(ang), 0.05 + 0.65 * np.sin(ang)
        arrow(ax, (px, py), (px + 0.45 * np.cos(ang), py + 0.45 * np.sin(ang)), color=BLUE, lw=1.6, mutation_scale=10)
    ax.text(0.0, 0.05, r"$\rho_b$", ha="center", va="center", fontsize=14, color=RED_DARK, fontweight="bold")
    ax.text(0.0, 0.96, r"Volume $\mathcal{V}$ (nonuniform $\vec{P}$)", ha="center", fontsize=10.8, fontweight="bold", color=DARK)
    ax.text(0.0, -0.96, r"$\rho_b = -\nabla\cdot\vec{P}$", ha="center", fontsize=11.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-concept-bound-charges")


def make_ch4_concept_displacement_bc():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.0))

    # Left: Gauss's law for D
    ax = axes[0]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 180)
    sx = (1.10 + 0.10 * np.cos(2 * t)) * np.cos(t)
    sy = 0.08 + (0.82 + 0.07 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([sx, sy]), closed=True, facecolor=GREEN_FILL, edgecolor=GREEN, lw=1.8, ls="--", alpha=0.7, zorder=1))
    ax.text(-1.05, 0.82, r"$\mathcal{S}$", fontsize=12.5, color=GREEN, fontweight="bold")

    charge_dot(ax, -0.35, 0.20, "+", r"$q_f$", offset=(0.12, 0.06), radius=0.085, color=RED)
    charge_dot(ax, 0.32, -0.15, "-", r"$\rho_b$", offset=(0.12, -0.08), radius=0.075, color=BLUE)
    arrow(ax, (0.78, 0.64), (1.18, 0.96), color=GREEN, lw=1.8, mutation_scale=11)
    ax.text(1.20, 0.96, r"$\vec{D}$", fontsize=12, color=GREEN, fontweight="bold")

    ax.text(0.0, -1.06, r"$\vec{D} = \epsilon_0\vec{E} + \vec{P},\quad \oint_{\mathcal{S}} \vec{D}\cdot d\vec{a} = Q_{f,\mathrm{enc}}$", ha="center", fontsize=10.5, color=DARK)

    # Right: Boundary conditions across dielectric interface
    ax = axes[1]
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.fill_between([-1.6, 1.6], [0.10, 0.10], [1.05, 1.05], color=BLUE_SOFT, alpha=0.65)
    ax.fill_between([-1.6, 1.6], [-0.75, -0.75], [0.10, 0.10], color=PURPLE_FILL, alpha=0.65)
    ax.plot([-1.6, 1.6], [0.10, 0.10], color=RED, lw=2.2)
    ax.text(-1.45, 0.82, "Above ($\\epsilon_1$)", fontsize=10, color=BLUE)
    ax.text(-1.45, -0.60, "Below ($\\epsilon_2$)", fontsize=10, color=PURPLE)
    ax.text(1.15, 0.22, r"$\sigma_f$", fontsize=11.5, color=RED, fontweight="bold")

    # Pillbox + Amperian loop
    ax.add_patch(Rectangle((-0.95, -0.18), 0.72, 0.56, facecolor="none", edgecolor=GREEN, lw=1.7, ls="--", zorder=4))
    ax.add_patch(Rectangle((0.15, -0.18), 0.80, 0.56, facecolor="none", edgecolor=DARK, lw=1.5, ls=":", zorder=4))
    ax.text(-0.59, 0.52, "Pillbox", ha="center", fontsize=9.2, color=GREEN)
    ax.text(0.55, 0.52, "Loop", ha="center", fontsize=9.2, color=DARK)

    ax.text(0.05, -1.06, r"$D_{\mathrm{above}}^\perp - D_{\mathrm{below}}^\perp = \sigma_f,\quad \vec{E}_{\mathrm{above}}^\parallel = \vec{E}_{\mathrm{below}}^\parallel$", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-concept-displacement-bc")


def make_ch4_concept_linear_dielectric():
    fig, axes = plt.subplots(1, 2, figsize=(8.0, 3.0))

    # Left: Linear dielectric screening inside capacitor
    ax = axes[0]
    ax.set_xlim(-1.8, 1.8)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-1.3, 1.3], [0.75, 0.75], color=DARK, lw=3.0)
    ax.plot([-1.3, 1.3], [-0.55, -0.55], color=DARK, lw=3.0)
    ax.add_patch(Rectangle((-1.15, -0.45), 2.30, 1.10, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.5, alpha=0.65))
    ax.text(0, 0.92, r"$+\sigma_f$ (free)", ha="center", fontsize=10.2, color=RED_DARK, fontweight="bold")
    ax.text(0, -0.78, r"$-\sigma_f$ (free)", ha="center", fontsize=10.2, color=BLUE, fontweight="bold")
    ax.text(-0.65, 0.52, r"$-\sigma_b$", ha="center", fontsize=9.8, color=BLUE)
    ax.text(-0.65, -0.36, r"$+\sigma_b$", ha="center", fontsize=9.8, color=RED_DARK)

    arrow(ax, (0.35, 0.45), (0.35, -0.25), color=DARK, lw=2.0, mutation_scale=11)
    ax.text(0.50, 0.12, r"$\vec{E} = \frac{\vec{D}}{\epsilon} = \frac{\vec{E}_{\mathrm{vac}}}{\epsilon_r}$", fontsize=10.5, color=DARK)
    ax.text(0, -1.14, r"$\vec{P} = \epsilon_0\chi_e\vec{E},\quad \epsilon_r = 1 + \chi_e$", ha="center", fontsize=10.8, color=DARK)

    # Right: Force pulling dielectric slab into capacitor
    ax = axes[1]
    ax.set_xlim(-1.8, 1.9)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-1.2, 0.65], [0.65, 0.65], color=DARK, lw=3.0)
    ax.plot([-1.2, 0.65], [-0.45, -0.45], color=DARK, lw=3.0)
    # Slab partially inserted
    ax.add_patch(Rectangle((-0.25, -0.38), 1.65, 0.96, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=1.8, alpha=0.8))
    ax.text(0.85, 0.10, r"Dielectric" + "\n" + r"($\epsilon_r$)", ha="center", va="center", fontsize=10, color=PURPLE, fontweight="bold")
    # Fringing field line pulling slab left
    arrow(ax, (0.65, 0.65), (0.65, -0.45), color=BLUE, lw=1.3, ls="--", mutation_scale=9, rad=-0.55)
    arrow(ax, (0.05, 0.10), (-0.68, 0.10), color=RED, lw=2.4, mutation_scale=12, zorder=5)
    ax.text(-0.35, 0.28, r"$\vec{F}$", ha="center", fontsize=12, color=RED, fontweight="bold")
    ax.text(0.1, -1.12, r"$F_x = +\frac{1}{2}V^2\frac{dC}{dx}$ (both fixed $Q$ & $V$)", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch4-concept-linear-dielectric")


def make_ch4_concept_summary():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Three connected boxes: Free Charge (D), Total Field (E), Bound Charge (P)
    boxes = [
        (-2.05, 0.25, BLUE_FILL, BLUE, r"Free Charge $\rho_f, \sigma_f$" + "\n" + r"$\nabla\cdot\vec{D} = \rho_f$"),
        (0.0, 0.25, AMBER_FILL, AMBER, r"Total Field $\vec{E}$" + "\n" + r"$\vec{D} = \epsilon_0\vec{E} + \vec{P}$"),
        (2.05, 0.25, RED_FILL, RED, r"Bound Charge $\rho_b, \sigma_b$" + "\n" + r"$\rho_b=-\nabla\cdot\vec{P},\;\sigma_b=\vec{P}\cdot\hat{n}$"),
    ]
    for cx, cy, fc, ec, txt in boxes:
        ax.add_patch(Rectangle((cx - 0.88, cy - 0.45), 1.76, 0.90, facecolor=fc, edgecolor=ec, lw=1.8, zorder=2))
        ax.text(cx, cy, txt, ha="center", va="center", fontsize=9.6, color=DARK, zorder=3)

    double_arrow(ax, (-1.15, 0.25), (-0.90, 0.25), color=DARK, lw=1.5, mutation_scale=9)
    double_arrow(ax, (0.90, 0.25), (1.15, 0.25), color=DARK, lw=1.5, mutation_scale=9)

    ax.text(0.0, 1.10, "Linear Dielectric Closure & Energy", ha="center", fontsize=11.5, fontweight="bold", color=DARK)
    ax.text(0.0, -0.78, r"Linear media: $\vec{P} = \epsilon_0\chi_e\vec{E},\quad \vec{D} = \epsilon\vec{E},\quad W = \frac{1}{2}\int \vec{D}\cdot\vec{E}\,d\tau$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.0, -1.20, r"Dielectric force: $\mathbf{F} = \int (\mathbf{P}\cdot\nabla)\mathbf{E}_{\mathrm{ext}}\,d\tau$", ha="center", fontsize=10.5, color=PURPLE)
    save_fig(fig, "ch4-concept-summary")


if __name__ == "__main__":
    names = [
        "ch4-concept-polarization",
        "ch4-concept-bound-charges",
        "ch4-concept-displacement-bc",
        "ch4-concept-linear-dielectric",
        "ch4-concept-summary",
    ]
    make_ch4_concept_polarization()
    make_ch4_concept_bound_charges()
    make_ch4_concept_displacement_bc()
    make_ch4_concept_linear_dielectric()
    make_ch4_concept_summary()
    make_contact_sheet(names, "sheet_ch4_concepts", ncols=3)
    print("Generated Chapter 4 concept diagrams.")
