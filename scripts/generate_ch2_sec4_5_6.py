"""Generate Chapter 2 Sections 2.4, 2.5, 2.6 problem diagrams (Prob. 2.31 - 2.61)."""
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle, Ellipse, Arc, Rectangle
from ed_diag_utils import (
    DARK, SLATE, MUTED, LIGHT_SLATE, RED, RED_FILL, RED_DARK,
    BLUE, BLUE_FILL, BLUE_SOFT, GREEN, GREEN_FILL, AMBER, AMBER_FILL,
    PURPLE, METAL_FILL, save_fig, arrow, double_arrow, charge_dot,
    angle_arc, right_angle, ground_symbol, draw_ellipse_ring, make_contact_sheet,
)


# -------------------- SECTION 2.4 (2.31 - 2.37) --------------------

def make_p2_31():
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    ax.set_xlim(-1.0, 2.7)
    ax.set_ylim(-0.6, 1.9)
    ax.set_aspect("equal")
    ax.axis("off")

    a = 1.25
    # Square corners: (0,0)=-q, (0,a)=+q, (a,a)=-q, (a,0)=+q arriving
    ax.plot([0, a, a, 0, 0], [0, 0, a, a, 0], color=SLATE, lw=1.4)
    ax.plot([0, a], [a, 0], color=MUTED, lw=1.2, ls="--")

    charge_dot(ax, 0, 0, "-", r"$-q$", offset=(-0.34, -0.22), radius=0.09)
    charge_dot(ax, 0, a, "+", r"$+q$", offset=(-0.36, 0.12), radius=0.09)
    charge_dot(ax, a, a, "-", r"$-q$", offset=(0.12, 0.12), radius=0.09)
    charge_dot(ax, a, 0, "+", r"$+q$ (4th)", offset=(0.14, 0.12), radius=0.09, color=GREEN)

    arrow(ax, (2.25, -0.35), (a + 0.12, -0.05), color=GREEN, lw=1.8, ls=":", mutation_scale=11, rad=-0.2)
    ax.text(1.95, -0.45, r"from $\infty$", fontsize=10.5, color=GREEN)

    ax.text(-0.18, 0.5 * a, r"$a$", fontsize=11.5, color=DARK)
    ax.text(0.5 * a, a + 0.12, r"$a$", ha="center", fontsize=11.5, color=DARK)
    ax.text(0.45 * a, 0.58 * a, r"$\sqrt{2}a$", fontsize=11, color=SLATE, rotation=-45)

    save_fig(fig, "ch2-p2-31")


def make_p2_32():
    fig, ax = plt.subplots(figsize=(5.4, 2.9))
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-1.1, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Top: Before (string intact)
    ax.text(-2.2, 0.85, "Before:", fontsize=11, fontweight="bold", color=DARK)
    ax.plot([-0.85, 0.85], [0.85, 0.85], color=SLATE, lw=1.8)
    charge_dot(ax, -0.85, 0.85, "+", r"$q_A, m_A$", offset=(-0.25, 0.18), radius=0.10)
    charge_dot(ax, 0.85, 0.85, "+", r"$q_B, m_B$", offset=(-0.20, 0.18), radius=0.10)
    ax.text(0.0, 0.62, r"string length $a$ ($v=0$)", ha="center", fontsize=10.5, color=SLATE)

    # Bottom: After (flying apart)
    ax.text(-2.32, 0.02, "After:", fontsize=11, fontweight="bold", color=DARK)
    charge_dot(ax, -1.05, -0.35, "+", r"$q_A$", offset=(-0.10, -0.32), radius=0.10)
    charge_dot(ax, 1.05, -0.35, "+", r"$q_B$", offset=(-0.10, -0.32), radius=0.10)
    arrow(ax, (-1.18, -0.35), (-1.95, -0.35), color=BLUE, lw=2.0, mutation_scale=12)
    arrow(ax, (1.18, -0.35), (1.95, -0.35), color=BLUE, lw=2.0, mutation_scale=12)
    ax.text(-1.58, -0.15, r"$v_A$", ha="center", fontsize=12, color=BLUE)
    ax.text(1.58, -0.15, r"$v_B$", ha="center", fontsize=12, color=BLUE)
    ax.text(0.0, -0.92, r"$m_A v_A = m_B v_B,\quad \frac{1}{2}m_A v_A^2 + \frac{1}{2}m_B v_B^2 = \frac{q_A q_B}{4\pi\epsilon_0 a}$", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch2-p2-32")


def make_p2_33():
    fig, ax = plt.subplots(figsize=(5.8, 2.2))
    ax.set_xlim(-3.2, 3.2)
    ax.set_ylim(-0.9, 1.05)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([-2.8, 2.8], [0, 0], color=MUTED, lw=1.2)
    ax.text(-3.05, 0, r"$\cdots$", va="center", fontsize=14, color=SLATE)
    ax.text(2.85, 0, r"$\cdots$", va="center", fontsize=14, color=SLATE)

    for n in range(-3, 4):
        x = 0.78 * n
        sign = "+" if n % 2 == 0 else "-"
        lbl = f"${sign}q$"
        col = GREEN if n == 0 else None
        charge_dot(ax, x, 0, sign, lbl, offset=(-0.10, 0.16), radius=0.085, color=col)
        if n in (-2, -1, 1, 2):
            ax.text(x, -0.26, rf"${abs(n)}a$", ha="center", fontsize=9.8, color=SLATE)
    ax.text(0, -0.26, "0", ha="center", fontsize=10, color=GREEN, fontweight="bold")
    double_arrow(ax, (0, -0.52), (0.78, -0.52), color=SLATE, lw=1.1)
    ax.text(0.39, -0.72, r"$a$", ha="center", fontsize=11, color=SLATE)
    ax.text(0, 0.75, "1D Alternating Infinite Chain (Madelung sum)", ha="center", fontsize=11, color=DARK)

    save_fig(fig, "ch2-p2-33")


def make_p2_34():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.7))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.40)
        ax.set_aspect("equal")
        ax.axis("off")

    # (1) 1/2 int rho V dtau
    ax = axes[0]
    ax.add_patch(Circle((0, 0), 0.85, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    ax.text(0, 0, r"$\rho V$", ha="center", va="center", fontsize=12.5, color=RED_DARK)
    ax.text(0.65, 0.65, r"$R$", fontsize=11, color=RED)
    ax.text(0, -1.28, r"(1) $\frac{1}{2}\int_{r<R} \rho V\,d\tau$", ha="center", fontsize=10.5, color=DARK)

    # (2) eps0/2 int_all E^2 dtau
    ax = axes[1]
    ax.add_patch(Circle((0, 0), 1.15, facecolor=BLUE_SOFT, edgecolor="none"))
    ax.add_patch(Circle((0, 0), 0.62, facecolor=RED_FILL, edgecolor=RED, lw=1.6))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.64 * np.cos(ang), 0.64 * np.sin(ang)),
              (1.12 * np.cos(ang), 1.12 * np.sin(ang)), color=BLUE, lw=1.3, mutation_scale=9)
    ax.text(0, 0, r"$R$", ha="center", va="center", fontsize=11, color=RED)
    ax.text(0, -1.28, r"(2) $\frac{\epsilon_0}{2}\int_{\mathrm{all}} E^2\,d\tau$", ha="center", fontsize=10.5, color=DARK)

    # (3) Sphere of radius a > R
    ax = axes[2]
    ax.add_patch(Circle((0, 0), 0.55, facecolor=RED_FILL, edgecolor=RED, lw=1.6))
    ax.add_patch(Circle((0, 0), 1.05, facecolor="none", edgecolor=GREEN, lw=1.6, ls="--"))
    arrow(ax, (0, 0), (0.74, 0.74), color=GREEN, lw=1.3, mutation_scale=9)
    ax.text(0.42, 0.28, r"$a$", fontsize=11, color=GREEN)
    ax.text(-0.22, -0.15, r"$R$", fontsize=10.5, color=RED)
    ax.text(0.85, 0.85, r"$S$", fontsize=11, color=GREEN)
    ax.text(0, -1.28, r"(3) $\mathcal{V}_{a>R} + \oint_S V\vec{E}\cdot d\vec{a}$", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=0.9)
    save_fig(fig, "ch2-p2-34")


def make_p2_35():
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    ax.set_xlim(-1.45, 2.2)
    ax.set_ylim(-1.35, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.08, facecolor="none", edgecolor=MUTED, lw=1.4, ls=":"))
    ax.add_patch(Circle((0, 0), 0.72, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.2))
    ax.add_patch(Circle((0, 0), 0.58, facecolor=RED_FILL, edgecolor=RED, lw=1.7))

    arrow(ax, (0, 0), (-0.41, 0.41), color=RED, lw=1.3, mutation_scale=9)
    arrow(ax, (0, 0), (-0.76, -0.76), color=MUTED, lw=1.2, mutation_scale=9)
    ax.text(-0.22, 0.08, r"$r$", fontsize=11, color=RED)
    ax.text(-0.56, -0.35, r"$R$", fontsize=11, color=SLATE)
    ax.text(0.0, -0.20, r"$\bar{q}$", ha="center", fontsize=11.5, color=RED_DARK)

    arrow(ax, (1.85, 0.25), (0.76, 0.12), color=GREEN, lw=1.9, mutation_scale=11, rad=-0.2)
    ax.text(1.22, 0.42, r"add shell $d\bar{q}$" + "\n" + r"thickness $dr$", fontsize=10.5, color=GREEN)
    ax.text(0.25, -1.25, r"Snowball assembly: $dW = V(r)\,d\bar{q}$", ha="center", fontsize=10.8, color=DARK)

    save_fig(fig, "ch2-p2-35")


def make_p2_36():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Method 1 (E only in a < r < b)
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=2.2))
    ax.add_patch(Circle((0, 0), 0.52, facecolor="white", edgecolor=RED, lw=2.2))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.54 * np.cos(ang), 0.54 * np.sin(ang)),
              (1.01 * np.cos(ang), 1.01 * np.sin(ang)), color=BLUE, lw=1.4, mutation_scale=9)
    ax.text(0, 0.14, r"$E=0$", ha="center", va="center", fontsize=10, color=DARK)
    ax.text(0, -0.22, r"$a(+q)$", ha="center", va="center", fontsize=9.8, color=RED)
    ax.text(0.75, 0.82, r"$b(-q)$", fontsize=10, color=BLUE)
    ax.text(0, -1.32, r"(1) $\vec{E}$ only in $a < r < b$", ha="center", fontsize=10.5, color=DARK)

    # Right: Method 2 (E1 + E2 overlap for r > b)
    ax = axes[1]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.92, facecolor="none", edgecolor=BLUE, lw=2.0))
    ax.add_patch(Circle((0, 0), 0.45, facecolor="none", edgecolor=RED, lw=2.0))
    for ang in [0.5, 2.3, 3.8, 5.5]:
        arrow(ax, (0.94 * np.cos(ang), 0.94 * np.sin(ang)),
              (1.26 * np.cos(ang), 1.26 * np.sin(ang)), color=RED, lw=1.4, mutation_scale=9)
        arrow(ax, (1.26 * np.cos(ang + 0.14), 1.26 * np.sin(ang + 0.14)),
              (0.94 * np.cos(ang + 0.14), 0.94 * np.sin(ang + 0.14)), color=BLUE, lw=1.4, mutation_scale=9)
    ax.text(0, 0, r"$a, b$", ha="center", va="center", fontsize=10.5, color=DARK)
    ax.text(0, -1.32, r"(2) $r>b$: $\vec{E}_1$ & $\vec{E}_2$ cancel", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-p2-36")


def make_p2_37():
    fig, ax = plt.subplots(figsize=(5.0, 3.2))
    ax.set_xlim(-0.8, 2.8)
    ax.set_ylim(-0.4, 2.4)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.plot([0, 0], [-0.2, 2.25], color=MUTED, lw=1.1, ls=":")
    ax.text(-0.18, 2.18, r"$z$", fontsize=12, color=SLATE)

    O = (0, 0)
    Q2 = (0, 1.15)
    P = (1.65, 1.65)
    charge_dot(ax, O[0], O[1], "+", r"$q_1$", offset=(-0.28, -0.18), radius=0.085)
    charge_dot(ax, Q2[0], Q2[1], "+", r"$q_2\,(a)$", offset=(-0.56, -0.04), radius=0.085)
    ax.scatter([P[0]], [P[1]], s=36, color=DARK, zorder=6)
    ax.text(P[0] + 0.08, P[1] - 0.15, r"$P(r,\theta,\phi)$", fontsize=11, color=DARK)

    arrow(ax, O, P, color=RED, lw=1.8, mutation_scale=11)
    arrow(ax, Q2, P, color=BLUE, lw=1.8, mutation_scale=11)
    ax.text(0.92, 0.72, r"$\vec{r}$", fontsize=12, color=RED)
    ax.text(0.68, 1.52, r"$\vec{\mathfrak{r}}$", fontsize=12, color=BLUE)

    # E1, E2 extensions at P showing angle beta
    u1 = np.array(P) / np.linalg.norm(P)
    u2 = (np.array(P) - np.array(Q2)) / np.linalg.norm(np.array(P) - np.array(Q2))
    arrow(ax, P, tuple(np.array(P) + 0.65 * u1), color=RED, lw=1.7, ls="--", mutation_scale=10)
    arrow(ax, P, tuple(np.array(P) + 0.65 * u2), color=BLUE, lw=1.7, ls="--", mutation_scale=10)
    ax.text(P[0] + 0.65 * u1[0] + 0.05, P[1] + 0.65 * u1[1], r"$\vec{E}_1$", fontsize=11, color=RED)
    ax.text(P[0] + 0.65 * u2[0] + 0.05, P[1] + 0.65 * u2[1] - 0.10, r"$\vec{E}_2$", fontsize=11, color=BLUE)

    angle_arc(ax, O, 0.34, 45, 90, label=r"$\theta$", label_pos=(0.18, 0.44))
    a1 = np.rad2deg(np.arctan2(u2[1], u2[0]))
    a2 = np.rad2deg(np.arctan2(u1[1], u1[0]))
    angle_arc(ax, P, 0.32, a1, a2, label=r"$\beta$", label_pos=(P[0] + 0.42, P[1] + 0.25), color=GREEN)

    save_fig(fig, "ch2-p2-37")


# -------------------- SECTION 2.5 (2.38 - 2.44) --------------------

def make_p2_38():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1))

    for idx, (ax, grounded) in enumerate([(axes[0], False), (axes[1], True)]):
        ax.set_xlim(-1.55, 1.65)
        ax.set_ylim(-1.65, 1.45)
        ax.set_aspect("equal")
        ax.axis("off")

        ax.add_patch(Circle((0, 0), 1.18, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6))
        ax.add_patch(Circle((0, 0), 0.78, facecolor="white", edgecolor=DARK, lw=1.4))
        ax.add_patch(Circle((0, 0), 0.38, facecolor=RED_FILL, edgecolor=RED, lw=1.6))

        arrow(ax, (0, 0), (0.27, 0.27), color=RED_DARK, lw=1.2, mutation_scale=8)
        ax.text(0.18, -0.02, r"$R$", fontsize=10.5, color=RED_DARK)
        arrow(ax, (0, 0), (-0.55, 0.55), color=DARK, lw=1.2, mutation_scale=8)
        ax.text(-0.50, 0.22, r"$a$", fontsize=10.5, color=DARK)
        arrow(ax, (0, 0), (0.83, -0.83), color=DARK, lw=1.2, mutation_scale=8)
        ax.text(0.48, -0.78, r"$b$", fontsize=10.5, color=DARK)
        ax.text(-0.14, -0.15, r"$+q$", fontsize=10.5, color=RED_DARK)

        # Induced charges
        ax.text(-0.12, 0.84, r"$-q$", ha="center", fontsize=10, color=BLUE)
        if not grounded:
            ax.text(-0.12, 1.24, r"$+q$ ($\sigma_b$)", ha="center", fontsize=10, color=RED)
            ax.text(0, -1.50, "(1–2) Isolated Shell", ha="center", fontsize=10.8, color=DARK)
        else:
            ax.text(-0.12, 1.24, r"$\sigma_b = 0$", ha="center", fontsize=10, color=GREEN)
            ax.plot([1.18, 1.45], [0, 0], color=DARK, lw=1.4)
            ground_symbol(ax, 1.45, 0, stem=0.28)
            ax.text(0, -1.50, "(3) Grounded ($V(b)=0$)", ha="center", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-38")


def make_p2_39():
    fig, ax = plt.subplots(figsize=(5.6, 3.2))
    ax.set_xlim(-1.55, 2.85)
    ax.set_ylim(-1.45, 1.45)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.25, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8))
    ax.add_patch(Circle((-0.48, 0.14), 0.42, facecolor="white", edgecolor=DARK, lw=1.4))
    ax.add_patch(Circle((0.46, -0.12), 0.36, facecolor="white", edgecolor=DARK, lw=1.4))

    charge_dot(ax, -0.48, 0.14, "+", r"$q_a$", offset=(-0.10, 0.14), radius=0.075)
    charge_dot(ax, 0.46, -0.12, "+", r"$q_b$", offset=(-0.10, 0.13), radius=0.075)
    ax.text(-0.34, -0.14, r"$a$", fontsize=10.5, color=SLATE)
    ax.text(0.58, -0.34, r"$b$", fontsize=10.5, color=SLATE)
    arrow(ax, (0, 0), (0, 1.25), color=DARK, lw=1.2, mutation_scale=9)
    ax.text(0.08, 0.90, r"$R$", fontsize=11, color=DARK)

    # External qc (part 5)
    charge_dot(ax, 2.05, 0.45, "+", r"$q_c$ (part 5)", offset=(-0.22, 0.18), radius=0.085, color=GREEN)
    ax.text(2.05, -0.68, r"Shielded cavities:" + "\n" + r"$\sigma_a,\sigma_b$ unchanged!", ha="center", fontsize=10, color=BLUE)

    save_fig(fig, "ch2-p2-39")


def make_p2_40():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # (1) Off-center charge inside cavity
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.12, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6))
    ax.add_patch(Ellipse((0, 0), 1.45, 1.05, facecolor="white", edgecolor=DARK, lw=1.4))
    charge_dot(ax, 0.42, 0.0, "+", r"$+q$", offset=(-0.14, 0.15), radius=0.08)
    for yy in [-0.20, 0.0, 0.20]:
        ax.text(0.64, yy, r"$-$", fontsize=11, color=BLUE, fontweight="bold", ha="center", va="center")
    arrow(ax, (0.42, -0.15), (0.66, -0.15), color=RED, lw=1.8, mutation_scale=10)
    ax.text(0.05, -0.25, r"$\vec{F}\neq 0$", fontsize=11, color=RED)
    ax.text(0, -1.32, "(1) Off-center cavity charge: attracted", ha="center", fontsize=10.2, color=DARK)

    # (2) External charge near uncharged conductor
    ax = axes[1]
    ax.set_xlim(-1.55, 1.65)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0.35, 0.05), 0.72, facecolor=METAL_FILL, edgecolor=DARK, lw=1.6))
    charge_dot(ax, -1.05, 0.05, "+", r"$+q$", offset=(-0.15, 0.16), radius=0.08)
    for yy in [-0.22, 0.05, 0.32]:
        ax.text(-0.28, yy, r"$-$", fontsize=11, color=BLUE, fontweight="bold", ha="center", va="center")
        ax.text(0.98, yy, r"$+$", fontsize=10, color=RED, fontweight="bold", ha="center", va="center")
    arrow(ax, (-0.95, -0.18), (-0.52, -0.18), color=BLUE, lw=1.7, mutation_scale=10)
    ax.text(-0.88, -0.58, "usually\nattractive", ha="center", fontsize=9.8, color=BLUE)
    ax.text(0.05, -1.32, "(2) Special non-convex bowls can repel!", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-40")


def make_p2_41():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    ax.set_xlim(-2.2, 2.2)
    ax.set_ylim(-1.3, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Two plates of thickness 0.16 at x=-0.6 and x=+0.6
    ax.add_patch(Rectangle((-0.72, -0.95), 0.18, 1.90, facecolor=METAL_FILL, edgecolor=DARK, lw=1.5))
    ax.add_patch(Rectangle((0.54, -0.95), 0.18, 1.90, facecolor=METAL_FILL, edgecolor=DARK, lw=1.5))

    for yy in [-0.65, -0.22, 0.22, 0.65]:
        ax.text(-0.82, yy, r"$+$", ha="center", va="center", fontsize=11, color=RED, fontweight="bold")
        ax.text(0.82, yy, r"$+$", ha="center", va="center", fontsize=11, color=RED, fontweight="bold")

    for yy in [-0.45, 0.0, 0.45]:
        arrow(ax, (-0.90, yy), (-1.65, yy), color=BLUE, lw=1.7, mutation_scale=10)
        arrow(ax, (0.90, yy), (1.65, yy), color=BLUE, lw=1.7, mutation_scale=10)

    ax.text(0.0, 0.05, r"$E=0$" + "\n" + r"($\sigma_{\mathrm{in}}=0$)", ha="center", va="center", fontsize=11, color=DARK)
    ax.text(-1.35, 0.72, r"$E=\frac{Q}{\epsilon_0 A}$", fontsize=11, color=BLUE)
    ax.text(1.05, 0.72, r"$E=\frac{Q}{\epsilon_0 A}$", fontsize=11, color=BLUE)
    double_arrow(ax, (-0.54, -0.78), (0.54, -0.78), color=SLATE, lw=1.1)
    ax.text(0, -0.94, r"$d$", ha="center", fontsize=10.5, color=SLATE)
    ax.text(0, -1.20, r"Both plates carry $+Q \Rightarrow$ outward pressure $P=\frac{Q^2}{2\epsilon_0 A^2}$", ha="center", fontsize=10.2, color=DARK)

    save_fig(fig, "ch2-p2-41")


def make_p2_42():
    fig, ax = plt.subplots(figsize=(5.0, 3.3))
    ax.set_xlim(-1.65, 1.85)
    ax.set_ylim(-1.45, 1.70)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.05
    ax.add_patch(Circle((0, 0), R, facecolor=METAL_FILL, edgecolor=DARK, lw=1.8, alpha=0.65, zorder=1))
    # Equator split
    ax.plot([-R - 0.15, R + 0.15], [0, 0], color=RED, lw=1.6, ls="--", zorder=3)
    ax.plot([0, 0], [-1.25, 1.45], color=MUTED, lw=1.1, ls=":")
    ax.text(0.06, 1.42, r"$z$", fontsize=12, color=SLATE)

    th = np.deg2rad(42)
    px, py = R * np.sin(th), R * np.cos(th)
    ax.plot([0, px], [0, py], color=DARK, lw=1.4, zorder=4)
    ax.scatter([px], [py], s=36, color=AMBER, zorder=6)
    ax.text(0.42, 0.34, r"$R$", fontsize=11.5, color=DARK)
    angle_arc(ax, (0, 0), 0.34, 90 - 42, 90, label=r"$\theta$", label_pos=(0.12, 0.48))

    # Outward pressure vector and z component
    arrow(ax, (px, py), (px + 0.55 * np.sin(th), py + 0.55 * np.cos(th)), color=BLUE, lw=2.0, mutation_scale=11, zorder=6)
    arrow(ax, (px, py), (px, py + 0.55 * np.cos(th)), color=GREEN, lw=1.7, ls="--", mutation_scale=10, zorder=6)
    ax.text(px + 0.42, py + 0.36, r"$\vec{f}\,da$", fontsize=11.5, color=BLUE)
    ax.text(px - 0.28, py + 0.32, r"$f_z$", fontsize=11, color=GREEN)
    ax.text(0.0, -1.32, r"Repulsion between N & S hemispheres ($F_z$)", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch2-p2-42")


def make_p2_43():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    # Left: Cross-section
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor="none", edgecolor=BLUE, lw=2.4))
    ax.add_patch(Circle((0, 0), 0.42, facecolor=RED_FILL, edgecolor=RED, lw=2.0))
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        arrow(ax, (0.44 * np.cos(ang), 0.44 * np.sin(ang)),
              (1.01 * np.cos(ang), 1.01 * np.sin(ang)), color=GREEN, lw=1.3, mutation_scale=9)
    ax.text(0, 0, r"$+Q$", ha="center", va="center", fontsize=10.5, color=RED_DARK)
    ax.text(0.78, 0.85, r"$-Q$", fontsize=11, color=BLUE)
    ax.text(0.24, -0.18, r"$a$", fontsize=10.5, color=RED)
    ax.text(-0.88, 0.84, r"$b$", fontsize=10.5, color=BLUE)
    ax.text(0, -1.32, "Coaxial Capacitor Cross-Section", ha="center", fontsize=10.5, color=DARK)

    # Right: Side perspective length L
    ax = axes[1]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((-1.05, -0.82), 2.10, 1.64, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.8, alpha=0.55))
    ax.add_patch(Rectangle((-1.05, -0.32), 2.10, 0.64, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    arrow(ax, (0, 0.32), (0, 0.82), color=GREEN, lw=1.9, mutation_scale=11)
    ax.text(0.10, 0.54, r"$\vec{E}(s)$", fontsize=11, color=GREEN)
    double_arrow(ax, (-1.05, -1.05), (1.05, -1.05), color=SLATE, lw=1.2)
    ax.text(0, -1.26, r"Length $L$, $C/L = \frac{2\pi\epsilon_0}{\ln(b/a)}$", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-43")


def make_p2_44():
    fig, ax = plt.subplots(figsize=(5.4, 3.0))
    ax.set_xlim(-2.0, 2.1)
    ax.set_ylim(-1.25, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    # Top plate (+sigma) and bottom plate (-sigma)
    ax.add_patch(Rectangle((-1.35, 0.72), 2.70, 0.16, facecolor=RED_FILL, edgecolor=RED, lw=1.6))
    ax.add_patch(Rectangle((-1.35, -0.78), 2.70, 0.16, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.6))
    # Dashed new position of top plate moved down by epsilon
    ax.add_patch(Rectangle((-1.35, 0.42), 2.70, 0.30, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.2, ls="--", alpha=0.75))

    for xx in [-0.9, -0.3, 0.3, 0.9]:
        arrow(ax, (xx, 0.40), (xx, -0.60), color=BLUE, lw=1.4, mutation_scale=9, alpha=0.75)

    arrow(ax, (-1.60, 0.78), (-1.60, 0.42), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(-1.82, 0.56, r"$\epsilon$", fontsize=12.5, color=GREEN, fontweight="bold")
    ax.text(0.0, 0.56, r"Swept volume $\Delta\mathcal{V}=A\epsilon$", ha="center", va="center", fontsize=10.5, color=AMBER)
    ax.text(0.0, 1.04, r"Top plate ($+Q$, area $A$)", ha="center", fontsize=10.8, color=RED_DARK)
    ax.text(0.0, -0.15, r"$\vec{E}$", ha="center", fontsize=12, color=BLUE, bbox=dict(fc="white", ec="none", pad=1.5))
    ax.text(0.0, -1.08, r"Work done $dW = \frac{\epsilon_0}{2}E^2(A\epsilon) =$ field energy lost", ha="center", fontsize=10.5, color=DARK)

    save_fig(fig, "ch2-p2-44")


# -------------------- SECTION 2.6 (2.45 - 2.61) --------------------

def make_p2_45():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    ax.set_xlim(-2.0, 2.0)
    ax.set_ylim(-1.15, 2.25)
    ax.set_aspect("equal")
    ax.axis("off")

    # Outer square sheet side a
    outer = np.array([[-1.35, -0.60], [0.85, -0.60], [1.35, 0.35], [-0.85, 0.35]])
    ax.add_patch(Polygon(outer, closed=True, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.75, zorder=1))

    # Concentric ribbon frame side a_tilde
    s1, s2 = 0.58, 0.72
    r_out = outer * s2 + np.array([0, -0.125]) * (1 - s2)
    r_in = outer * s1 + np.array([0, -0.125]) * (1 - s1)
    # Center of square in 2D projection is (0, -0.125)
    c = np.array([0.0, -0.125])
    p_out = c + (outer - c) * s2
    p_in = c + (outer - c) * s1
    ax.add_patch(Polygon(p_out, closed=True, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.4, zorder=2))
    ax.add_patch(Polygon(p_in, closed=True, facecolor=RED_FILL, edgecolor=AMBER, lw=1.2, zorder=3))

    P = (0, 1.45)
    ax.plot([0, 0], [-0.125, P[1]], color=MUTED, lw=1.2, ls="--", zorder=4)
    ax.scatter([0, 0], [-0.125, P[1]], s=[20, 36], color=DARK, zorder=6)
    ax.text(-0.18, 0.65, r"$z$", fontsize=12, color=DARK)
    ax.text(-0.24, P[1] + 0.04, r"$P$", fontsize=12, color=DARK)
    arrow(ax, P, (0, 2.12), color=BLUE, lw=2.3, mutation_scale=13, zorder=7)
    ax.text(0.10, 1.92, r"$\vec{E}\parallel\hat{z}$", fontsize=12, color=BLUE, fontweight="bold")

    ax.text(0.0, -0.82, r"Outer side $a$ ($\sigma$), frame side $\tilde{a}$", ha="center", fontsize=10.5, color=DARK)
    ax.text(1.42, -0.28, r"width $\frac{d\tilde{a}}{2}$", fontsize=10.5, color=AMBER)
    arrow(ax, (1.38, -0.25), (0.85, -0.25), color=AMBER, lw=1.1, mutation_scale=8)

    save_fig(fig, "ch2-p2-45")


def make_p2_46():
    fig, ax = plt.subplots(figsize=(5.2, 3.3))
    ax.set_xlim(-0.5, 2.9)
    ax.set_ylim(-0.4, 2.5)
    ax.set_aspect("equal")
    ax.axis("off")

    O = (0.0, 0.0)
    arrow(ax, O, (2.4, 0), color=MUTED, lw=1.2, mutation_scale=10)
    arrow(ax, O, (0, 2.2), color=MUTED, lw=1.2, mutation_scale=10)
    arrow(ax, O, (-0.42, -0.34), color=MUTED, lw=1.2, mutation_scale=10)
    ax.text(2.45, -0.05, r"$y$", fontsize=11.5, color=SLATE)
    ax.text(0.06, 2.15, r"$z$", fontsize=11.5, color=SLATE)
    ax.text(-0.48, -0.38, r"$x$", fontsize=11.5, color=SLATE)

    r_len, th = 1.65, np.deg2rad(38)
    P = (r_len * np.sin(th), r_len * np.cos(th))
    ax.plot([0, P[0]], [0, P[1]], color=DARK, lw=1.5)
    ax.plot([0, P[0]], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.plot([P[0], P[0]], [0, P[1]], color=MUTED, lw=1.0, ls=":")
    ax.scatter([P[0]], [P[1]], s=38, color=DARK, zorder=6)
    ax.text(0.38, 0.65, r"$r$", fontsize=12, color=DARK)
    angle_arc(ax, O, 0.38, 90 - 38, 90, label=r"$\theta$", label_pos=(0.14, 0.50))

    # Unit vectors r_hat, theta_hat, phi_hat at P
    er = np.array([np.sin(th), np.cos(th)])
    eth = np.array([np.cos(th), -np.sin(th)])
    arrow(ax, P, tuple(np.array(P) + 0.62 * er), color=RED, lw=2.0, mutation_scale=11)
    arrow(ax, P, tuple(np.array(P) + 0.62 * eth), color=BLUE, lw=2.0, mutation_scale=11)
    arrow(ax, P, (P[0] + 0.52, P[1] + 0.14), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(P[0] + 0.66 * er[0], P[1] + 0.66 * er[1] + 0.06, r"$\hat{r}$", fontsize=12, color=RED)
    ax.text(P[0] + 0.66 * eth[0], P[1] + 0.66 * eth[1] - 0.14, r"$\hat{\theta}$", fontsize=12, color=BLUE)
    ax.text(P[0] + 0.56, P[1] + 0.15, r"$\hat{\phi}$", fontsize=12, color=GREEN)
    ax.text(1.55, 0.25, r"Spherical divergence" + "\n" + r"$\rho = \epsilon_0 \vec{\nabla}\cdot\vec{E}$", ha="center", fontsize=10.8, color=DARK)

    save_fig(fig, "ch2-p2-46")


def make_p2_47():
    fig, ax = plt.subplots(figsize=(5.0, 3.3))
    ax.set_xlim(-1.55, 1.75)
    ax.set_ylim(-1.45, 1.55)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 0.96
    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=1.8, alpha=0.65))
    ax.plot([-R - 0.15, R + 0.15], [0, 0], color=DARK, lw=1.5, ls="--")
    ax.plot([0, 0], [-1.08, 1.38], color=MUTED, lw=1.1, ls=":")
    ax.text(0.06, 1.34, r"$z$", fontsize=11.5, color=SLATE)

    r0, th = 0.64, np.deg2rad(42)
    px, py = r0 * np.sin(th), r0 * np.cos(th)
    ax.plot([0, px], [0, py], color=DARK, lw=1.3)
    ax.add_patch(Rectangle((px - 0.06, py - 0.06), 0.12, 0.12, facecolor=AMBER_FILL, edgecolor=AMBER, lw=1.3, zorder=5))
    ax.text(0.36, 0.24, r"$r$", fontsize=11, color=DARK)
    angle_arc(ax, (0, 0), 0.30, 90 - 42, 90, label=r"$\theta$", label_pos=(0.12, 0.44))

    arrow(ax, (px, py), (px + 0.52 * np.sin(th), py + 0.52 * np.cos(th)), color=BLUE, lw=2.0, mutation_scale=11, zorder=6)
    arrow(ax, (px, py), (px, py + 0.52 * np.cos(th)), color=GREEN, lw=1.6, ls="--", mutation_scale=10, zorder=6)
    ax.text(px + 0.38, py + 0.34, r"$\vec{f}\,d\tau$", fontsize=11, color=BLUE)
    ax.text(px - 0.25, py + 0.30, r"$f_z$", fontsize=11, color=GREEN)
    ax.text(0, -1.28, r"Volume force $\vec{f}=\rho\vec{E}$ inside N hemisphere", ha="center", fontsize=10.3, color=DARK)

    save_fig(fig, "ch2-p2-47")


def make_p2_48():
    fig, ax = plt.subplots(figsize=(5.0, 3.1))
    ax.set_xlim(-1.65, 1.75)
    ax.set_ylim(-0.55, 1.75)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.25
    # Dome (upper hemisphere)
    th = np.linspace(0, np.pi, 120)
    ax.plot(R * np.cos(th), R * np.sin(th), color=RED, lw=2.4, zorder=3)
    ax.fill(R * np.cos(th), R * np.sin(th), color=RED_FILL, alpha=0.45, zorder=1)
    draw_ellipse_ring(ax, 0, 0, R, 0.24, color=RED, lw=1.5, ls="--", zorder=2)

    # Ring at colatitude theta0
    th0 = np.deg2rad(52)
    xr, yr = R * np.sin(th0), R * np.cos(th0)
    draw_ellipse_ring(ax, 0, yr, xr, 0.14, color=AMBER, lw=2.0, zorder=4)

    C = (0, 0)
    pole = (0, R)
    ax.scatter([C[0], pole[0]], [C[1], pole[1]], s=38, color=DARK, zorder=6)
    ax.text(-0.08, -0.22, r"$C$ (center)", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.08, R + 0.08, r"North pole", fontsize=10.5, color=DARK)

    ax.plot([0, xr], [0, yr], color=SLATE, lw=1.3)
    ax.plot([xr, 0], [yr, R], color=BLUE, lw=1.7, ls="--")
    ax.text(0.45, 0.24, r"$R$", fontsize=11, color=SLATE)
    ax.text(0.75, 1.16, r"$\mathfrak{r}=R\sqrt{2(1-\cos\theta)}$", fontsize=10.5, color=BLUE)
    angle_arc(ax, C, 0.30, 90 - 52, 90, label=r"$\theta$", label_pos=(0.14, 0.42))

    save_fig(fig, "ch2-p2-48")


def make_p2_49():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.4, 1.4)
    ax.set_ylim(-1.4, 1.4)
    ax.set_aspect("equal")
    ax.axis("off")
    for rad, al in [(1.02, 0.45), (0.76, 0.30), (0.50, 0.16)]:
        ax.add_patch(Circle((0, 0), rad, facecolor=RED, edgecolor="none", alpha=al))
    ax.add_patch(Circle((0, 0), 1.02, facecolor="none", edgecolor=RED, lw=1.8))
    arrow(ax, (0, 0), (0.72, 0.72), color=DARK, lw=1.4, mutation_scale=10)
    ax.text(0.32, 0.42, r"$R$", fontsize=11.5, color=DARK)
    ax.text(-0.78, 0.85, r"$\rho(r)=kr$", fontsize=11.5, color=RED)
    ax.text(0, -1.28, r"Energy $W = \frac{\pi k^2 R^7}{7\epsilon_0}$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r1 = np.linspace(0, 1, 50)
    r2 = np.linspace(1, 2.3, 60)
    ax.plot(r1, r1**2, color=BLUE, lw=2.2, label=r"$E(r)$")
    ax.plot(r2, 1.0 / r2**2, color=BLUE, lw=2.2)
    ax.plot(r1, (4 - r1**3) / 3.0, color=GREEN, lw=2.0, ls="--", label=r"$V(r)$")
    ax.plot(r2, 1.0 / r2, color=GREEN, lw=2.0, ls="--")
    ax.axvline(1, color=RED, lw=1.0, ls=":")
    ax.set_xlim(0, 2.35)
    ax.set_ylim(0, 1.55)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$R$"], fontsize=11)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=10)
    ax.set_title(r"$E(r)$ & $V(r)$ Profiles", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-p2-49")


def make_p2_50():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    for rad, al in [(1.10, 0.14), (0.78, 0.25), (0.48, 0.40)]:
        ax.add_patch(Circle((0, 0), rad, facecolor=BLUE, edgecolor="none", alpha=al))
    charge_dot(ax, 0, 0, "+", r"$+4\pi\epsilon_0 A\,\delta^3(\vec{r})$", offset=(-0.55, 0.22), radius=0.09)
    ax.text(0.0, -0.78, r"$\rho_{\mathrm{cloud}} = -\frac{\epsilon_0 A\lambda^2}{r}e^{-\lambda r}$", ha="center", fontsize=9.8, color=BLUE, bbox=dict(fc="white", ec="none", pad=1.2, alpha=0.85))
    ax.text(0, -1.32, r"Total charge $Q = 0$", ha="center", fontsize=10.5, color=DARK)

    ax = axes[1]
    r = np.linspace(0.25, 2.5, 120)
    ax.plot(r, 1.0 / r, color=MUTED, lw=1.6, ls="--", label=r"Coulomb $A/r$")
    ax.plot(r, np.exp(-1.1 * r) / r, color=GREEN, lw=2.3, label=r"Screened $Ae^{-\lambda r}/r$")
    ax.set_xlim(0, 2.55)
    ax.set_ylim(0, 3.2)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$1/\lambda$"], fontsize=10.5)
    ax.set_yticks([])
    ax.set_xlabel(r"$r$", fontsize=11.5)
    ax.set_ylabel(r"$V(r)$", fontsize=11.5, color=GREEN)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=9.8)
    ax.set_title("Yukawa Screening Decay", fontsize=11, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-p2-50")


def make_p2_51():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Center-origin (s, phi)
    ax = axes[0]
    ax.set_xlim(-1.4, 1.5)
    ax.set_ylim(-1.45, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.0
    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    ax.plot([-1.25, 1.30], [0, 0], color=MUTED, lw=1.0, ls=":")
    P = (R, 0)
    ax.scatter([0, P[0]], [0, P[1]], s=[22, 42], color=[DARK, BLUE], zorder=6)
    ax.text(P[0] + 0.08, -0.18, r"$P(R,0)$", fontsize=10.5, color=BLUE)
    s, phi = 0.62, np.deg2rad(55)
    sx, sy = s * np.cos(phi), s * np.sin(phi)
    ax.scatter([sx], [sy], s=28, color=AMBER, zorder=6)
    ax.plot([0, sx], [0, sy], color=DARK, lw=1.4)
    ax.plot([sx, P[0]], [sy, P[1]], color=GREEN, lw=1.5, ls="--")
    ax.text(0.10, 0.38, r"$s$", fontsize=11, color=DARK)
    ax.text(0.76, 0.36, r"$\mathfrak{r}$", fontsize=11.5, color=GREEN)
    angle_arc(ax, (0, 0), 0.25, 0, 55, label=r"$\phi$", label_pos=(0.30, 0.14), fontsize=10)
    ax.text(0, -1.30, r"Center coords $(s,\phi)$", ha="center", fontsize=10.5, color=DARK)

    # Right: Rim-origin (r, theta) with r_max = 2R cos(theta)
    ax = axes[1]
    ax.set_xlim(-1.4, 1.5)
    ax.set_ylim(-1.45, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), R, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    ax.plot([-1.25, 1.30], [0, 0], color=MUTED, lw=1.0, ls=":")
    ax.scatter([P[0]], [P[1]], s=42, color=BLUE, zorder=6)
    ax.text(P[0] + 0.08, -0.18, r"$P$ (origin)", fontsize=10.5, color=BLUE)
    th = np.deg2rad(32)
    r_ch = 2 * R * np.cos(th)
    qx = P[0] - r_ch * np.cos(th)
    qy = r_ch * np.sin(th)
    ax.plot([P[0], qx], [0, qy], color=GREEN, lw=1.9)
    ax.text(0.22, 0.62, r"$r_{\max}=2R\cos\theta$", fontsize=10.2, color=GREEN, bbox=dict(fc="white", ec="none", pad=1.0, alpha=0.8))
    angle_arc(ax, P, 0.32, 180 - 32, 180, label=r"$\theta$", label_pos=(P[0] - 0.42, 0.14), fontsize=10.5)
    ax.text(0, -1.30, r"Rim coords $(r,\theta)$: $\theta\in[-\frac{\pi}{2},\frac{\pi}{2}]$", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-51")


def make_p2_53():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.9))

    # Left: Diode plates
    ax = axes[0]
    ax.set_xlim(-0.4, 2.2)
    ax.set_ylim(-0.62, 1.8)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Rectangle((0.0, 0.15), 0.14, 1.30, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.6))
    ax.add_patch(Rectangle((1.55, 0.15), 0.14, 1.30, facecolor=RED_FILL, edgecolor=RED, lw=1.6))
    ax.text(0.07, -0.32, r"$x=0$" + "\n" + r"($V=0$)", ha="center", fontsize=9.8, color=BLUE)
    ax.text(1.62, -0.32, r"$x=d$" + "\n" + r"($V=V_0$)", ha="center", fontsize=9.8, color=RED)

    for yy in [0.45, 0.80, 1.15]:
        arrow(ax, (0.24, yy), (1.42, yy), color=DARK, lw=1.5, mutation_scale=10)
    ax.text(0.84, 1.32, r"$e^-$ stream ($I$)", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.84, 1.60, "Vacuum Diode", ha="center", fontsize=11, fontweight="bold", color=DARK)

    # Right: Child-Langmuir V(x), v(x), |rho(x)|
    ax = axes[1]
    x = np.linspace(0.04, 1.0, 100)
    ax.plot(x, x**(4.0 / 3.0), color=GREEN, lw=2.3, label=r"$V/V_0=(x/d)^{4/3}$")
    ax.plot(x, x**(2.0 / 3.0), color=BLUE, lw=2.0, ls="--", label=r"$v/v_0=(x/d)^{2/3}$")
    ax.plot(x, 0.25 * x**(-2.0 / 3.0), color=RED, lw=1.8, ls=":", label=r"$|\rho|\propto x^{-2/3}$")
    ax.set_xlim(0, 1.05)
    ax.set_ylim(0, 1.6)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["0", r"$d$"], fontsize=11)
    ax.set_yticks([0, 1])
    ax.set_yticklabels(["0", "1"], fontsize=10.5)
    ax.set_xlabel(r"$x$", fontsize=11.5)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.legend(frameon=False, fontsize=9.2, loc="upper right")
    ax.set_title(r"Child-Langmuir ($I = KV_0^{3/2}$)", fontsize=10.8, color=DARK)

    fig.tight_layout(w_pad=1.2)
    save_fig(fig, "ch2-p2-53")


def make_p2_54():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Closed surface deformation S vs sphere R
    ax = axes[0]
    ax.set_xlim(-1.55, 1.55)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    t = np.linspace(0, 2 * np.pi, 180)
    sx = (1.05 + 0.14 * np.cos(2 * t) + 0.08 * np.sin(3 * t)) * np.cos(t)
    sy = (0.95 + 0.10 * np.sin(2 * t)) * np.sin(t)
    ax.add_patch(Polygon(np.column_stack([sx, sy]), closed=True, facecolor=BLUE_SOFT, edgecolor=BLUE, lw=1.6))
    ax.add_patch(Circle((0, 0), 0.62, facecolor="none", edgecolor=MUTED, lw=1.4, ls="--"))
    charge_dot(ax, 0, 0, "+", r"$q$", offset=(0.10, 0.06), radius=0.075)
    ax.text(-0.56, 0.35, r"$R$", fontsize=10.5, color=SLATE)
    ax.text(0.88, 0.78, r"$S$", fontsize=11.5, color=BLUE)
    ax.text(0, -1.32, r"$\oint_S \vec{E}\cdot d\vec{a} + \frac{1}{\lambda^2}\int_V V\,d\tau = \frac{q}{\epsilon_0}$", ha="center", fontsize=10, color=DARK)

    # Right: Conductor in Yukawa electrostatics
    ax = axes[1]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 0.92, facecolor=RED_FILL, edgecolor=RED, lw=2.2))
    ax.text(0, 0.22, r"$\vec{E}=\mathbf{0},\; V=V_0$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0, -0.15, r"$\rho = \frac{\epsilon_0 V_0}{\lambda^2} \neq 0$!", ha="center", fontsize=10.5, color=RED_DARK, fontweight="bold")
    ax.text(0, -1.32, "Conductor holds bulk + surface charge", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-54")


def make_p2_55():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.7))

    # Field 1: ax x_hat
    ax = axes[0]
    X, Y = np.meshgrid(np.linspace(-1, 1, 5), np.linspace(-1, 1, 5))
    ax.quiver(X, Y, X, np.zeros_like(Y), color=BLUE, scale=6.0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(r"$\vec{E}_1 = ax\,\hat{x}$ ($\rho=\epsilon_0 a$)", fontsize=10.5, color=DARK)

    # Field 2: ay y_hat
    ax = axes[1]
    ax.quiver(X, Y, np.zeros_like(X), Y, color=GREEN, scale=6.0)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(r"$\vec{E}_2 = ay\,\hat{y}$ ($\rho=\epsilon_0 a$)", fontsize=10.5, color=DARK)

    # Field 3: (a/3) r_vec
    ax = axes[2]
    ax.quiver(X, Y, X / 2.0, Y / 2.0, color=RED, scale=4.5)
    ax.set_aspect("equal")
    ax.set_xticks([])
    ax.set_yticks([])
    ax.set_title(r"$\vec{E}_3 = \frac{a}{3}\vec{r}$ ($\rho=\epsilon_0 a$)", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-55")


def make_p2_56():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 2.8))

    ax = axes[0]
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.4, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 0.78, facecolor=RED_FILL, edgecolor=RED, lw=1.8))
    ax.text(0, 0.05, r"$q, R$", ha="center", va="center", fontsize=12, color=RED_DARK)
    ax.text(0, -1.22, r"$W_{\mathrm{elec}} = +\frac{1}{4\pi\epsilon_0}\frac{3q^2}{5R}$ (repulsive)", ha="center", fontsize=10.2, color=DARK)

    ax = axes[1]
    ax.set_xlim(-1.5, 1.5)
    ax.set_ylim(-1.4, 1.35)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.05), 0.78, facecolor=AMBER_FILL, edgecolor=AMBER, lw=2.0))
    ax.text(0, 0.05, r"Sun" + "\n" + r"$M, R$", ha="center", va="center", fontsize=11.5, color=DARK)
    for ang in [0.4, 1.9, 3.6, 5.1]:
        arrow(ax, (0.84 * np.cos(ang), 0.05 + 0.84 * np.sin(ang)),
              (1.18 * np.cos(ang), 0.05 + 1.18 * np.sin(ang)), color=AMBER, lw=1.5, mutation_scale=9)
    ax.text(0.95, 0.92, r"$P$", fontsize=11.5, color=AMBER, fontweight="bold")
    ax.text(0, -1.22, r"$W_{\mathrm{grav}} = -\frac{3GM^2}{5R}$ ($t \approx 1.9\times 10^7\,$yr)", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-56")


def make_p2_57():
    fig, axes = plt.subplots(1, 3, figsize=(8.4, 2.7))
    for ax in axes:
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.35, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")

    # (1) Circular disk (c -> 0, a=b=R)
    ax = axes[0]
    draw_ellipse_ring(ax, 0, 0, 1.05, 0.34, color=RED, lw=2.0, fill=RED_FILL)
    ax.plot([0, 1.05], [0, 0], color=DARK, lw=1.2)
    ax.text(0.50, 0.08, r"$R$", fontsize=11, color=DARK)
    ax.text(0, -0.68, r"$\sigma \propto \frac{1}{\sqrt{R^2-r^2}}$ (peaks at rim)", ha="center", fontsize=9.8, color=RED_DARK)
    ax.text(0, -1.18, r"(1) Disk ($c\to 0$)", ha="center", fontsize=10.5, color=DARK)

    # (2) Infinite ribbon (c -> 0, b -> inf)
    ax = axes[1]
    ax.add_patch(Polygon([(-0.95, -0.45), (-0.45, 0.55), (0.95, 0.55), (0.45, -0.45)],
                         closed=True, facecolor=BLUE_FILL, edgecolor=BLUE, lw=1.8))
    double_arrow(ax, (-0.95, -0.65), (0.45, -0.65), color=DARK, lw=1.2)
    ax.text(-0.25, -0.85, r"$2a$", ha="center", fontsize=10.5, color=DARK)
    ax.text(0.65, 0.72, r"$y\to\pm\infty$", fontsize=10, color=BLUE)
    ax.text(0, -1.18, r"(2) Ribbon ($b\to\infty$)", ha="center", fontsize=10.5, color=DARK)

    # (3) Conducting needle (b=c -> 0)
    ax = axes[2]
    ax.add_patch(Ellipse((0, 0.05), 2.15, 0.18, facecolor=GREEN_FILL, edgecolor=GREEN, lw=1.8))
    ax.text(-1.05, -0.25, r"$-a$", fontsize=10.5, color=DARK)
    ax.text(0.95, -0.25, r"$+a$", fontsize=10.5, color=DARK)
    ax.text(0, 0.35, r"$\lambda(x) = \frac{Q}{2a}$ (uniform!)", ha="center", fontsize=10.2, color=GREEN)
    ax.text(0, -1.18, r"(3) Needle ($b=c\to 0$)", ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=0.9)
    save_fig(fig, "ch2-p2-57")


def make_p2_58():
    fig, axes = plt.subplots(1, 3, figsize=(8.5, 2.9))
    configs = [
        (3, 0.284718, r"$n=3$: $r = 0.285a$", 180.0),
        (4, 0.546936, r"$n=4$: $r = 0.547a$", 45.0),
        (5, 0.688917, r"$n=5$: $r = 0.689a$", 36.0),
    ]
    for ax, (n, ratio, title, offset_deg) in zip(axes, configs):
        ax.set_xlim(-1.35, 1.35)
        ax.set_ylim(-1.45, 1.35)
        ax.set_aspect("equal")
        ax.axis("off")

        R = 1.05
        ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=LIGHT_SLATE, lw=1.0, ls=":"))
        angs = np.deg2rad(offset_deg + np.arange(n) * (360.0 / n))
        vx, vy = R * np.cos(angs), R * np.sin(angs)
        ax.add_patch(Polygon(np.column_stack([vx, vy]), closed=True, facecolor="none", edgecolor=SLATE, lw=1.3))

        # Symmetry spokes bisecting sides
        spoke_angs = np.deg2rad(offset_deg + (np.arange(n) + 0.5) * (360.0 / n))
        for sa in spoke_angs:
            ax.plot([0, 0.95 * R * np.cos(sa)], [0, 0.95 * R * np.sin(sa)], color=MUTED, lw=0.8, ls="--")
            ax.scatter([ratio * R * np.cos(sa)], [ratio * R * np.sin(sa)], s=36, color=GREEN, edgecolor=DARK, lw=0.8, zorder=6)

        ax.scatter([0], [0], s=36, color=GREEN, edgecolor=DARK, lw=0.8, zorder=6)
        for x, y in zip(vx, vy):
            charge_dot(ax, x, y, "+", radius=0.07)

        ax.text(0, -1.32, title, ha="center", fontsize=10.5, color=DARK)

    fig.tight_layout(w_pad=0.9)
    save_fig(fig, "ch2-p2-58")


def make_p2_59():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.1))

    # Left: Counterexample (non-uniform field from +q vs -q)
    ax = axes[0]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    # Top row (+q)
    charge_dot(ax, -1.05, 0.72, "+", r"$+q$", offset=(-0.12, 0.16), radius=0.08)
    ax.add_patch(Circle((0.45, 0.72), 0.42, facecolor=METAL_FILL, edgecolor=DARK, lw=1.5))
    ax.text(0.10, 0.72, r"$-$", fontsize=11, color=BLUE, fontweight="bold", va="center")
    ax.text(0.78, 0.72, r"$+$", fontsize=10, color=RED, fontweight="bold", va="center")
    arrow(ax, (0.0, 0.72), (-0.42, 0.72), color=GREEN, lw=1.8, mutation_scale=10)
    ax.text(-0.22, 0.86, r"$\vec{F}$", fontsize=11, color=GREEN)

    # Bottom row (-q)
    charge_dot(ax, -1.05, -0.35, "-", r"$-q$", offset=(-0.12, 0.16), radius=0.08)
    ax.add_patch(Circle((0.45, -0.35), 0.42, facecolor=METAL_FILL, edgecolor=DARK, lw=1.5))
    ax.text(0.10, -0.35, r"$+$", fontsize=10, color=RED, fontweight="bold", va="center")
    ax.text(0.78, -0.35, r"$-$", fontsize=11, color=BLUE, fontweight="bold", va="center")
    arrow(ax, (0.0, -0.35), (-0.42, -0.35), color=GREEN, lw=1.8, mutation_scale=10)
    ax.text(-0.22, -0.21, r"$\vec{F}$", fontsize=11, color=GREEN)

    ax.text(0, -1.25, r"Non-uniform: $\vec{F}$ STILL left! (False)", ha="center", fontsize=10.3, color=RED_DARK)

    # Right: Uniform field (True)
    ax = axes[1]
    ax.set_xlim(-1.6, 1.6)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0.72), 0.40, facecolor=RED_FILL, edgecolor=DARK, lw=1.5))
    ax.text(0, 0.72, r"$Q$", ha="center", va="center", fontsize=11, color=RED_DARK)
    arrow(ax, (-1.35, 0.72), (-0.65, 0.72), color=BLUE, lw=1.7, mutation_scale=10)
    ax.text(-1.0, 0.88, r"$+\vec{E}_e$", ha="center", fontsize=10.5, color=BLUE)
    arrow(ax, (0.45, 0.72), (1.15, 0.72), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(0.80, 0.88, r"$\vec{F}=Q\vec{E}_e$", ha="center", fontsize=10.5, color=GREEN)

    ax.add_patch(Circle((0, -0.35), 0.40, facecolor=RED_FILL, edgecolor=DARK, lw=1.5))
    ax.text(0, -0.35, r"$Q$", ha="center", va="center", fontsize=11, color=RED_DARK)
    arrow(ax, (-0.65, -0.35), (-1.35, -0.35), color=BLUE, lw=1.7, mutation_scale=10)
    ax.text(-1.0, -0.18, r"$-\vec{E}_e$", ha="center", fontsize=10.5, color=BLUE)
    arrow(ax, (1.15, -0.35), (0.45, -0.35), color=GREEN, lw=2.0, mutation_scale=11)
    ax.text(0.80, -0.18, r"$-\vec{F}$", ha="center", fontsize=10.5, color=GREEN)

    ax.text(0, -1.25, r"Uniform $\vec{E}_e$: $\vec{F}$ reverses (True)", ha="center", fontsize=10.3, color=GREEN)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-59")


def make_p2_60():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: Initial state
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), 1.05, facecolor=METAL_FILL, edgecolor=DARK, lw=1.7))
    ax.add_patch(Circle((0, 0), 0.56, facecolor="white", edgecolor=DARK, lw=1.5))
    # Tiny hole at right
    ax.add_patch(Rectangle((0.52, -0.08), 0.58, 0.16, facecolor="white", edgecolor="none", zorder=4))
    ax.plot([0.54, 1.04], [0.08, 0.08], color=DARK, lw=1.1, zorder=5)
    ax.plot([0.54, 1.04], [-0.08, -0.08], color=DARK, lw=1.1, zorder=5)

    charge_dot(ax, 0, 0, "+", r"$+q$", offset=(-0.12, 0.16), radius=0.08)
    ax.text(-0.22, 0.36, r"$-q$ at $a$", fontsize=9.8, color=BLUE)
    ax.text(-0.35, 1.18, r"$+q$ at $b$", fontsize=10, color=RED)
    ax.text(0, -1.32, r"Initial: $W_i = -\frac{q^2}{8\pi\epsilon_0}(\frac{1}{a}-\frac{1}{b})$", ha="center", fontsize=10.2, color=DARK)

    # Right: Final state
    ax = axes[1]
    ax.set_xlim(-1.45, 1.85)
    ax.set_ylim(-1.45, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((-0.25, 0), 1.00, facecolor=METAL_FILL, edgecolor=DARK, lw=1.7))
    ax.add_patch(Circle((-0.25, 0), 0.52, facecolor="white", edgecolor=DARK, lw=1.5))
    ax.add_patch(Rectangle((0.24, -0.08), 0.55, 0.16, facecolor="white", edgecolor="none", zorder=4))
    ax.text(-0.25, 0.0, r"neutral" + "\n" + r"shell", ha="center", va="center", fontsize=9.8, color=SLATE)
    arrow(ax, (-0.15, 0.0), (1.35, 0.0), color=GREEN, lw=1.7, ls="--", mutation_scale=11, zorder=6)
    charge_dot(ax, 1.48, 0.0, "+", r"$+q\to\infty$", offset=(-0.22, 0.18), radius=0.08)
    ax.text(0.15, -1.32, r"Final: $W_f = 0 \Rightarrow W = W_f - W_i$", ha="center", fontsize=10.2, color=DARK)

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-60")


def make_p2_61():
    fig, axes = plt.subplots(1, 2, figsize=(7.6, 3.0))

    # Left: N=11 -> all 11 on rim wins
    ax = axes[0]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.48, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    R = 1.00
    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=LIGHT_SLATE, lw=1.2))
    for k in range(11):
        ang = 2 * np.pi * k / 11.0 + np.pi / 2
        charge_dot(ax, R * np.cos(ang), R * np.sin(ang), "+", radius=0.065)
    ax.text(0, 0, r"$\Omega_{11}=48.58$" + "\n" + r"$< \Omega_{10}+10$", ha="center", va="center", fontsize=10, color=GREEN)
    ax.text(0, -1.32, r"$N=11$: All 11 on rim wins!", ha="center", fontsize=10.8, color=DARK, fontweight="bold")

    # Right: N=12 -> 11 on rim + 1 at center wins
    ax = axes[1]
    ax.set_xlim(-1.45, 1.45)
    ax.set_ylim(-1.48, 1.40)
    ax.set_aspect("equal")
    ax.axis("off")

    ax.add_patch(Circle((0, 0), R, facecolor="none", edgecolor=LIGHT_SLATE, lw=1.2))
    for k in range(11):
        ang = 2 * np.pi * k / 11.0 + np.pi / 2
        charge_dot(ax, R * np.cos(ang), R * np.sin(ang), "+", radius=0.065)
    charge_dot(ax, 0, 0, "+", radius=0.075, color=GREEN)
    ax.text(0, -0.35, r"$\Omega_{11}+11=59.58$" + "\n" + r"$< \Omega_{12}=59.81$", ha="center", va="center", fontsize=9.8, color=GREEN)
    ax.text(0, -1.32, r"$N=12$: 11 on rim + 1 center wins!", ha="center", fontsize=10.8, color=DARK, fontweight="bold")

    fig.tight_layout(w_pad=1.0)
    save_fig(fig, "ch2-p2-61")


if __name__ == "__main__":
    funcs = [
        ("ch2-p2-31", make_p2_31), ("ch2-p2-32", make_p2_32), ("ch2-p2-33", make_p2_33),
        ("ch2-p2-34", make_p2_34), ("ch2-p2-35", make_p2_35), ("ch2-p2-36", make_p2_36),
        ("ch2-p2-37", make_p2_37), ("ch2-p2-38", make_p2_38), ("ch2-p2-39", make_p2_39),
        ("ch2-p2-40", make_p2_40), ("ch2-p2-41", make_p2_41), ("ch2-p2-42", make_p2_42),
        ("ch2-p2-43", make_p2_43), ("ch2-p2-44", make_p2_44), ("ch2-p2-45", make_p2_45),
        ("ch2-p2-46", make_p2_46), ("ch2-p2-47", make_p2_47), ("ch2-p2-48", make_p2_48),
        ("ch2-p2-49", make_p2_49), ("ch2-p2-50", make_p2_50), ("ch2-p2-51", make_p2_51),
        ("ch2-p2-53", make_p2_53), ("ch2-p2-54", make_p2_54), ("ch2-p2-55", make_p2_55),
        ("ch2-p2-56", make_p2_56), ("ch2-p2-57", make_p2_57), ("ch2-p2-58", make_p2_58),
        ("ch2-p2-59", make_p2_59), ("ch2-p2-60", make_p2_60), ("ch2-p2-61", make_p2_61),
    ]
    for name, fn in funcs:
        fn()
    names = [n for n, _ in funcs]
    make_contact_sheet(names[:15], "sheet_sec4_5_6a", ncols=3)
    make_contact_sheet(names[15:], "sheet_sec6b", ncols=3)
    print("Generated Chapter 2 diagrams 2.31 - 2.61.")
