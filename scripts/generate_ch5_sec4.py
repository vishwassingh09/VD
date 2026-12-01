"""Generate Chapter 5 problems 5.21 - 5.38 diagrams (§5.4 Magnetic Vector Potential)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def draw_dot_b(ax, x, y, r=0.075, color=u.BLUE):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.0, zorder=2))
    ax.plot(x, y, "o", color=color, ms=2.5, zorder=3)


def fig_p5_21():
    fig, ax = u.setup_ax(figsize=(6.4, 2.9), xlim=(-3.2, 3.2), ylim=(-1.35, 1.45))
    boxes = [
        (-2.95, 0.25, 2.6, 0.85, u.BLUE_FILL, u.BLUE, r"$\nabla\times\vec{B} = \mu_0\vec{J}$"),
        (0.35, 0.25, 2.6, 0.85, u.GREEN_FILL, u.GREEN, r"$\nabla\cdot(\nabla\times\vec{B}) \equiv 0$"),
        (-1.65, -1.10, 3.3, 0.85, u.AMBER_FILL, u.AMBER, r"$\mu_0\nabla\cdot\vec{J} = -\mu_0\frac{\partial\rho}{\partial t} = 0$"),
    ]
    for x, y, w, h, fc, ec, txt in boxes:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.06,rounding_size=0.12",
                                    fc=fc, ec=ec, lw=1.6, zorder=2))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=10.5, color=u.DARK, zorder=4)
    u.arrow(ax, (-0.30, 0.68), (0.30, 0.68), color=u.DARK, lw=1.7, mutation_scale=11)
    u.arrow(ax, (-0.65, 0.20), (-0.30, -0.20), color=u.DARK, lw=1.5, mutation_scale=10)
    u.arrow(ax, (0.65, 0.20), (0.30, -0.20), color=u.DARK, lw=1.5, mutation_scale=10)
    ax.text(0, 1.28, r"$\mathrm{Steady\ Current\ Consistency\ of\ Amp\grave{e}re's\ Law}$",
            fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    u.save_fig(fig, "ch5-p5-21")


def fig_p5_22():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Magnetic monopole q_m radial B lines
    ax1.set_xlim(-1.6, 1.6)
    ax1.set_ylim(-1.35, 1.50)
    ax1.text(0, 1.32, r"$\mathrm{Monopole:}\ \nabla\cdot\vec{B}=\alpha_0\rho_m$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, 0), 0.16, fc=u.PURPLE_FILL, ec=u.PURPLE, lw=1.8, zorder=5))
    ax1.text(0, 0, r"$q_m$", color=u.PURPLE, fontsize=10.5, fontweight="bold", ha="center", va="center", zorder=6)
    for ang in np.linspace(0, 2 * np.pi, 8, endpoint=False):
        r0, r1 = 0.22, 1.05
        u.arrow(ax1, (r0 * np.cos(ang), r0 * np.sin(ang)), (r1 * np.cos(ang), r1 * np.sin(ang)),
                color=u.BLUE, lw=1.5, mutation_scale=10, zorder=3)
    ax1.text(0.85, -1.05, r"$\vec{B}$", color=u.BLUE, fontsize=11, fontweight="bold")

    # Right: Moving monopole q_m in electric field E
    ax2.set_xlim(-1.8, 1.8)
    ax2.set_ylim(-1.35, 1.50)
    ax2.text(0, 1.32, r"$\vec{F}_m = q_m\left(\vec{B}-\frac{1}{c^2}\vec{v}\times\vec{E}\right)$",
             fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    for xe in [-1.1, -0.4, 0.3, 1.0]:
        u.arrow(ax2, (xe, -0.75), (xe, 0.85), color=u.RED, lw=1.1, alpha=0.45, mutation_scale=9)
    ax2.text(1.22, 0.72, r"$\vec{E}$", color=u.RED, fontsize=11, fontweight="bold")
    # Monopole moving out/right and deflected into/up
    ax2.add_patch(Circle((-0.75, 0.0), 0.12, fc=u.PURPLE_FILL, ec=u.PURPLE, lw=1.5, zorder=5))
    u.arrow(ax2, (-0.60, 0.0), (0.35, 0.0), color=u.DARK, lw=2.0, mutation_scale=11, zorder=5)
    ax2.text(-0.1, 0.16, r"$\vec{v}$", color=u.DARK, fontsize=10.5)
    u.arrow(ax2, (-0.75, -0.14), (-0.75, -0.92), color=u.GREEN, lw=2.0, mutation_scale=11, zorder=5)
    ax2.text(-0.55, -0.75, r"$-\frac{q_m}{c^2}(\vec{v}\times\vec{E})$", color=u.GREEN, fontsize=9.5)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-22")


def fig_p5_23():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.5, 2.2), ylim=(-1.4, 1.65))
    # z-axis
    u.arrow(ax, (0, -1.25), (0, 1.5), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=2)
    ax.text(-0.18, 1.45, r"$z$", color=u.SLATE, fontsize=11)
    # Wire segment z1=-0.85 to z2=0.95
    z1, z2 = -0.85, 0.95
    ax.plot([0, 0], [z1, z2], color=u.RED_DARK, lw=3.2, zorder=4)
    u.arrow(ax, (0, -0.1), (0, 0.45), color=u.RED, lw=2.6, mutation_scale=12, zorder=5)
    ax.text(-0.22, 0.25, r"$I$", color=u.RED, fontsize=11.5, fontweight="bold", ha="right")
    ax.plot(0, z1, "o", color=u.RED_DARK, ms=4.5, zorder=6)
    ax.plot(0, z2, "o", color=u.RED_DARK, ms=4.5, zorder=6)
    ax.text(-0.14, z1, r"$z_1$", color=u.DARK, fontsize=10.5, ha="right", va="center")
    ax.text(-0.14, z2, r"$z_2$", color=u.DARK, fontsize=10.5, ha="right", va="center")

    # Field point P at (1.55, 0.25)
    Px, Pz = 1.55, 0.25
    ax.plot(Px, Pz, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(Px + 0.12, Pz, r"$(s,\phi,z)$", color=u.BLUE, fontsize=10.5, va="center")
    ax.plot([0, Px], [Pz, Pz], ls="--", color=u.DARK, lw=1.2, zorder=3)
    u.right_angle(ax, (0, Pz), 0.12, 0.12, color=u.DARK)
    ax.text(0.8, Pz + 0.10, r"$s$", color=u.DARK, fontsize=10.5, ha="center")

    # Rays to ends
    ax.plot([0, Px], [z1, Pz], color=u.GREEN, lw=1.3, zorder=3)
    ax.plot([0, Px], [z2, Pz], color=u.GREEN, lw=1.3, zorder=3)
    u.angle_arc(ax, (Px, Pz), 0.56, 180 - np.degrees(np.arctan2(z2 - Pz, Px)), 180,
                label=r"$\theta_2$", label_pos=(Px - 0.72, Pz + 0.11), color=u.GREEN, fontsize=10)
    u.angle_arc(ax, (Px, Pz), 0.42, 180, 180 + np.degrees(np.arctan2(Pz - z1, Px)),
                label=r"$\theta_1$", label_pos=(Px - 0.62, Pz - 0.24), color=u.GREEN, fontsize=10)

    u.save_fig(fig, "ch5-p5-23")


def fig_p5_24():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0, 1.28, r"$\vec{A}=k\hat{\phi} \Rightarrow \vec{J}=\frac{k}{\mu_0 s^2}\hat{\phi}$",
             fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    for r, c in [(0.45, u.RED), (0.85, u.RED), (1.18, u.BLUE)]:
        ls = "-" if c == u.RED else "--"
        ax1.add_patch(Circle((0, -0.05), r, fc="none", ec=c, lw=1.6, ls=ls))
        u.arrow(ax1, (0, -0.05 + r), (-0.25, -0.05 + r), color=c, lw=1.6, mutation_scale=10)
    draw_dot_b(ax1, 0, -0.05, r=0.075, color=u.GREEN)
    ax1.text(0.24, -0.18, r"$\vec{B}=\frac{k}{s}\hat{z}$", color=u.GREEN, fontsize=9.5)

    s = np.linspace(0.35, 2.2, 200)
    ax2.plot(s, 1.0 / s, color=u.GREEN, lw=2.2, label=r"$B_z = k/s$")
    ax2.plot(s, 1.0 / (s**2), color=u.RED, lw=2.2, label=r"$\mu_0 J_\phi = k/s^2$")
    ax2.set_xlabel(r"$s$", fontsize=10)
    ax2.set_ylim(0, 4.2)
    ax2.set_xlim(0.35, 2.2)
    ax2.legend(fontsize=9.5, frameon=True)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-24")


def fig_p5_25():
    fig, axes = plt.subplots(1, 3, figsize=(8.2, 2.6), dpi=160)
    x = np.linspace(-1.2, 1.2, 7)
    y = np.linspace(-1.2, 1.2, 7)
    X, Y = np.meshgrid(x, y)

    titles = [
        r"$\vec{A}_{\mathrm{sym}}=\frac{B_0}{2}(-y\hat{x}+x\hat{y})$",
        r"$\vec{A}_1=-B_0 y\,\hat{x}$",
        r"$\vec{A}_2=+B_0 x\,\hat{y}$",
    ]
    fields = [(-0.5 * Y, 0.5 * X), (-Y, np.zeros_like(X)), (np.zeros_like(X), X)]
    colors = [u.BLUE, u.RED, u.GREEN]

    for ax, ttl, (U, V), c in zip(axes, titles, fields, colors):
        ax.set_aspect("equal")
        ax.quiver(X, Y, U, V, color=c, scale=8.5, width=0.011, pivot="mid")
        ax.set_title(ttl, fontsize=9.5, fontweight="bold", color=u.DARK)
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.45, 1.45)
        ax.set_xticks([])
        ax.set_yticks([])

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-25")


def fig_p5_26():
    fig, ax = plt.subplots(figsize=(5.6, 2.8), dpi=160)
    s1 = np.linspace(0, 1.0, 100)
    s2 = np.linspace(1.0, 3.0, 150)
    # A_z / (mu0 I / 2pi): 0.5*(1 - s^2) inside, -ln(s) outside
    a1 = 0.5 * (1.0 - s1**2)
    a2 = -np.log(s2)
    ax.plot(s1, a1, color=u.RED, lw=2.4, label=r"$s \leq R:\ \frac{\mu_0 I}{4\pi}(1-s^2/R^2)$")
    ax.plot(s2, a2, color=u.BLUE, lw=2.4, label=r"$s \geq R:\ -\frac{\mu_0 I}{2\pi}\ln(s/R)$")
    ax.axhline(0, color=u.SLATE, lw=0.8)
    ax.axvline(1.0, ls="--", color=u.SLATE, lw=1.0)
    ax.plot(1.0, 0.0, "o", color=u.DARK, ms=5)
    ax.set_xlabel(r"$s/R$", fontsize=10)
    ax.set_ylabel(r"$A_z / (\mu_0 I / 2\pi)$", fontsize=9.5)
    ax.set_title(r"$\mathrm{Continuous}\ \vec{A}(s)\ \mathrm{of\ Straight\ Wire}$", fontsize=10, fontweight="bold", color=u.DARK)
    ax.legend(fontsize=8.8, loc="upper right", frameon=True)
    ax.grid(alpha=0.25)
    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-26")


def fig_p5_27():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.7), dpi=160)
    z = np.linspace(-2.0, 2.0, 300)
    # B_y(z) step jump
    ax1.plot(z[z < 0], np.ones_like(z[z < 0]), color=u.GREEN, lw=2.3)
    ax1.plot(z[z > 0], -np.ones_like(z[z > 0]), color=u.GREEN, lw=2.3)
    ax1.plot([0, 0], [-1, 1], ls=":", color=u.GREEN, lw=1.4)
    ax1.axhline(0, color=u.SLATE, lw=0.8)
    ax1.set_title(r"$B_y(z) / (\frac{\mu_0 K}{2})$", fontsize=10, fontweight="bold", color=u.DARK)
    ax1.set_xlabel(r"$z$", fontsize=10)
    ax1.set_ylim(-1.35, 1.35)
    ax1.set_yticks([-1, 0, 1])
    ax1.grid(alpha=0.25)

    # A_x(z) = -|z| continuous cusp
    ax2.plot(z, -np.abs(z), color=u.RED, lw=2.3)
    ax2.axhline(0, color=u.SLATE, lw=0.8)
    ax2.axvline(0, ls="--", color=u.SLATE, lw=0.9)
    ax2.set_title(r"$A_x(z) = -\frac{\mu_0 K}{2}|z|$", fontsize=10, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$z$", fontsize=10)
    ax2.set_ylim(-2.2, 0.35)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-27")


def fig_p5_28():
    fig, ax = u.setup_ax(figsize=(6.4, 2.8), xlim=(-3.2, 3.2), ylim=(-1.35, 1.45))
    # Central box: A integral formula -> 3 consequences
    ax.add_patch(FancyBboxPatch((-1.55, 0.45), 3.1, 0.78, boxstyle="round,pad=0.05,rounding_size=0.12",
                                fc=u.BLUE_FILL, ec=u.BLUE, lw=1.6, zorder=2))
    ax.text(0, 0.84, r"$\vec{A}(\vec{r})=\frac{\mu_0}{4\pi}\int \frac{\vec{J}(\vec{r}')}{\mathscr{r}}\,d\tau'$",
            ha="center", va="center", fontsize=10.8, color=u.DARK, zorder=4)

    targets = [
        (-2.95, -1.05, 1.75, 0.80, u.GREEN_FILL, u.GREEN, r"$\mathrm{(a)}\ \nabla\cdot\vec{A}=0$", (-0.95, 0.40), (-2.05, -0.20)),
        (-0.90, -1.05, 1.80, 0.80, u.AMBER_FILL, u.AMBER, r"$\mathrm{(b)}\ \nabla\times\vec{A}=\vec{B}$", (0.0, 0.40), (0.0, -0.20)),
        (1.20, -1.05, 1.75, 0.80, u.RED_FILL, u.RED, r"$\mathrm{(c)}\ \nabla^2\vec{A}=-\mu_0\vec{J}$", (0.95, 0.40), (2.05, -0.20)),
    ]
    for x, y, w, h, fc, ec, txt, p1, p2 in targets:
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.05,rounding_size=0.12",
                                    fc=fc, ec=ec, lw=1.5, zorder=2))
        ax.text(x + w / 2, y + h / 2, txt, ha="center", va="center", fontsize=9.8, color=u.DARK, zorder=4)
        u.arrow(ax, p1, p2, color=u.DARK, lw=1.5, mutation_scale=10, zorder=5)

    u.save_fig(fig, "ch5-p5-28")


def fig_p5_29():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.9), dpi=160)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Loop}\ a\to b\ \mathrm{Around\ Wire}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    draw_dot_b(ax1, 0, -0.05, r=0.09, color=u.RED)
    ax1.text(0.18, -0.22, r"$I$", color=u.RED, fontsize=11, fontweight="bold")
    # Branch cut along +x
    ax1.plot([0, 1.35], [-0.05, -0.05], ls="--", color=u.SLATE, lw=1.4)
    ax1.text(0.45, -0.22, r"$\mathrm{cut}$", color=u.SLATE, fontsize=8.8)
    # Path from a near +0 to b near 2pi
    th = np.linspace(0.08, 2 * np.pi - 0.08, 160)
    ax1.plot(0.85 * np.cos(th), -0.05 + 0.85 * np.sin(th), color=u.BLUE, lw=2.2)
    u.arrow(ax1, (0, 0.80), (-0.25, 0.80), color=u.BLUE, lw=2.2, mutation_scale=11)
    ax1.plot(0.85, -0.05 + 0.08, "o", color=u.GREEN, ms=4.5)
    ax1.plot(0.85, -0.05 - 0.08, "o", color=u.PURPLE, ms=4.5)
    ax1.text(1.04, 0.16, r"$a$", color=u.GREEN, fontsize=10.5)
    ax1.text(1.04, -0.26, r"$b$", color=u.PURPLE, fontsize=10.5)

    # Right: Staircase multivalued U(phi)
    phi = np.linspace(0, 2 * np.pi, 100)
    for k, c in [(0, u.BLUE), (1, u.GREEN), (2, u.PURPLE)]:
        ax2.plot(phi / np.pi, -(phi + 2 * np.pi * k) / (2 * np.pi), color=c, lw=2.0)
    ax2.set_title(r"$U(\phi) = -\frac{\mu_0 I}{2\pi}\phi\ \mathrm{(multivalued)}$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$\phi / \pi$", fontsize=10)
    ax2.set_ylabel(r"$U / (\mu_0 I)$", fontsize=9.5)
    ax2.set_xticks([0, 1, 2])
    ax2.set_yticks([-3, -2, -1, 0])
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-29")


def fig_p5_30():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.75, 1.95), ylim=(-1.35, 1.50))
    R = 1.08
    ax.add_patch(Circle((0, -0.05), R, fc=u.BLUE_FILL, ec=u.DARK, lw=1.6, alpha=0.35, zorder=2))
    # Field point sphere r < R
    r_pt = 0.65
    ax.add_patch(Circle((0, -0.05), r_pt, fc=u.AMBER_FILL, ec=u.BLUE, lw=1.6, ls="--", alpha=0.5, zorder=3))
    # Shell inside (rbar < r) and shell outside (rbar > r)
    ax.add_patch(Circle((0, -0.05), 0.36, fc="none", ec=u.RED, lw=2.0, zorder=4))
    ax.add_patch(Circle((0, -0.05), 0.86, fc="none", ec=u.GREEN, lw=2.0, zorder=4))
    u.arrow(ax, (0, -1.25), (0, 1.32), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=5)
    ax.text(0.10, 1.24, r"$\vec{\omega}$", color=u.SLATE, fontsize=11)

    ax.plot(r_pt * np.cos(0.45), -0.05 + r_pt * np.sin(0.45), "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(r_pt * np.cos(0.45) + 0.12, -0.05 + r_pt * np.sin(0.45) + 0.05, r"$r$", color=u.BLUE, fontsize=11)
    ax.text(-1.15, 0.85, r"$\bar{r}<r:\ \mathrm{exterior}$", color=u.RED, fontsize=9.2, ha="right")
    ax.text(1.12, -0.85, r"$\bar{r}>r:\ \mathrm{interior}$", color=u.GREEN, fontsize=9.2, ha="left")
    ax.text(-0.90, -0.95, r"$R$", color=u.DARK, fontsize=10.5)

    u.save_fig(fig, "ch5-p5-30")


def fig_p5_31():
    fig, ax = u.setup_ax(figsize=(5.4, 3.0), xlim=(-0.6, 2.6), ylim=(-0.55, 1.85))
    # Axes
    u.arrow(ax, (0, 0), (2.3, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(2.35, 0, r"$x$", color=u.SLATE, fontsize=11, va="center")
    u.arrow(ax, (0, 0), (0, 1.65), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(-0.18, 1.62, r"$y$", color=u.SLATE, fontsize=11)

    # Path (0,0,z) -> (0,y,z) -> (x,y,z)
    P0 = (0.0, 0.0)
    P1 = (0.0, 1.05)
    P2 = (1.65, 1.05)
    u.arrow(ax, P0, P1, color=u.BLUE, lw=2.4, mutation_scale=12, zorder=5)
    u.arrow(ax, P1, P2, color=u.RED, lw=2.4, mutation_scale=12, zorder=5)
    ax.plot(*P0, "o", color=u.DARK, ms=5, zorder=6)
    ax.plot(*P1, "o", color=u.BLUE, ms=5, zorder=6)
    ax.plot(*P2, "o", color=u.RED, ms=5.5, zorder=6)
    ax.text(-0.18, -0.18, r"$(0,0,z)$", color=u.DARK, fontsize=9.8)
    ax.text(-0.12, 1.15, r"$(0,y,z)$", color=u.BLUE, fontsize=9.8, ha="right")
    ax.text(1.75, 1.12, r"$(x,y,z)$", color=u.RED_DARK, fontsize=10)

    ax.text(-0.15, 0.52, r"$\int_0^y F_x\,dy'$", color=u.BLUE, fontsize=9.5, ha="right")
    ax.text(0.82, 1.24, r"$\int_0^x F_z\,dx',\ -\int_0^x F_y\,dx'$", color=u.RED, fontsize=9.5, ha="center")
    ax.text(1.15, 0.30, r"$A_x = 0$", color=u.DARK, fontsize=10.5, ha="center")

    u.save_fig(fig, "ch5-p5-31")


def fig_p5_32():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.7), dpi=160)
    # (a) Infinite solenoid B_z(s) jump at s=R
    s_in = np.linspace(0, 1.0, 60)
    s_out = np.linspace(1.0, 2.0, 60)
    ax1.plot(s_in, np.ones_like(s_in), color=u.BLUE, lw=2.4)
    ax1.plot(s_out, np.zeros_like(s_out), color=u.BLUE, lw=2.4)
    ax1.plot([1.0, 1.0], [0, 1], ls=":", color=u.RED, lw=1.6)
    ax1.set_title(r"$\mathrm{(a)\ Solenoid:}\ \Delta B_z = -\mu_0 K$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax1.set_xlabel(r"$s/R$", fontsize=10)
    ax1.set_ylabel(r"$B_z / (\mu_0 n I)$", fontsize=9.5)
    ax1.set_xticks([0, 1, 2])
    ax1.set_yticks([0, 1])
    ax1.set_ylim(-0.15, 1.3)
    ax1.grid(alpha=0.25)

    # (b) Spinning spherical shell A_phi(r) continuous with slope kink
    r_in = np.linspace(0, 1.0, 80)
    r_out = np.linspace(1.0, 2.6, 120)
    ax2.plot(r_in, r_in, color=u.RED, lw=2.4, label=r"$\propto r\ (r\leq R)$")
    ax2.plot(r_out, 1.0 / (r_out**2), color=u.GREEN, lw=2.4, label=r"$\propto 1/r^2\ (r\geq R)$")
    ax2.axvline(1.0, ls="--", color=u.SLATE, lw=0.9)
    ax2.plot(1.0, 1.0, "o", color=u.DARK, ms=5)
    ax2.set_title(r"$\mathrm{(b)\ Shell:}\ \Delta(\partial_r A_\phi) = -\mu_0 K$", fontsize=9.8, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$r/R$", fontsize=10)
    ax2.set_ylabel(r"$A_\phi / (\frac{1}{3}\mu_0 R^2\omega\sigma\sin\theta)$", fontsize=8.8)
    ax2.legend(fontsize=8.5, loc="upper right", frameon=True)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-32")


def fig_p5_33():
    fig, ax = u.setup_ax(figsize=(5.6, 3.0), xlim=(-2.1, 2.1), ylim=(-1.35, 1.45))
    # Surface patch z=0
    patch = Polygon([(-1.7, -0.35), (1.1, -0.35), (1.7, 0.35), (-1.1, 0.35)],
                    fc=u.BLUE_FILL, ec=u.BLUE, lw=1.5, alpha=0.75, zorder=2)
    ax.add_patch(patch)
    # K = K x_hat along right
    for dy in [-0.16, 0.0, 0.16]:
        u.arrow(ax, (-0.8 + dy * 0.85, dy), (0.7 + dy * 0.85, dy), color=u.RED, lw=1.7, mutation_scale=10, zorder=4)
    ax.text(1.05, 0.02, r"$\vec{K}=K\hat{x}$", color=u.RED, fontsize=10.5, fontweight="bold")
    # n_hat = z_hat upward
    u.arrow(ax, (0, 0), (0, 1.05), color=u.DARK, lw=1.8, mutation_scale=11, zorder=5)
    ax.text(0.14, 0.92, r"$\hat{n}=\hat{z}$", color=u.DARK, fontsize=10.5)

    # Labels above & below
    ax.text(-1.85, 0.90, r"$\partial_x \vec{A},\ \partial_y \vec{A}\ \mathrm{continuous}$", color=u.BLUE, fontsize=9.5, ha="left")
    ax.text(0, -0.82, r"$\frac{\partial\vec{A}_{\mathrm{above}}}{\partial n} - \frac{\partial\vec{A}_{\mathrm{below}}}{\partial n} = -\mu_0\vec{K}$",
            color=u.DARK, fontsize=10.2, ha="center")
    u.save_fig(fig, "ch5-p5-33")


def fig_p5_34():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.4, 2.2), ylim=(-1.15, 1.85))
    # Origin with m along z
    u.arrow(ax, (0, -0.9), (0, 1.65), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=2)
    ax.text(-0.14, 1.58, r"$z$", color=u.SLATE, fontsize=11)
    u.arrow(ax, (0, 0), (0, 0.75), color=u.RED, lw=2.8, mutation_scale=13, zorder=6)
    ax.text(-0.26, 0.42, r"$\vec{m}$", color=u.RED, fontsize=12, fontweight="bold")

    # Point P at (r, theta)
    th = np.radians(48)
    Px, Pz = 1.15 * np.sin(th), 1.15 * np.cos(th)
    ax.plot([0, Px], [0, Pz], color=u.DARK, lw=1.3, ls="--", zorder=3)
    ax.plot(Px, Pz, "o", color=u.BLUE, ms=5.5, zorder=6)
    u.angle_arc(ax, (0, 0), 0.38, 42, 90, label=r"$\theta$", label_pos=(0.14, 0.45), color=u.DARK, fontsize=10.5)

    # Unit vectors r_hat and theta_hat at P
    rhat = np.array([np.sin(th), np.cos(th)])
    that = np.array([np.cos(th), -np.sin(th)])
    u.arrow(ax, (Px, Pz), (Px + 0.55 * rhat[0], Pz + 0.55 * rhat[1]), color=u.GREEN, lw=1.8, mutation_scale=11, zorder=5)
    u.arrow(ax, (Px, Pz), (Px + 0.55 * that[0], Pz + 0.55 * that[1]), color=u.AMBER, lw=1.8, mutation_scale=11, zorder=5)
    ax.text(Px + 0.62 * rhat[0], Pz + 0.62 * rhat[1], r"$\hat{r}$", color=u.GREEN, fontsize=11)
    ax.text(Px + 0.62 * that[0], Pz + 0.62 * that[1], r"$\hat{\theta}$", color=u.AMBER, fontsize=11)

    # B_dip direction ~ 2 cos(th) r_hat + sin(th) theta_hat
    bvec = 2 * np.cos(th) * rhat + np.sin(th) * that
    bvec = bvec / np.linalg.norm(bvec) * 0.78
    u.arrow(ax, (Px, Pz), (Px + bvec[0], Pz + bvec[1]), color=u.BLUE, lw=2.3, mutation_scale=12, zorder=6)
    ax.text(Px + bvec[0] + 0.08, Pz + bvec[1] + 0.05, r"$\vec{B}_{\mathrm{dip}}$", color=u.BLUE, fontsize=11, fontweight="bold")

    u.save_fig(fig, "ch5-p5-34")


def fig_p5_35():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.9, 2.1), ylim=(-1.25, 1.75))
    # Tilted circular loop in xy plane
    u.draw_ellipse_ring(ax, 0, -0.35, 1.15, 0.36, color=u.RED_DARK, fill=u.RED_FILL, lw=2.2, alpha=0.45, zorder=3)
    # CCW arrows
    u.arrow(ax, (0.2, -0.71), (0.48, -0.68), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax.text(1.20, -0.45, r"$R,\ I$", color=u.RED_DARK, fontsize=10.5)
    # z-axis and m = pi I R^2 z_hat
    u.arrow(ax, (0, -0.35), (0, 1.45), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=2)
    ax.text(-0.15, 1.42, r"$z$", color=u.SLATE, fontsize=11)
    u.arrow(ax, (0, -0.35), (0, 0.48), color=u.RED, lw=2.6, mutation_scale=12, zorder=6)
    ax.text(-0.24, 0.22, r"$\vec{m}$", color=u.RED, fontsize=11.5, fontweight="bold")

    # Far field point P(r, theta)
    Px, Pz = 1.42, 1.05
    ax.plot([0, Px], [-0.35, Pz], ls="--", color=u.DARK, lw=1.2, zorder=4)
    ax.plot(Px, Pz, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(Px + 0.12, Pz + 0.06, r"$P(r,\theta),\ r\gg R$", color=u.BLUE, fontsize=10.2)
    u.angle_arc(ax, (0, -0.35), 0.45, 45, 90, label=r"$\theta$", label_pos=(0.18, 0.16), color=u.DARK, fontsize=10.5)

    u.save_fig(fig, "ch5-p5-35")


def fig_p5_36():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.9, 1.9), ylim=(-1.25, 1.75))
    # Tilted square loop in xy plane side w
    sq = Polygon([(-1.05, -0.75), (0.65, -0.75), (1.05, 0.05), (-0.65, 0.05)],
                 fc=u.RED_FILL, ec=u.RED_DARK, lw=2.1, alpha=0.45, zorder=2)
    ax.add_patch(sq)
    ax.plot([-1.05, 0.65, 1.05, -0.65, -1.05], [-0.75, -0.75, 0.05, 0.05, -0.75], color=u.RED_DARK, lw=2.1, zorder=3)
    u.arrow(ax, (-0.3, -0.75), (0.2, -0.75), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax.text(-0.15, -0.98, r"$w,\ I$", color=u.RED_DARK, fontsize=10.5, ha="center")

    # Center O=(0,-0.35), field point P=(0, 1.15)
    ax.plot([0, 0], [-0.35, 1.50], ls="--", color=u.SLATE, lw=1.1, zorder=2)
    P = (0.0, 1.15)
    ax.plot(*P, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(0.12, 1.20, r"$P(0,0,z)$", color=u.BLUE, fontsize=10.5)
    ax.text(-0.14, 0.45, r"$z$", color=u.DARK, fontsize=10.5, ha="right")

    # Line to midpoint of front side (0, -0.75) & right side (0.85, -0.35)
    ax.plot([0, 0.85], [1.15, -0.35], color=u.GREEN, lw=1.4, zorder=4)
    ax.plot([0, 0.85], [-0.35, -0.35], ls=":", color=u.DARK, lw=1.1)
    ax.text(0.55, 0.50, r"$s$", color=u.GREEN, fontsize=10.5)
    ax.text(0.45, -0.50, r"$w/2$", color=u.DARK, fontsize=9.8)

    u.save_fig(fig, "ch5-p5-36")


def fig_p5_37():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) Disk ring dm
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.25, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{(a)\ Rotating\ Disk:}\ dm=\pi r^2 dI$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    u.draw_ellipse_ring(ax1, 0, -0.1, 1.20, 0.48, color=u.DARK, fill=u.BLUE_FILL, lw=1.6)
    u.draw_ellipse_ring(ax1, 0, -0.1, 0.72, 0.28, color=u.RED, fill="none", lw=3.0)
    u.arrow(ax1, (0, -0.1), (0, 1.0), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax1.text(0.10, 0.92, r"$\vec{\omega}$", color=u.SLATE, fontsize=10.5)
    ax1.plot([0, 0.72], [-0.1, -0.1], color=u.RED, lw=1.3)
    ax1.text(0.36, -0.02, r"$r$", color=u.RED, fontsize=10)
    ax1.text(0.95, -0.55, r"$R$", color=u.DARK, fontsize=10)

    # (b) Shell ring dm
    ax2.set_xlim(-1.5, 1.5)
    ax2.set_ylim(-1.25, 1.45)
    ax2.text(0, 1.28, r"$\mathrm{(b)\ Spinning\ Shell:}\ m=\frac{4\pi}{3}\sigma R^4\omega$", fontsize=9.6, fontweight="bold", color=u.DARK, ha="center")
    R = 0.92
    ax2.add_patch(Circle((0, -0.05), R, fc=u.AMBER_FILL, ec=u.DARK, lw=1.6, alpha=0.45))
    th = np.radians(52)
    u.draw_ellipse_ring(ax2, 0, -0.05 + R * np.cos(th), R * np.sin(th), 0.14, color=u.RED, fill=u.RED_FILL, lw=2.2, alpha=0.8)
    u.arrow(ax2, (0, -1.15), (0, 1.05), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax2.plot([0, R * np.sin(th)], [-0.05, -0.05 + R * np.cos(th)], color=u.DARK, lw=1.3)
    u.angle_arc(ax2, (0, -0.05), 0.30, 38, 90, label=r"$\theta$", label_pos=(0.12, 0.30), color=u.DARK, fontsize=10)
    ax2.text(0.45, 0.10, r"$R$", color=u.DARK, fontsize=10)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-37")


def fig_p5_38():
    fig, ax = u.setup_ax(figsize=(5.5, 3.1), xlim=(-1.9, 2.3), ylim=(-1.35, 1.55))
    # Localized volume current blob
    t = np.linspace(0, 2 * np.pi, 180)
    bx = -0.55 + 0.72 * np.cos(t) + 0.12 * np.sin(2 * t)
    by = -0.15 + 0.58 * np.sin(t) + 0.08 * np.cos(3 * t)
    ax.fill(bx, by, color=u.RED_FILL, alpha=0.55, zorder=2)
    ax.plot(bx, by, color=u.RED_DARK, lw=1.8, zorder=3)
    ax.text(-1.22, 0.62, r"$\vec{J}(\vec{r}')$", color=u.RED_DARK, fontsize=11, fontweight="bold", ha="right")

    # Origin O inside or near blob
    O = (-0.85, -0.55)
    rp = (-0.30, 0.05)
    rf = (1.65, 0.95)
    ax.plot(*O, "o", color=u.DARK, ms=4.5, zorder=6)
    ax.text(O[0] - 0.16, O[1] - 0.15, r"$O$", color=u.DARK, fontsize=10.5)
    ax.plot(*rp, "o", color=u.RED, ms=4.5, zorder=6)
    ax.plot(*rf, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(rf[0] + 0.10, rf[1] + 0.06, r"$P(\vec{r})$", color=u.BLUE, fontsize=10.5)

    u.arrow(ax, O, rp, color=u.RED, lw=1.5, mutation_scale=10, zorder=5)
    u.arrow(ax, O, rf, color=u.BLUE, lw=1.6, mutation_scale=10, zorder=5)
    u.arrow(ax, rp, rf, color=u.GREEN, lw=1.5, ls="--", mutation_scale=10, zorder=5)
    ax.text(-0.62, -0.12, r"$\vec{r}'$", color=u.RED, fontsize=10.5)
    ax.text(0.55, 0.02, r"$\vec{r}$", color=u.BLUE, fontsize=10.5)
    ax.text(0.60, 0.65, r"$\mathscr{r}$", color=u.GREEN, fontsize=10.5)
    a1 = np.degrees(np.arctan2(rp[1] - O[1], rp[0] - O[0]))
    a2 = np.degrees(np.arctan2(rf[1] - O[1], rf[0] - O[0]))
    u.angle_arc(ax, O, 0.42, a2, a1, label=r"$\alpha$", label_pos=(-0.38, -0.26), color=u.DARK, fontsize=10)
    ax.text(0.65, -0.95, r"$\vec{A}_{\mathrm{mon}}=0,\ \vec{m}=\frac{1}{2}\int(\vec{r}'\times\vec{J})\,d\tau'$",
            color=u.DARK, fontsize=9.5, ha="center")

    u.save_fig(fig, "ch5-p5-38")


if __name__ == "__main__":
    funcs = [
        fig_p5_21, fig_p5_22, fig_p5_23, fig_p5_24, fig_p5_25, fig_p5_26,
        fig_p5_27, fig_p5_28, fig_p5_29, fig_p5_30, fig_p5_31, fig_p5_32,
        fig_p5_33, fig_p5_34, fig_p5_35, fig_p5_36, fig_p5_37, fig_p5_38,
    ]
    names = [f"ch5-p5-{i:02d}" for i in range(21, 39)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names[:9], "sheet_ch5_sec4_a", ncols=3)
    u.make_contact_sheet(names[9:], "sheet_ch5_sec4_b", ncols=3)
    print("Generated Chapter 5 problems 5.21 - 5.38.")
