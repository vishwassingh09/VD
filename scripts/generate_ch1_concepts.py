"""Generate Chapter 1 Vector Analysis concept diagrams (§1.1 - §1.6)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def fig_vector_products():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Dot & Cross products (projection + parallelogram)
    ax1.set_xlim(-0.4, 2.8)
    ax1.set_ylim(-0.6, 1.85)
    ax1.text(1.2, 1.65, r"$\mathrm{Dot\ and\ Cross\ Products}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    pB = (1.1, 1.15)
    pA = (2.15, 0.0)
    poly = Polygon([(0, 0), pA, (pA[0] + pB[0], pA[1] + pB[1]), pB],
                   fc=u.BLUE_FILL, ec=u.SLATE, ls=":", lw=1.0, alpha=0.5, zorder=1)
    ax1.add_patch(poly)
    u.arrow(ax1, (0, 0), pA, color=u.RED, lw=2.3, mutation_scale=12, zorder=5)
    u.arrow(ax1, (0, 0), pB, color=u.BLUE, lw=2.3, mutation_scale=12, zorder=5)
    ax1.plot([pB[0], pB[0]], [0, pB[1]], ls="--", color=u.GREEN, lw=1.3, zorder=3)
    u.right_angle(ax1, (pB[0], 0), -0.11, 0.11, color=u.GREEN)
    u.angle_arc(ax1, (0, 0), 0.45, 0, np.degrees(np.arctan2(pB[1], pB[0])),
                label=r"$\theta$", label_pos=(0.56, 0.20), color=u.DARK, fontsize=10.5)
    ax1.text(1.55, -0.25, r"$\vec{A}$", color=u.RED, fontsize=11, fontweight="bold")
    ax1.text(0.42, 0.85, r"$\vec{B}$", color=u.BLUE, fontsize=11, fontweight="bold")
    ax1.text(0.55, -0.45, r"$B\cos\theta$", color=u.GREEN, fontsize=9.8, ha="center")
    ax1.text(1.70, 0.65, r"$\mathrm{Area}=|\vec{A}\times\vec{B}|$", color=u.BLUE, fontsize=9.5, ha="center")

    # Right: Separation vector script-r
    ax2.set_xlim(-0.4, 2.7)
    ax2.set_ylim(-0.6, 1.85)
    ax2.text(1.15, 1.65, r"$\mathrm{Separation\ Vector}\ \vec{\mathscr{r}}=\vec{r}-\vec{r}'$",
             fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    O = (0.0, 0.0)
    rp = (0.75, 1.15)
    rf = (2.15, 0.72)
    ax2.plot(*O, "o", color=u.DARK, ms=4.5)
    ax2.text(-0.16, -0.15, r"$O$", color=u.DARK, fontsize=10.5)
    u.arrow(ax2, O, rp, color=u.RED, lw=2.0, mutation_scale=11, zorder=5)
    u.arrow(ax2, O, rf, color=u.BLUE, lw=2.0, mutation_scale=11, zorder=5)
    u.arrow(ax2, rp, rf, color=u.GREEN, lw=2.3, mutation_scale=12, zorder=6)
    ax2.text(0.24, 0.68, r"$\vec{r}'$", color=u.RED, fontsize=11)
    ax2.text(1.18, 0.22, r"$\vec{r}$", color=u.BLUE, fontsize=11)
    ax2.text(1.55, 1.08, r"$\vec{\mathscr{r}}=\vec{r}-\vec{r}'$", color=u.GREEN, fontsize=10.5, fontweight="bold")
    ax2.plot(*rp, "o", color=u.RED, ms=4.5, zorder=6)
    ax2.plot(*rf, "o", color=u.BLUE, ms=4.5, zorder=6)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-concept-vector-products")


def fig_del_operators():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(8.4, 2.7), dpi=160)
    for ax in (ax1, ax2, ax3):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.4, 1.4)
        ax.set_ylim(-1.3, 1.45)

    # Panel 1: Gradient perpendicular to level contours
    ax1.text(0, 1.25, r"$\mathrm{Gradient}\ \nabla T$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    for r, a in [(0.35, 0.8), (0.68, 0.5), (1.02, 0.3)]:
        ax1.add_patch(Circle((-0.1, -0.1), r, fc="none", ec=u.BLUE, lw=1.4, alpha=a))
    for ang in [0.4, 2.1, -0.9]:
        p1 = (-0.1 + 0.68 * np.cos(ang), -0.1 + 0.68 * np.sin(ang))
        p2 = (-0.1 + 0.30 * np.cos(ang), -0.1 + 0.30 * np.sin(ang))
        u.arrow(ax1, p1, p2, color=u.RED, lw=1.8, mutation_scale=10, zorder=5)
    ax1.text(0, -1.18, r"$\mathrm{steepest\ ascent}$", color=u.RED_DARK, fontsize=9.2, ha="center")

    # Panel 2: Divergence (faucet)
    ax2.text(0, 1.25, r"$\mathrm{Divergence}\ \nabla\cdot\vec{v}>0$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, 0), 0.14, fc=u.RED_FILL, ec=u.RED, lw=1.5, zorder=5))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        u.arrow(ax2, (0.22 * np.cos(ang), 0.22 * np.sin(ang)), (0.95 * np.cos(ang), 0.95 * np.sin(ang)),
                color=u.BLUE, lw=1.6, mutation_scale=10)
    ax2.text(0, -1.18, r"$\mathrm{local\ outward\ spread}$", color=u.BLUE, fontsize=9.2, ha="center")

    # Panel 3: Curl (swirl)
    ax3.text(0, 1.25, r"$\mathrm{Curl}\ \nabla\times\vec{v}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    for r in [0.45, 0.85]:
        ax3.add_patch(Circle((0, 0), r, fc="none", ec=u.GREEN, lw=1.5, alpha=0.85))
        u.arrow(ax3, (r, -0.05), (r, 0.20), color=u.GREEN, lw=1.8, mutation_scale=10)
        u.arrow(ax3, (-r, 0.05), (-r, -0.20), color=u.GREEN, lw=1.8, mutation_scale=10)
    ax3.add_patch(Circle((0, 0), 0.09, fc="white", ec=u.RED, lw=1.3, zorder=5))
    ax3.plot(0, 0, "o", color=u.RED, ms=3, zorder=6)
    ax3.text(0.22, -0.05, r"$\hat{z}$", color=u.RED, fontsize=10.5)
    ax3.text(0, -1.18, r"$\mathrm{local\ swirl\ (RHR)}$", color=u.GREEN, fontsize=9.2, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-concept-del-operators")


def fig_integral_theorems():
    fig, (ax1, ax2, ax3) = plt.subplots(1, 3, figsize=(8.4, 2.8), dpi=160)
    for ax in (ax1, ax2, ax3):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.3, 1.45)

    # Panel 1: Gradient Theorem (path independence)
    ax1.text(0, 1.25, r"$\mathrm{Gradient\ Theorem}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    A, B = (-0.9, -0.4), (0.9, 0.55)
    t = np.linspace(0, 1, 80)
    ax1.plot(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t + 0.45 * np.sin(np.pi * t), color=u.BLUE, lw=1.9)
    ax1.plot(A[0] + (B[0] - A[0]) * t, A[1] + (B[1] - A[1]) * t - 0.38 * np.sin(np.pi * t), color=u.RED, lw=1.9)
    ax1.plot(*A, "o", color=u.DARK, ms=5, zorder=6)
    ax1.plot(*B, "o", color=u.DARK, ms=5, zorder=6)
    ax1.text(A[0] - 0.14, A[1] - 0.18, r"$\mathbf{a}$", fontsize=11, color=u.DARK)
    ax1.text(B[0] + 0.08, B[1] + 0.08, r"$\mathbf{b}$", fontsize=11, color=u.DARK)
    ax1.text(0, -1.12, r"$\int_{\mathbf{a}}^{\mathbf{b}}\nabla T\cdot d\mathbf{l}=T(\mathbf{b})-T(\mathbf{a})$",
             fontsize=8.8, color=u.DARK, ha="center")

    # Panel 2: Divergence Theorem
    ax2.text(0, 1.25, r"$\mathrm{Divergence\ Theorem}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    th = np.linspace(0, 2 * np.pi, 140)
    ax2.fill(0.88 * np.cos(th), 0.72 * np.sin(th), color=u.GREEN_FILL, alpha=0.6)
    ax2.plot(0.88 * np.cos(th), 0.72 * np.sin(th), color=u.GREEN, lw=2.0)
    for ang in [0.4, 1.6, 2.7, -0.7, -2.0]:
        p1 = (0.88 * np.cos(ang), 0.72 * np.sin(ang))
        p2 = (1.18 * np.cos(ang), 0.98 * np.sin(ang))
        u.arrow(ax2, p1, p2, color=u.RED, lw=1.4, mutation_scale=9)
    ax2.text(0, 0, r"$\mathcal{V}$", color=u.GREEN, fontsize=11.5, fontweight="bold", ha="center", va="center")
    ax2.text(0, -1.12, r"$\int_{\mathcal{V}}(\nabla\cdot\mathbf{v})\,d\tau=\oint_{\mathcal{S}}\mathbf{v}\cdot d\mathbf{a}$",
             fontsize=8.6, color=u.DARK, ha="center")

    # Panel 3: Stokes' Theorem
    ax3.text(0, 1.25, r"$\mathrm{Stokes'\ Theorem}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    th3 = np.linspace(0, np.pi, 100)
    ax3.fill(0.95 * np.cos(th3), -0.15 + 0.85 * np.sin(th3), color=u.BLUE_FILL, alpha=0.55)
    ax3.plot(0.95 * np.cos(th3), -0.15 + 0.85 * np.sin(th3), color=u.BLUE, lw=1.4)
    u.draw_ellipse_ring(ax3, 0, -0.15, 0.95, 0.25, color=u.RED, fill=u.BLUE_FILL, lw=2.2, alpha=0.75)
    u.arrow(ax3, (-0.15, -0.40), (0.25, -0.40), color=u.RED, lw=2.0, mutation_scale=10)
    u.arrow(ax3, (0.0, 0.35), (0.0, 0.95), color=u.BLUE, lw=1.6, mutation_scale=9)
    ax3.text(0.18, 0.82, r"$d\mathbf{a}$", color=u.BLUE, fontsize=9.8)
    ax3.text(0.82, -0.48, r"$\mathcal{P}$", color=u.RED, fontsize=10.5)
    ax3.text(0, -1.12, r"$\int_{\mathcal{S}}(\nabla\times\mathbf{v})\cdot d\mathbf{a}=\oint_{\mathcal{P}}\mathbf{v}\cdot d\mathbf{l}$",
             fontsize=8.6, color=u.DARK, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-concept-integral-theorems")


def fig_curvilinear():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.2), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.4, 2.0)
        ax.set_ylim(-1.25, 1.65)

    # Left: Spherical (r, theta, phi)
    ax1.text(0.3, 1.48, r"$\mathrm{Spherical}\ (r,\theta,\phi)$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    # 3D-like axes
    u.arrow(ax1, (0, 0), (0, 1.32), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax1, (0, 0), (-0.95, -0.65), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax1, (0, 0), (1.35, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax1.text(-0.14, 1.25, r"$z$", color=u.SLATE, fontsize=10.5)
    ax1.text(-1.12, -0.75, r"$x$", color=u.SLATE, fontsize=10.5)
    ax1.text(1.42, 0.0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")

    P = (0.78, 0.85)
    P_xy = (0.78, -0.35)
    ax1.plot([0, P[0]], [0, P[1]], color=u.DARK, lw=2.0)
    ax1.plot([P[0], P_xy[0]], [P[1], P_xy[1]], ls="--", color=u.SLATE, lw=1.0)
    ax1.plot([0, P_xy[0]], [0, P_xy[1]], ls="--", color=u.SLATE, lw=1.0)
    ax1.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax1.text(0.28, 0.48, r"$r$", color=u.DARK, fontsize=10.5)
    u.angle_arc(ax1, (0, 0), 0.35, 47, 90, label=r"$\theta$", label_pos=(0.14, 0.42), color=u.RED, fontsize=10)
    u.angle_arc(ax1, (0, 0), 0.34, -145, -24, label=r"$\phi$", label_pos=(0.06, -0.48), color=u.GREEN, fontsize=10)
    # Local basis at P
    u.arrow(ax1, P, (P[0] + 0.36, P[1] + 0.38), color=u.RED, lw=1.7, mutation_scale=9, zorder=6)
    u.arrow(ax1, P, (P[0] + 0.38, P[1] - 0.32), color=u.BLUE, lw=1.7, mutation_scale=9, zorder=6)
    u.arrow(ax1, P, (P[0] + 0.45, P[1] + 0.06), color=u.GREEN, lw=1.7, mutation_scale=9, zorder=6)
    ax1.text(P[0] + 0.40, P[1] + 0.40, r"$\hat{r}$", color=u.RED, fontsize=10)
    ax1.text(P[0] + 0.42, P[1] - 0.38, r"$\hat{\theta}$", color=u.BLUE, fontsize=10)
    ax1.text(P[0] + 0.50, P[1] + 0.04, r"$\hat{\phi}$", color=u.GREEN, fontsize=10)

    # Right: Cylindrical (s, phi, z)
    ax2.text(0.3, 1.48, r"$\mathrm{Cylindrical}\ (s,\phi,z)$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    u.arrow(ax2, (0, 0), (0, 1.32), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax2, (0, 0), (-0.95, -0.65), color=u.SLATE, lw=1.2, mutation_scale=10)
    u.arrow(ax2, (0, 0), (1.35, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax2.text(-0.14, 1.25, r"$z$", color=u.SLATE, fontsize=10.5)
    ax2.text(-1.12, -0.75, r"$x$", color=u.SLATE, fontsize=10.5)
    ax2.text(1.42, 0.0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")

    P2 = (0.78, 0.72)
    P2_xy = (0.78, -0.35)
    ax2.plot([0, P2_xy[0]], [0, P2_xy[1]], color=u.DARK, lw=1.7)
    ax2.plot([P2_xy[0], P2[0]], [P2_xy[1], P2[1]], color=u.DARK, lw=1.7)
    ax2.plot([0, P2[0]], [0.72 + 0.35, P2[1]], ls="--", color=u.SLATE, lw=1.0)
    ax2.plot(*P2, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax2.text(0.45, -0.08, r"$s$", color=u.DARK, fontsize=10.5)
    ax2.text(0.88, 0.16, r"$z$", color=u.DARK, fontsize=10.5)
    u.angle_arc(ax2, (0, 0), 0.34, -145, -24, label=r"$\phi$", label_pos=(0.06, -0.48), color=u.GREEN, fontsize=10)
    # Basis at P2
    u.arrow(ax2, P2, (P2[0] + 0.42, P2[1] - 0.18), color=u.RED, lw=1.7, mutation_scale=9, zorder=6)
    u.arrow(ax2, P2, (P2[0] + 0.32, P2[1] + 0.30), color=u.GREEN, lw=1.7, mutation_scale=9, zorder=6)
    u.arrow(ax2, P2, (P2[0], P2[1] + 0.48), color=u.BLUE, lw=1.7, mutation_scale=9, zorder=6)
    ax2.text(P2[0] + 0.46, P2[1] - 0.24, r"$\hat{s}$", color=u.RED, fontsize=10)
    ax2.text(P2[0] + 0.36, P2[1] + 0.34, r"$\hat{\phi}$", color=u.GREEN, fontsize=10)
    ax2.text(P2[0] - 0.12, P2[1] + 0.50, r"$\hat{z}$", color=u.BLUE, fontsize=10)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-concept-curvilinear")


def fig_dirac_delta():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    # Left: 1D Gaussian / spike narrowing sequence toward delta(x - a)
    x = np.linspace(-2.0, 2.0, 400)
    for sig, c, lbl in [(0.55, u.SLATE, r"$\sigma=0.55$"), (0.28, u.BLUE, r"$\sigma=0.28$"), (0.12, u.RED, r"$\sigma=0.12$")]:
        y = np.exp(-0.5 * (x / sig) ** 2) / (sig * np.sqrt(2 * np.pi))
        ax1.plot(x, y, color=c, lw=2.0, label=lbl)
    ax1.set_title(r"$\mathrm{1D\ Limit:}\ \int \delta(x)\,dx=1$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax1.set_xlabel(r"$x$", fontsize=10)
    ax1.set_xlim(-1.8, 1.8)
    ax1.legend(fontsize=8.5, frameon=True)
    ax1.grid(alpha=0.25)

    # Right: Heaviside step theta(x) and d(theta)/dx = delta(x)
    ax2.plot([-1.8, 0.0], [0.0, 0.0], color=u.BLUE, lw=2.5, label=r"$\theta(x)$")
    ax2.plot([0.0, 1.8], [1.0, 1.0], color=u.BLUE, lw=2.5)
    ax2.plot([0.0, 0.0], [0.0, 1.0], ls=":", color=u.BLUE, lw=1.2)
    u.arrow(ax2, (0.0, 0.0), (0.0, 1.45), color=u.RED, lw=2.4, mutation_scale=12, zorder=5)
    ax2.text(0.18, 1.25, r"$\delta(x) = \frac{d\theta}{dx}$", color=u.RED, fontsize=10.5)
    ax2.set_title(r"$\mathrm{Step\ Function\ and\ Derivative}$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$x$", fontsize=10)
    ax2.set_xlim(-1.8, 1.8)
    ax2.set_ylim(-0.2, 1.65)
    ax2.set_yticks([0, 1])
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch1-concept-dirac-delta")


def fig_helmholtz():
    fig, ax = u.setup_ax(figsize=(6.4, 2.8), xlim=(-3.2, 3.2), ylim=(-1.3, 1.45))
    ax.add_patch(FancyBboxPatch((-1.55, 0.45), 3.1, 0.78, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.AMBER_FILL, ec=u.AMBER, lw=1.6))
    ax.text(0, 0.84, r"$\mathbf{F} = -\nabla V + \nabla\times\mathbf{A}$",
            ha="center", va="center", fontsize=11.5, fontweight="bold", color=u.DARK)

    ax.add_patch(FancyBboxPatch((-2.95, -1.05), 2.65, 0.92, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5))
    ax.text(-1.62, -0.45, r"$\mathrm{Irrotational\ (Theorem\ 1)}$", ha="center", fontsize=9.5, fontweight="bold", color=u.BLUE)
    ax.text(-1.62, -0.82, r"$\nabla\times(-\nabla V)=0,\ D=\nabla\cdot\mathbf{F}$", ha="center", fontsize=9.0, color=u.DARK)

    ax.add_patch(FancyBboxPatch((0.30, -1.05), 2.65, 0.92, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.RED_FILL, ec=u.RED, lw=1.5))
    ax.text(1.62, -0.45, r"$\mathrm{Solenoidal\ (Theorem\ 2)}$", ha="center", fontsize=9.5, fontweight="bold", color=u.RED_DARK)
    ax.text(1.62, -0.82, r"$\nabla\cdot(\nabla\times\mathbf{A})=0,\ \mathbf{C}=\nabla\times\mathbf{F}$", ha="center", fontsize=9.0, color=u.DARK)

    u.arrow(ax, (-0.75, 0.40), (-1.45, -0.08), color=u.DARK, lw=1.6, mutation_scale=10)
    u.arrow(ax, (0.75, 0.40), (1.45, -0.08), color=u.DARK, lw=1.6, mutation_scale=10)
    u.save_fig(fig, "ch1-concept-helmholtz")


if __name__ == "__main__":
    fig_vector_products()
    fig_del_operators()
    fig_integral_theorems()
    fig_curvilinear()
    fig_dirac_delta()
    fig_helmholtz()
    u.make_contact_sheet(
        [
            "ch1-concept-vector-products",
            "ch1-concept-del-operators",
            "ch1-concept-integral-theorems",
            "ch1-concept-curvilinear",
            "ch1-concept-dirac-delta",
            "ch1-concept-helmholtz",
        ],
        "sheet_ch1_concepts",
        ncols=3,
    )
    print("Generated Chapter 1 concept diagrams.")
