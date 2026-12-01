"""Generate Chapter 4 Section 4.5 review problem diagrams (Prob. 4.29 - 4.43)."""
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


def make_p4_29():
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    ax.set_xlim(-0.85, 2.85)
    ax.set_ylim(-1.15, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    arrow(ax, (-0.5, 0), (2.6, 0), color=MUTED, lw=1.0, mutation_scale=8)
    arrow(ax, (0, -0.95), (0, 1.30), color=MUTED, lw=1.0, mutation_scale=8)
    ax.text(2.64, -0.05, r"$y$", fontsize=11.5, color=SLATE)
    ax.text(0.08, 1.24, r"$z$", fontsize=11.5, color=SLATE)

    r = 1.70
    arrow(ax, (0, -0.18), (0, 0.36), color=RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(-0.30, 0.16, r"$\mathbf{p}_1$", fontsize=12, color=RED, fontweight="bold")
    arrow(ax, (r - 0.22, 0), (r + 0.36, 0), color=BLUE, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(r + 0.38, 0.14, r"$\mathbf{p}_2$", fontsize=12, color=BLUE, fontweight="bold")

    # Equal and opposite forces F1 (down) and F2 (up)
    arrow(ax, (0.14, 0.0), (0.14, -0.68), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(0.24, -0.52, r"$\mathbf{F}_1$", fontsize=11.5, color=GREEN, fontweight="bold")
    arrow(ax, (r, 0.12), (r, 0.80), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(r + 0.12, 0.62, r"$\mathbf{F}_2$", fontsize=11.5, color=GREEN, fontweight="bold")

    ax.text(0.95, -0.98, r"About origin: $\mathbf{N}_2 = (\mathbf{p}_2\times\mathbf{E}_1) + (\mathbf{r}\times\mathbf{F}_2) = -\mathbf{N}_1$", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch4-p4-29")


def make_p4_30():
    fig, ax = plt.subplots(figsize=(5.6, 3.1))
    ax.set_xlim(-1.8, 2.2)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Diverging tilted plates
    ax.plot([-1.45, 1.65], [0.45, 1.05], color=DARK, lw=2.8)
    ax.plot([-1.45, 1.65], [-0.45, -1.05], color=DARK, lw=2.8)
    ax.text(-1.52, 0.50, r"$+V$", ha="right", fontsize=11, color=RED_DARK, fontweight="bold")
    ax.text(-1.52, -0.52, r"$-V$", ha="right", fontsize=11, color=BLUE, fontweight="bold")

    # Bulging field lines from +V to -V
    for xx, rad in [(-0.85, -0.10), (-0.15, -0.22), (0.85, -0.28)]:
        arrow(ax, (xx, 0.56 + 0.19 * xx), (xx, -0.56 - 0.19 * xx), color=BLUE, lw=1.3, mutation_scale=9, rad=rad, alpha=0.65)

    # Dipole p pointing +y at center, net force to right (+x)
    arrow(ax, (0.0, -0.22), (0.0, 0.28), color=RED, lw=2.5, mutation_scale=11, zorder=5)
    ax.text(-0.26, 0.14, r"$\mathbf{p}$", fontsize=12, color=RED, fontweight="bold")
    arrow(ax, (0.14, 0.0), (0.86, 0.0), color=GREEN, lw=2.2, mutation_scale=12, zorder=6)
    ax.text(0.50, 0.18, r"$\mathbf{F}_{\mathrm{net}}$ ($+\hat{\mathbf{x}}$)", ha="center", fontsize=10.2, color=GREEN, fontweight="bold")
    ax.text(0.1, -1.22, "Bulging field pulls dipole toward weaker field ($+x$)", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch4-p4-30")


def make_p4_31():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.85, 2.25)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=MUTED, lw=2.2, ls="--"))
    charge_dot(ax, 0, 0, "+", r"$Q$", offset=(-0.22, -0.22), radius=0.095, color=RED)

    # Tangential dipole p = p phi-hat at (R, 0)
    arrow(ax, (R, -0.22), (R, 0.34), color=BLUE, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(R + 0.16, 0.18, r"$\mathbf{p}$", fontsize=12, color=BLUE, fontweight="bold")
    arrow(ax, (R - 0.22, 0.10), (R - 0.22, 0.65), color=GREEN, lw=1.9, mutation_scale=10, zorder=5)
    ax.text(R - 0.30, 0.56, r"$\mathbf{F}_e$", ha="right", fontsize=11, color=GREEN, fontweight="bold")

    # Constraint force opposing F_e from track
    arrow(ax, (R + 0.22, 0.0), (R - 0.04, -0.38), color=AMBER, lw=1.6, mutation_scale=9, zorder=4)
    ax.text(R + 0.28, -0.35, "Track\nconstraint", fontsize=9.2, color=AMBER, fontweight="bold")
    ax.text(0.1, -1.30, r"$U = -\mathbf{p}\cdot\mathbf{E} = 0$ everywhere $\Rightarrow$ no net work", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch4-p4-31")


def make_p4_32():
    fig, ax = plt.subplots(figsize=(5.4, 3.1))
    ax.set_xlim(-1.85, 2.15)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 1.0, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, ls="--"))
    ax.scatter([0], [0.05], s=36, color=DARK, zorder=5)
    ax.text(-0.18, -0.14, r"$P$", fontsize=12, color=DARK, fontweight="bold")
    arrow(ax, (0, 0.05), (0, 0.62), color=RED, lw=2.0, mutation_scale=11, zorder=4)
    ax.text(0.0, 0.72, r"$\mathbf{E}(P) = E_z\hat{\mathbf{z}}$", ha="center", fontsize=10.2, color=RED)

    ax.text(1.52, 0.62, r"$|\mathbf{E}(P)| \leq \langle |\mathbf{E}| \rangle_S$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0, -1.24, r"No local max of $E^2$ $\Rightarrow$ atom ($\mathbf{F}=\frac{1}{2}\alpha\nabla E^2$) cannot trap", ha="center", fontsize=9.8, color=DARK)
    save_fig(fig, "ch4-p4-32")


def make_p4_33():
    fig, ax = plt.subplots(figsize=(5.5, 3.2))
    ax.set_xlim(-1.4, 2.35)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    s = 0.72
    dx, dy = 0.36, 0.30
    f = [(-s, -s), (s, -s), (s, s), (-s, s)]
    b = [(x + dx, y + dy) for x, y in f]
    ax.add_patch(Polygon(f, closed=True, facecolor=RED_FILL, edgecolor=DARK, lw=1.6, alpha=0.65, zorder=2))
    ax.add_patch(Polygon([f[1], b[1], b[2], f[2]], closed=True, facecolor=RED_FILL, edgecolor=DARK, lw=1.5, alpha=0.45, zorder=2))
    ax.add_patch(Polygon([f[3], f[2], b[2], b[3]], closed=True, facecolor=RED_FILL, edgecolor=DARK, lw=1.5, alpha=0.55, zorder=2))

    ax.text(0.0, 0.0, r"$\rho_b = -3k$", ha="center", va="center", fontsize=11.5, color=RED_DARK, fontweight="bold", zorder=4)
    ax.text(1.62, 0.45, r"$\sigma_b = \frac{ka}{2}$" + "\n" + r"on 6 faces", ha="center", fontsize=10.5, color=BLUE)
    ax.text(0.35, -1.24, r"Cube side $a$: $Q_{\mathrm{vol}} + Q_{\mathrm{surf}} = -3ka^3 + 3ka^3 = 0$", ha="center", fontsize=10, color=DARK)
    save_fig(fig, "ch4-p4-33")


def make_p4_34():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 2.9))

    # Left: Capacitor geometry with graded dielectric
    ax = axes[0]
    ax.set_xlim(-1.5, 1.8)
    ax.set_ylim(-0.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    # Gradient shading via thin strips
    for k in range(20):
        y0 = k * 0.05
        ax.add_patch(Rectangle((-1.0, y0), 2.0, 0.05, facecolor=BLUE, alpha=0.05 + 0.018 * k, edgecolor="none"))
    ax.plot([-1.15, 1.15], [0, 0], color=DARK, lw=2.8)
    ax.plot([-1.15, 1.15], [1.0, 1.0], color=DARK, lw=2.8)
    ax.text(0, -0.22, r"$x=0\;(V,\;\epsilon_r=1)$", ha="center", fontsize=9.8, color=RED_DARK)
    ax.text(0, 1.12, r"$x=d\;(0,\;\epsilon_r=2)$", ha="center", fontsize=9.8, color=BLUE)
    ax.text(0, 0.50, r"$\epsilon_r(x)=1+x/d$", ha="center", va="center", fontsize=10.5, color=DARK, fontweight="bold")

    # Right: E(x) and |rho_b(x)| profiles
    ax = axes[1]
    u = np.linspace(0, 1, 200)
    ax.plot(u, 1.0 / (1 + u), color=BLUE, lw=2.0, label=r"$E(x) \propto (1+x/d)^{-1}$")
    ax.plot(u, 1.0 / (1 + u) ** 2, color=RED, lw=2.0, ls="--", label=r"$|\rho_b(x)| \propto (1+x/d)^{-2}$")
    ax.set_xlim(0, 1.02)
    ax.set_ylim(0, 1.15)
    ax.set_xticks([0, 0.5, 1.0])
    ax.set_xticklabels(["0", r"$d/2$", r"$d$"], fontsize=9.5)
    ax.set_xlabel(r"$x$", fontsize=10.5, color=DARK)
    ax.set_title("Normalized Field & Bound Charge", fontsize=10.5, color=DARK)
    ax.legend(loc="upper right", fontsize=8.2, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)

    fig.tight_layout(w_pad=1.1)
    save_fig(fig, "ch4-p4-34")


def make_p4_35():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-1.8, 2.3)
    ax.set_ylim(-1.40, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.02
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_FILL, edgecolor=RED, lw=2.2, alpha=0.7, zorder=1))
    charge_dot(ax, 0, 0, "+", r"$+q$", offset=(0.12, 0.12), radius=0.09, color=RED, zorder=5)
    ax.add_patch(Circle((0, 0), 0.22, facecolor="none", edgecolor=BLUE, lw=1.4, ls="--", zorder=4))
    ax.text(0, -0.34, r"$Q_{\mathrm{vol}} = -\frac{\chi_e}{1+\chi_e}q$", ha="center", fontsize=9.5, color=BLUE, fontweight="bold")
    ax.text(1.52, 0.65, r"$\sigma_b(R) > 0$" + "\n" + r"$Q_{\mathrm{surf}} = +\frac{\chi_e}{1+\chi_e}q$", ha="center", fontsize=9.8, color=RED_DARK)
    ax.text(-1.25, 0.95, r"$\chi_e, R$", fontsize=11, color=BLUE)
    save_fig(fig, "ch4-p4-35")


def make_p4_36():
    fig, axes = plt.subplots(1, 2, figsize=(7.8, 3.0))

    # Left: Interface refraction tan(theta2)/tan(theta1) = eps2/eps1
    ax = axes[0]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.fill_between([-1.4, 1.4], [-1.05, -1.05], [0, 0], color=BLUE_FILL, alpha=0.7)
    ax.plot([-1.4, 1.4], [0, 0], color=DARK, lw=2.0)
    ax.plot([0, 0], [-1.1, 1.1], color=MUTED, lw=1.1, ls="--")

    # Ray bending AWAY from normal when eps2 > eps1
    arrow(ax, (-0.42, 0.95), (0, 0), color=RED, lw=2.2, mutation_scale=11)
    arrow(ax, (0, 0), (1.05, -0.65), color=RED, lw=2.2, mutation_scale=11)
    angle_arc(ax, (0, 0), 0.36, 90, 114, label=r"$\theta_1$", fontsize=10.5)
    angle_arc(ax, (0, 0), 0.36, -90, -32, label=r"$\theta_2$", fontsize=10.5)
    ax.text(-1.25, 0.85, r"Air ($\epsilon_1$)", fontsize=10, color=DARK)
    ax.text(-1.25, -0.88, r"Dielectric ($\epsilon_2 > \epsilon_1$)", fontsize=10, color=BLUE)
    ax.text(0, -1.24, r"$\frac{\tan\theta_2}{\tan\theta_1} = \frac{\epsilon_2}{\epsilon_1}$ ($\theta_2 > \theta_1$)", ha="center", fontsize=10.5, color=DARK)

    # Right: Convex dielectric lens DEFOCUSING E-field
    ax = axes[1]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Biconvex lens shape
    t = np.linspace(-0.85, 0.85, 80)
    xl = 0.28 * (1 - (t / 0.85) ** 2)
    poly_pts = np.vstack([np.column_stack([xl, t]), np.column_stack([-xl[::-1], t[::-1]])])
    ax.add_patch(Polygon(poly_pts, closed=True, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, alpha=0.8))

    for sgn in (-1, 1):
        y0 = sgn * 0.55
        ax.plot([-1.35, -0.15], [y0, y0], color=RED, lw=1.6)
        ax.plot([-0.15, 0.15], [y0, y0 + sgn * 0.14], color=RED, lw=1.6)
        arrow(ax, (0.15, y0 + sgn * 0.14), (1.35, y0 + sgn * 0.48), color=RED, lw=1.6, mutation_scale=10)
    arrow(ax, (-1.35, 0), (1.35, 0), color=RED, lw=1.6, mutation_scale=10)
    ax.text(0, 1.12, "Convex Dielectric Lens", ha="center", fontsize=10.8, fontweight="bold", color=DARK)
    ax.text(0, -1.20, "Defocuses $\\mathbf{E}$-field lines!", ha="center", fontsize=10.5, color=RED_DARK, fontweight="bold")

    fig.tight_layout(w_pad=0.9)
    save_fig(fig, "ch4-p4-36")


def make_p4_37():
    fig, ax = plt.subplots(figsize=(5.3, 3.1))
    ax.set_xlim(-1.8, 2.2)
    ax.set_ylim(-1.35, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=BLUE_FILL, edgecolor=BLUE, lw=2.0, alpha=0.75))
    arrow(ax, (0, -0.22), (0, 0.34), color=RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(0.14, 0.08, r"$\mathbf{p}$", fontsize=12.5, color=RED, fontweight="bold")
    arrow(ax, (0, 0), (-R * 0.707, R * 0.707), color=DARK, lw=1.2, mutation_scale=9)
    ax.text(-0.52, 0.32, r"$R$", fontsize=11, color=DARK)
    ax.text(0.55, -0.58, r"$\epsilon_r$", fontsize=12, color=BLUE, fontweight="bold")
    ax.text(1.52, 0.25, r"$V_{\mathrm{out}} \propto \frac{3}{\epsilon_r+2}\frac{p\cos\theta}{r^2}$", ha="center", fontsize=10.2, color=DARK)
    save_fig(fig, "ch4-p4-37")


def make_p4_38():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-2.0, 2.1)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 200)
    vx = (1.45 + 0.10 * np.cos(2 * t)) * np.cos(t)
    vy = 0.05 + (0.95 + 0.08 * np.sin(3 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([vx, vy]), closed=True, facecolor=BLUE_SOFT, edgecolor=DARK, lw=2.0, zorder=1))
    ax.add_patch(Ellipse((-0.55, 0.05), 0.72, 0.56, facecolor=PURPLE_FILL, edgecolor=PURPLE, lw=1.6, zorder=2))
    ax.add_patch(Ellipse((0.55, 0.05), 0.72, 0.56, facecolor=GREEN_FILL, edgecolor=GREEN, lw=1.6, zorder=2))
    ax.text(-0.55, 0.05, r"$\chi_{e,1}$", ha="center", va="center", fontsize=11, color=PURPLE, fontweight="bold")
    ax.text(0.55, 0.05, r"$\chi_{e,2}$", ha="center", va="center", fontsize=11, color=GREEN, fontweight="bold")
    ax.text(0.0, 0.68, r"$\mathcal{V}$ with $\rho_f$, $V|_{\mathcal{S}}$ fixed", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.0, -1.20, r"$\int_{\mathcal{V}}\epsilon E_3^2\,d\tau = -\oint_{\mathcal{S}}V_3\mathbf{D}_3\cdot d\mathbf{a} = 0$", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-38")


def make_p4_39():
    fig, axes = plt.subplots(1, 3, figsize=(8.6, 2.8))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")

    R = 0.62
    # (1) Half-embedded z < 0 (Works!)
    ax = axes[0]
    ax.add_patch(Rectangle((-1.25, -1.05), 2.50, 1.05, facecolor=BLUE_FILL, edgecolor="none", alpha=0.65))
    ax.plot([-1.25, 1.25], [0, 0], color=BLUE, lw=1.4, ls="--")
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8, zorder=3))
    ax.text(0, 0, r"$V_0$", ha="center", va="center", fontsize=10.5, color=DARK, fontweight="bold", zorder=4)
    ax.text(0, 1.05, r"Half-embedded ($z<0$)", ha="center", fontsize=9.8, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$\mathbf{P}\cdot\hat{n}=0$ on $z=0$ (Works)", ha="center", fontsize=9.2, color=GREEN, fontweight="bold")

    # (2) Offset plane z = z0 (Fails!)
    ax = axes[1]
    z0 = -0.28
    ax.add_patch(Rectangle((-1.25, -1.05), 2.50, 1.05 + z0, facecolor=BLUE_FILL, edgecolor="none", alpha=0.65))
    ax.plot([-1.25, 1.25], [z0, z0], color=RED, lw=1.6, ls="--")
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8, zorder=3))
    ax.text(0, 0, r"$V_0$", ha="center", va="center", fontsize=10.5, color=DARK, fontweight="bold", zorder=4)
    ax.text(0, 1.05, r"(a) Offset $z = z_0 \neq 0$", ha="center", fontsize=9.8, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$\mathbf{P}\cdot\hat{z}\neq 0$ (Fails!)", ha="center", fontsize=9.2, color=RED_DARK, fontweight="bold")

    # (3) Wedge / cone through center (Works!)
    ax = axes[2]
    ax.add_patch(Polygon([(0, 0), (-1.2, -1.05), (1.2, -1.05)], closed=True, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.3, ls="--", alpha=0.65))
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8, zorder=3))
    ax.text(0, 0, r"$V_0$", ha="center", va="center", fontsize=10.5, color=DARK, fontweight="bold", zorder=4)
    ax.text(0, 1.05, r"(b) Cone through $O$", ha="center", fontsize=9.8, fontweight="bold", color=DARK)
    ax.text(0, -1.28, r"$\hat{r}\cdot\hat{n}=0$ on cone (Works)", ha="center", fontsize=9.2, color=GREEN, fontweight="bold")

    fig.tight_layout(w_pad=0.6)
    save_fig(fig, "ch4-p4-39")


def make_p4_40():
    fig, ax = plt.subplots(figsize=(5.6, 3.0))
    ax.set_xlim(-1.0, 3.3)
    ax.set_ylim(-1.15, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Fine line charge lambda vertically at x=0
    ax.plot([0, 0], [-0.95, 1.15], color=RED, lw=3.2)
    ax.text(-0.18, 0.85, r"$+\lambda$", ha="right", fontsize=12, color=RED, fontweight="bold")

    # Tiny dielectric sphere at x = s
    s = 2.2
    ax.add_patch(Circle((s, 0.10), 0.30, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8, zorder=3))
    ax.text(s, 0.56, r"Sphere ($R\ll s,\;\chi_e$)", ha="center", fontsize=10, color=BLUE)
    arrow(ax, (s - 0.35, 0.10), (s - 1.05, 0.10), color=GREEN, lw=2.2, mutation_scale=12, zorder=4)
    ax.text(s - 0.72, 0.28, r"$\mathbf{F}$", ha="center", fontsize=12, color=GREEN, fontweight="bold")

    double_arrow(ax, (0.06, -0.58), (s, -0.58), color=SLATE, lw=1.2, mutation_scale=9)
    ax.text(0.5 * s, -0.82, r"$s$", ha="center", fontsize=11.5, color=SLATE)
    save_fig(fig, "ch4-p4-40")


def make_p4_41():
    fig, ax = plt.subplots(figsize=(5.5, 3.1))
    ax.set_xlim(-1.8, 2.3)
    ax.set_ylim(-1.35, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 0.92, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, ls="--"))
    arrow(ax, (-0.28, 0.05), (0.32, 0.05), color=RED, lw=2.4, mutation_scale=12, zorder=4)
    ax.text(0.02, 0.24, r"$\mathbf{p} = \alpha\mathbf{E}_{\mathrm{else}}$", ha="center", fontsize=10.8, color=RED, fontweight="bold")
    arrow(ax, (0, 0.05), (-0.75, -0.45), color=DARK, lw=1.2, mutation_scale=9)
    ax.text(-0.52, -0.14, r"$R$", fontsize=11, color=DARK)
    ax.text(0, -0.55, r"$N = \left(\frac{4}{3}\pi R^3\right)^{-1}$", ha="center", fontsize=10.2, color=DARK)
    ax.text(1.55, 0.35, r"$\mathbf{E} = \mathbf{E}_{\mathrm{else}} + \mathbf{E}_{\mathrm{self}}$", ha="center", fontsize=10.5, color=BLUE)
    ax.text(0.25, -1.20, r"$\alpha = \frac{3\epsilon_0}{N}\left(\frac{\epsilon_r - 1}{\epsilon_r + 2}\right)$ (Clausius-Mossotti)", ha="center", fontsize=10.5, color=DARK)
    save_fig(fig, "ch4-p4-41")


def make_p4_42():
    fig, ax = plt.subplots(figsize=(5.5, 3.0))
    gases = [r"$\mathrm{H}_2$", r"$\mathrm{He}$", r"$\mathrm{Ne}$", r"$\mathrm{Ar}$"]
    pred = [2.3e-4, 0.70e-4, 1.35e-4, 5.6e-4]
    expt = [2.5e-4, 0.65e-4, 1.3e-4, 5.2e-4]

    x = np.arange(len(gases))
    w = 0.34
    ax.bar(x - 0.5 * w, [v * 1e4 for v in pred], width=w, color=BLUE_FILL, edgecolor=BLUE, lw=1.4, label=r"Predicted $N\alpha/\epsilon_0$")
    ax.bar(x + 0.5 * w, [v * 1e4 for v in expt], width=w, color=RED_FILL, edgecolor=RED, lw=1.4, label=r"Table 4.2 $\chi_e$")

    ax.set_xticks(x)
    ax.set_xticklabels(gases, fontsize=10.5)
    ax.set_ylabel(r"Susceptibility $\chi_e \times 10^4$", fontsize=10, color=DARK)
    ax.set_title("Clausius-Mossotti Check on Gases (STP)", fontsize=10.8, color=DARK)
    ax.legend(loc="upper left", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=9, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    save_fig(fig, "ch4-p4-42")


def make_p4_43():
    fig, ax = plt.subplots(figsize=(5.5, 3.0))
    x = np.linspace(0.02, 8.0, 300)
    L = 1.0 / np.tanh(x) - 1.0 / x
    x_lin = np.linspace(0, 2.7, 100)

    ax.axhline(1.0, color=MUTED, lw=1.1, ls="--")
    ax.plot(x_lin, x_lin / 3.0, color=GREEN, lw=1.6, ls=":", label=r"Linear regime: $\frac{x}{3}$ ($kT \gg pE$)")
    ax.plot(x, L, color=RED, lw=2.3, label=r"Langevin: $\coth x - \frac{1}{x}$")
    ax.text(6.0, 1.04, "Saturation ($P \\to Np$)", ha="center", fontsize=9.5, color=SLATE)

    ax.set_xlim(0, 8.1)
    ax.set_ylim(0, 1.18)
    ax.set_xlabel(r"$x = pE/(kT)$", fontsize=10.5, color=DARK)
    ax.set_ylabel(r"$P/(Np)$", fontsize=10.5, color=DARK)
    ax.set_title("Langevin Polarization Curve for Polar Dielectrics", fontsize=10.5, color=DARK)
    ax.legend(loc="lower right", fontsize=8.5, frameon=True)
    ax.tick_params(labelsize=8.5, colors=SLATE)
    for sp in ("top", "right"):
        ax.spines[sp].set_visible(False)
    save_fig(fig, "ch4-p4-43")


if __name__ == "__main__":
    names = [f"ch4-p4-{i:02d}" for i in range(29, 44)]
    make_p4_29()
    make_p4_30()
    make_p4_31()
    make_p4_32()
    make_p4_33()
    make_p4_34()
    make_p4_35()
    make_p4_36()
    make_p4_37()
    make_p4_38()
    make_p4_39()
    make_p4_40()
    make_p4_41()
    make_p4_42()
    make_p4_43()
    make_contact_sheet(names[:8], "sheet_ch4_sec5a", ncols=4)
    make_contact_sheet(names[8:], "sheet_ch4_sec5b", ncols=4)
    print("Generated Chapter 4 Section 4.5 diagrams.")
