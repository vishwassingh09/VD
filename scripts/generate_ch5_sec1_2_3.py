"""Generate Chapter 5 problems 5.1 - 5.20 diagrams (§5.1 - §5.3)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon, Rectangle, Arc, Wedge

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def draw_x_b(ax, x, y, r=0.075, color=u.BLUE):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.0, zorder=2))
    d = r * 0.55
    ax.plot([x - d, x + d], [y - d, y + d], color=color, lw=1.0, zorder=3)
    ax.plot([x - d, x + d], [y + d, y - d], color=color, lw=1.0, zorder=3)


def draw_dot_b(ax, x, y, r=0.075, color=u.BLUE):
    ax.add_patch(Circle((x, y), r, fc="white", ec=color, lw=1.0, zorder=2))
    ax.plot(x, y, "o", color=color, ms=2.5, zorder=3)


def fig_p5_01():
    fig, ax = u.setup_ax(figsize=(5.4, 3.4), xlim=(-1.4, 2.8), ylim=(-0.55, 2.35))
    # Field region x > 0 shaded
    rect = Rectangle((0.0, -0.16), 2.55, 2.31, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.0, ls="--", alpha=0.45, zorder=1)
    ax.add_patch(rect)
    for bx in [0.55, 1.35, 2.15]:
        for by in [0.22, 0.95, 1.65]:
            draw_x_b(ax, bx, by, r=0.07)
    ax.text(2.25, 1.95, r"$\vec{B}\ (\mathrm{into\ page})$", color=u.BLUE, fontsize=10, ha="right")

    # Circle of curvature centered at C = (0, R) with R = 1.65
    R = 1.65
    # Incoming line at y=0
    ax.plot([-1.15, 2.25], [0.0, 0.0], ls=":", color=u.SLATE, lw=1.2, zorder=2)
    u.arrow(ax, (-1.1, 0.0), (-0.15, 0.0), color=u.RED, lw=2.2, zorder=5)
    ax.text(-0.7, 0.14, r"$\vec{v}$", color=u.RED, fontsize=11.5, fontweight="bold")

    # Circular arc up to angle phi where a = R sin(phi), d = R(1 - cos(phi))
    a = 1.48
    phi = np.arcsin(a / R)
    th = np.linspace(-np.pi / 2, -np.pi / 2 + phi, 150)
    ax.plot(R * np.cos(th), R + R * np.sin(th), color=u.RED, lw=2.3, zorder=4)
    # Exit tangent continuation
    px, py = a, R - np.sqrt(R**2 - a**2)
    ax.plot(px, py, "o", color=u.RED_DARK, ms=5.5, zorder=6)

    # Center C(0, R) and right triangle
    ax.plot(0, R, "o", color=u.DARK, ms=4.5, zorder=6)
    ax.text(-0.14, R + 0.06, r"$C$", color=u.DARK, fontsize=11, ha="right")
    ax.plot([0, 0], [0, R], ls="--", color=u.DARK, lw=1.2)
    ax.plot([0, a], [py, py], ls="--", color=u.GREEN, lw=1.3)
    ax.plot([0, a], [R, py], color=u.DARK, lw=1.4)
    u.right_angle(ax, (0, py), 0.12, 0.12, color=u.GREEN)

    # Labels
    ax.text(-0.14, R * 0.55, r"$R-d$", color=u.DARK, fontsize=10.5, ha="right")
    ax.text(0.82, 0.5 * (R + py) + 0.15, r"$R$", color=u.DARK, fontsize=11)
    ax.text(0.74, py - 0.17, r"$a$", color=u.GREEN, fontsize=11, ha="center")
    # Vertical deflection d
    u.double_arrow(ax, (a + 0.18, 0.0), (a + 0.18, py), color=u.PURPLE, lw=1.3)
    ax.text(a + 0.30, 0.5 * py, r"$d$", color=u.PURPLE, fontsize=11, va="center")
    # Dimension a along bottom
    u.double_arrow(ax, (0.0, -0.30), (a, -0.30), color=u.GREEN, lw=1.2)
    ax.text(0.5 * a, -0.48, r"$a$", color=u.GREEN, fontsize=11, ha="center")

    u.save_fig(fig, "ch5-p5-01")


def fig_p5_02():
    fig, ax = u.setup_ax(figsize=(6.2, 3.0), xlim=(-0.5, 8.2), ylim=(-1.35, 1.55))
    u.arrow(ax, (-0.3, 0), (7.9, 0), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(8.0, 0, r"$y$", fontsize=11, color=u.SLATE, va="center")
    u.arrow(ax, (0, -1.25), (0, 1.4), color=u.SLATE, lw=1.2, mutation_scale=10)
    ax.text(-0.22, 1.38, r"$z$", fontsize=11, color=u.SLATE)

    wt = np.linspace(0, 2.5 * np.pi, 350)
    # (1) v(0) = (E/B) y_hat -> straight line z=0
    ax.plot([0, 7.3], [0, 0], color=u.GREEN, lw=2.2, label=r"$\mathrm{(1)}\ \vec{v}_0=\frac{E}{B}\hat{y}$", zorder=4)

    # (2) Curtate cycloid Rb = 0.45 -> z = Rb(1 - cos wt), y = Rb(2wt - sin wt)
    Rb = 0.44
    y2 = Rb * (2 * wt - np.sin(wt))
    z2 = Rb * (1 - np.cos(wt))
    ax.plot(y2, z2, color=u.BLUE, lw=2.1, label=r"$\mathrm{(2)}\ \vec{v}_0=\frac{E}{2B}\hat{y}$", zorder=5)

    # (3) Prolate trochoid Rc = 0.85 -> y = Rc(1 + wt - cos wt), z = Rc sin wt
    Rc = 0.85
    wt3 = np.linspace(0, 2.5 * np.pi, 450)
    y3 = Rc * (1 + wt3 - np.cos(wt3))
    z3 = Rc * np.sin(wt3)
    ax.plot(y3, z3, color=u.RED, lw=2.0, label=r"$\mathrm{(3)}\ \vec{v}_0=\frac{E}{B}(\hat{y}+\hat{z})$", zorder=3)

    ax.legend(loc="upper right", fontsize=8.8, frameon=True, facecolor="white", framealpha=0.92, ncol=3)
    u.save_fig(fig, "ch5-p5-02")


def fig_p5_03():
    fig, ax = u.setup_ax(figsize=(6.4, 2.9), xlim=(-2.4, 3.2), ylim=(-1.4, 1.5))
    # Parallel plates for E (velocity selector)
    ax.add_patch(Rectangle((-1.6, 0.85), 2.2, 0.16, fc=u.RED_FILL, ec=u.RED, lw=1.2))
    ax.add_patch(Rectangle((-1.6, -1.01), 2.2, 0.16, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.2))
    ax.text(-0.5, 1.12, r"$+\sigma$", color=u.RED, fontsize=10, ha="center")
    ax.text(-0.5, -1.25, r"$-\sigma$", color=u.BLUE, fontsize=10, ha="center")
    for xe in [-1.2, -0.5, 0.2]:
        u.arrow(ax, (xe, 0.78), (xe, -0.78), color=u.RED, lw=1.1, alpha=0.55, mutation_scale=9)
    ax.text(-1.05, 0.42, r"$\vec{E}$", color=u.RED, fontsize=11, fontweight="bold")

    # Magnetic field region spanning x in [-1.6, 2.7]
    for bx in np.linspace(-1.3, 2.5, 6):
        for by in [-0.5, 0.5]:
            draw_x_b(ax, bx, by, r=0.065)
    ax.text(2.65, 0.95, r"$\vec{B}$", color=u.BLUE, fontsize=11.5, fontweight="bold")

    # Beam straight inside velocity selector, then curves downward in B-only region
    ax.plot([-2.2, 0.6], [0, 0], color=u.DARK, lw=2.3, zorder=5)
    u.arrow(ax, (-2.1, 0), (-1.65, 0), color=u.DARK, lw=2.2, mutation_scale=11, zorder=6)
    ax.text(-2.0, 0.22, r"$v=E/B$", color=u.DARK, fontsize=10)

    # Curve downward after x=0.6 with R=1.8
    R = 1.8
    th = np.linspace(np.pi / 2, 0.22, 120)
    ax.plot(0.6 + R * np.cos(th), -R + R * np.sin(th), color=u.GREEN, lw=2.3, zorder=5)
    ax.plot(0.6 + R * np.cos(0.22), -R + R * np.sin(0.22), "o", color=u.GREEN, ms=5)
    ax.text(1.92, -0.32, r"$\mathrm{radius}\ R$", color=u.GREEN, fontsize=10.5)
    ax.text(-0.5, 1.32, r"$\mathrm{(1)\ Crossed}\ \vec{E},\vec{B}$", fontsize=9.8, ha="center", color=u.DARK)
    ax.text(1.7, 1.32, r"$\mathrm{(2)}\ \vec{E}=0,\ \vec{B}\ \mathrm{only}$", fontsize=9.8, ha="center", color=u.GREEN)

    u.save_fig(fig, "ch5-p5-03")


def fig_p5_04():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-2.1, 2.2), ylim=(-1.55, 1.65))
    # Axes y (right) and z (up)
    u.arrow(ax, (-1.8, 0), (1.9, 0), color=u.SLATE, lw=1.1, mutation_scale=10)
    ax.text(1.96, 0, r"$y$", color=u.SLATE, fontsize=11, va="center")
    u.arrow(ax, (0, -1.4), (0, 1.5), color=u.SLATE, lw=1.1, mutation_scale=10)
    ax.text(-0.18, 1.48, r"$z$", color=u.SLATE, fontsize=11)

    # Square loop side a=1.7 centered at (0,0)
    h = 0.85
    sq = Rectangle((-h, -h), 2 * h, 2 * h, fc=u.AMBER_FILL, ec=u.RED_DARK, lw=2.2, alpha=0.45, zorder=3)
    ax.add_patch(sq)
    ax.plot([-h, h, h, -h, -h], [-h, -h, h, h, -h], color=u.RED_DARK, lw=2.2, zorder=4)
    # CCW arrows
    u.arrow(ax, (-0.15, -h), (0.25, -h), color=u.RED, lw=2.2, mutation_scale=12, zorder=5)
    u.arrow(ax, (h, -0.15), (h, 0.25), color=u.RED, lw=2.2, mutation_scale=12, zorder=5)
    u.arrow(ax, (0.15, h), (-0.25, h), color=u.RED, lw=2.2, mutation_scale=12, zorder=5)
    u.arrow(ax, (-h, 0.15), (-h, -0.25), color=u.RED, lw=2.2, mutation_scale=12, zorder=5)
    ax.text(1.05, 0.45, r"$I$", color=u.RED, fontsize=11.5, fontweight="bold")
    ax.text(0.0, -1.08, r"$\mathrm{side}\ a$", color=u.DARK, fontsize=10.2, ha="center")

    # B = k z x_hat: out of page (dots) for z>0, into page (x) for z<0
    for bx in [-1.35, -0.45, 0.45, 1.35]:
        draw_dot_b(ax, bx, 1.12, r=0.068, color=u.BLUE)
        draw_dot_b(ax, bx, 0.45, r=0.052, color=u.BLUE)
        draw_x_b(ax, bx, -0.45, r=0.052, color=u.BLUE)
        draw_x_b(ax, bx, -1.12, r=0.068, color=u.BLUE)
    ax.text(-1.85, 1.25, r"$\vec{B}=kz\,\hat{x}$", color=u.BLUE, fontsize=11, fontweight="bold")

    u.save_fig(fig, "ch5-p5-04")


def fig_p5_05():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 2.9), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.35, 1.50)

    # (a) Uniform surface current K = I/(2 pi a)
    ax1.text(0, 1.32, r"$\mathrm{(a)\ Surface\ Current}\ K=\frac{I}{2\pi a}$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.05), 0.90, fc=u.METAL_LIGHT, ec=u.RED, lw=3.8, zorder=3))
    ax1.plot([0, 0.90 * np.cos(0.5)], [-0.05, -0.05 + 0.90 * np.sin(0.5)], color=u.DARK, lw=1.2, ls="--", zorder=4)
    ax1.text(0.45, 0.25, r"$a$", color=u.DARK, fontsize=11)
    for ang in np.linspace(0, 2 * np.pi, 10, endpoint=False):
        draw_dot_b(ax1, 0.90 * np.cos(ang), -0.05 + 0.90 * np.sin(ang), r=0.065, color=u.RED)
    ax1.text(0, -1.20, r"$I\ \mathrm{on\ rim}\ s=a$", color=u.RED_DARK, fontsize=9.8, ha="center")

    # (b) Volume current J(s) proportional to 1/s
    ax2.text(0, 1.32, r"$\mathrm{(b)\ Volume}\ J(s)\propto 1/s$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.05), 0.90, fc=u.BLUE_FILL, ec=u.DARK, lw=1.6, zorder=2))
    ax2.add_patch(Circle((0, -0.05), 0.50, fc="none", ec=u.RED, lw=1.5, ls="--", zorder=4))
    ax2.plot([0, 0.50], [-0.05, -0.05], color=u.RED, lw=1.3, zorder=5)
    ax2.text(0.25, 0.05, r"$s$", color=u.RED, fontsize=10.5, ha="center")
    ax2.plot([0, -0.64], [-0.05, -0.05 - 0.64], color=u.DARK, lw=1.2, zorder=5)
    ax2.text(-0.48, -0.25, r"$a$", color=u.DARK, fontsize=10.5)
    ax2.text(0, -1.20, r"$J(s)=\frac{I}{2\pi a s}\ (s<a)$", color=u.BLUE, fontsize=9.8, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-05")


def fig_p5_06():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.2, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) Rotating disk
    ax1.set_xlim(-1.5, 1.95)
    ax1.set_ylim(-1.3, 1.5)
    ax1.text(0.1, 1.32, r"$\mathrm{(a)\ Rotating\ Disk}\ (\sigma,\omega)$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    u.draw_ellipse_ring(ax1, 0, -0.1, 1.25, 0.55, color=u.BLUE, fill=u.BLUE_FILL, lw=1.8)
    u.arrow(ax1, (0, -0.1), (0, 1.05), color=u.SLATE, lw=1.3, mutation_scale=10)
    ax1.text(0.12, 0.95, r"$\vec{\omega}$", color=u.SLATE, fontsize=11)
    # Rotation arc
    ax1.add_patch(Arc((0, 0.62), 0.38, 0.16, angle=0, theta1=200, theta2=360, color=u.GREEN, lw=1.6))
    u.arrow(ax1, (0.17, 0.58), (0.20, 0.64), color=u.GREEN, lw=1.5, mutation_scale=9)
    # r vector and K vector on disk
    ax1.plot([0, 0.85], [-0.1, -0.22], color=u.DARK, lw=1.4)
    ax1.text(0.45, -0.05, r"$r$", color=u.DARK, fontsize=10.5)
    u.arrow(ax1, (0.85, -0.22), (0.98, 0.15), color=u.RED, lw=2.0, mutation_scale=11)
    ax1.text(1.06, 0.25, r"$\vec{K}=\sigma\omega r\hat{\phi}$", color=u.RED, fontsize=9.8)

    # (b) Spinning solid sphere
    ax2.set_xlim(-1.5, 1.65)
    ax2.set_ylim(-1.3, 1.5)
    ax2.text(0.05, 1.32, r"$\mathrm{(b)\ Spinning\ Sphere}\ (\rho,\omega)$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    ax2.add_patch(Circle((0, -0.05), 0.92, fc=u.AMBER_FILL, ec=u.DARK, lw=1.6, alpha=0.65, zorder=2))
    u.draw_ellipse_ring(ax2, 0, -0.05, 0.92, 0.25, color=u.SLATE, lw=1.0, ls="--", zorder=3)
    u.arrow(ax2, (0, -1.1), (0, 1.1), color=u.SLATE, lw=1.3, mutation_scale=10, zorder=4)
    ax2.text(0.10, 1.0, r"$\vec{\omega}$", color=u.SLATE, fontsize=11)

    # Point at angle theta = 42 deg
    th = np.radians(42)
    rx, ry = 0.72 * np.sin(th), -0.05 + 0.72 * np.cos(th)
    ax2.plot([0, rx], [-0.05, ry], color=u.DARK, lw=1.4, zorder=5)
    ax2.plot([0, rx], [ry, ry], color=u.GREEN, lw=1.3, ls="--", zorder=5)
    ax2.text(0.30, 0.08, r"$r$", color=u.DARK, fontsize=10)
    ax2.text(rx * 0.5, ry + 0.18, r"$r\sin\theta$", color=u.GREEN, fontsize=9.2, ha="center")
    u.angle_arc(ax2, (0, -0.05), 0.30, 48, 90, label=r"$\theta$", label_pos=(0.11, 0.33), color=u.DARK, fontsize=10)
    u.arrow(ax2, (rx, ry), (rx + 0.48, ry + 0.22), color=u.RED, lw=2.0, mutation_scale=11, zorder=6)
    ax2.text(rx + 0.45, ry + 0.30, r"$\vec{J}$", color=u.RED, fontsize=11, fontweight="bold")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-06")


def fig_p5_07():
    fig, ax = u.setup_ax(figsize=(5.4, 3.1), xlim=(-2.1, 2.3), ylim=(-1.4, 1.55))
    # Arbitrary confined volume V bounded by S
    t = np.linspace(0, 2 * np.pi, 200)
    vx = 1.45 * np.cos(t) + 0.18 * np.sin(2 * t)
    vy = 0.95 * np.sin(t) + 0.12 * np.cos(3 * t)
    ax.fill(vx, vy, color=u.BLUE_FILL, alpha=0.5, zorder=2)
    ax.plot(vx, vy, color=u.BLUE, lw=2.0, zorder=3)
    ax.text(-1.45, 1.05, r"$S=\partial V\ (\vec{J}=0)$", color=u.BLUE, fontsize=10.5)

    # Interior charges/currents
    u.charge_dot(ax, -0.55, -0.15, "+", r"$+$", offset=(-0.18, 0.12))
    u.charge_dot(ax, 0.60, 0.20, "-", r"$-$", offset=(0.14, 0.12))
    u.arrow(ax, (-0.38, -0.10), (0.42, 0.15), color=u.RED, lw=2.2, mutation_scale=12, zorder=5)
    ax.text(0.0, 0.22, r"$\vec{J}(\vec{r},t)$", color=u.RED, fontsize=11, ha="center")
    u.arrow(ax, (0.55, -0.45), (-0.45, -0.45), color=u.GREEN, lw=1.8, mutation_scale=11, zorder=5)
    ax.text(0.05, -0.70, r"$\int_V \vec{J}\,d\tau = \frac{d\vec{p}}{dt}$", color=u.GREEN, fontsize=11, ha="center")

    u.save_fig(fig, "ch5-p5-07")


def fig_p5_08():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.0, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-1.35, 1.50)

    # (a) Square loop apothem R
    ax1.text(0, 1.32, r"$\mathrm{(a)\ Square}\ (\theta=\pm\frac{\pi}{4})$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    R = 0.88
    ax1.plot([-R, R, R, -R, -R], [-R, -R, R, R, -R], color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax1, (-0.2, -R), (0.25, -R), color=u.RED, lw=2.3, mutation_scale=12, zorder=5)
    u.arrow(ax1, (R, -0.2), (R, 0.25), color=u.RED, lw=2.3, mutation_scale=12, zorder=5)
    ax1.plot(0, 0, "o", color=u.BLUE, ms=5, zorder=6)
    ax1.plot([0, R], [0, 0], ls="--", color=u.DARK, lw=1.2)
    ax1.plot([0, R], [0, R], color=u.GREEN, lw=1.3)
    ax1.plot([0, R], [0, -R], color=u.GREEN, lw=1.3)
    u.right_angle(ax1, (R, 0), -0.12, 0.12, color=u.DARK)
    ax1.text(0.45, 0.10, r"$R$", color=u.DARK, fontsize=10.5)
    u.angle_arc(ax1, (0, 0), 0.36, 0, 45, label=r"$\frac{\pi}{4}$", label_pos=(0.45, 0.25), color=u.GREEN, fontsize=9.5)
    ax1.text(0.18, -1.15, r"$I$", color=u.RED, fontsize=11, fontweight="bold")

    # (b) Regular n-gon (hexagon)
    ax2.text(0, 1.32, r"$\mathrm{(b)\ Regular\ }n\mathrm{-gon}\ (\theta=\pm\frac{\pi}{n})$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    n = 6
    angs = np.linspace(-np.pi / n, 2 * np.pi - np.pi / n, n + 1)
    R_vert = 0.95 / np.cos(np.pi / n)
    px = R_vert * np.cos(angs)
    py = R_vert * np.sin(angs)
    ax2.plot(px, py, color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax2, (px[1], py[1]), (0.5 * (px[1] + px[2]), 0.5 * (py[1] + py[2])), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax2.plot(0, 0, "o", color=u.BLUE, ms=5, zorder=6)
    ax2.plot([0, 0.95], [0, 0], ls="--", color=u.DARK, lw=1.2)
    ax2.plot([0, px[0]], [0, py[0]], color=u.GREEN, lw=1.3)
    ax2.plot([0, px[1]], [0, py[1]], color=u.GREEN, lw=1.3)
    ax2.text(0.55, -0.14, r"$R$", color=u.DARK, fontsize=10.5)
    u.angle_arc(ax2, (0, 0), 0.36, 0, 30, label=r"$\frac{\pi}{n}$", label_pos=(0.50, 0.16), color=u.GREEN, fontsize=9.5)
    ax2.text(0, -1.20, r"$I$", color=u.RED, fontsize=11, fontweight="bold")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-08")


def fig_p5_09():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) Concentric quarter-circular arcs inner a, outer b centered at P
    ax1.set_xlim(-0.4, 2.2)
    ax1.set_ylim(-0.4, 2.1)
    ax1.text(0.9, 1.92, r"$\mathrm{(a)\ Quarter\ Arcs}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    a, b = 0.78, 1.50
    th = np.linspace(0, np.pi / 2, 100)
    ax1.plot(a * np.cos(th), a * np.sin(th), color=u.RED_DARK, lw=2.3, zorder=4)
    ax1.plot(b * np.cos(th), b * np.sin(th), color=u.RED_DARK, lw=2.3, zorder=4)
    ax1.plot([a, b], [0, 0], color=u.RED_DARK, lw=2.3, zorder=4)
    ax1.plot([0, 0], [a, b], color=u.RED_DARK, lw=2.3, zorder=4)
    # Arrows: inner CCW, outer CW
    u.arrow(ax1, (a * np.cos(0.7), a * np.sin(0.7)), (a * np.cos(0.92), a * np.sin(0.92)), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax1, (b * np.cos(0.92), b * np.sin(0.92)), (b * np.cos(0.7), b * np.sin(0.7)), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax1.plot(0, 0, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax1.text(-0.18, -0.15, r"$P$", color=u.BLUE, fontsize=11.5, fontweight="bold")
    ax1.plot([0, a * np.cos(np.pi / 4)], [0, a * np.sin(np.pi / 4)], ls="--", color=u.DARK, lw=1.1)
    ax1.text(0.28, 0.42, r"$a$", color=u.DARK, fontsize=10.5)
    ax1.plot([0, b * np.cos(0.28)], [0, b * np.sin(0.28)], ls="--", color=u.SLATE, lw=1.1)
    ax1.text(0.95, 0.35, r"$b$", color=u.SLATE, fontsize=10.5)
    ax1.text(1.20, 1.15, r"$I$", color=u.RED, fontsize=11, fontweight="bold")

    # (b) Hairpin wire separation 2R + semicircle centered at P
    ax2.set_xlim(-1.8, 1.55)
    ax2.set_ylim(-1.25, 1.45)
    ax2.text(-0.1, 1.25, r"$\mathrm{(b)\ Hairpin\ Wire}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    R = 0.75
    th2 = np.linspace(-np.pi / 2, np.pi / 2, 120)
    ax2.plot([-1.55, 0], [R, R], color=u.RED_DARK, lw=2.3, zorder=4)
    ax2.plot([-1.55, 0], [-R, -R], color=u.RED_DARK, lw=2.3, zorder=4)
    ax2.plot(R * np.cos(th2), R * np.sin(th2), color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax2, (-1.0, R), (-0.4, R), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax2, (-0.4, -R), (-1.0, -R), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax2, (R * np.cos(0.25), R * np.sin(0.25)), (R * np.cos(-0.25), R * np.sin(-0.25)), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax2.plot(0, 0, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax2.text(-0.22, -0.05, r"$P$", color=u.BLUE, fontsize=11.5, fontweight="bold")
    ax2.plot([0, 0], [0, R], ls="--", color=u.DARK, lw=1.1)
    ax2.text(0.10, 0.36, r"$R$", color=u.DARK, fontsize=10.5)
    ax2.text(0.88, 0.45, r"$I$", color=u.RED, fontsize=11, fontweight="bold")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-09")


def fig_p5_10():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")
        ax.set_xlim(-1.45, 1.45)
        ax.set_ylim(-0.65, 2.1)

    # (a) Square loop near infinite wire
    ax1.text(0, 1.92, r"$\mathrm{(a)\ Square\ Loop}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax1.plot([-1.35, 1.35], [0, 0], color=u.BLUE, lw=2.5, zorder=3)
    u.arrow(ax1, (-0.4, 0), (0.5, 0), color=u.BLUE, lw=2.5, mutation_scale=12, zorder=4)
    ax1.text(1.10, -0.25, r"$I$", color=u.BLUE, fontsize=11, fontweight="bold")
    s, a = 0.55, 1.05
    ax1.plot([-a/2, a/2, a/2, -a/2, -a/2], [s, s, s+a, s+a, s], color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax1, (-0.15, s+a), (0.25, s+a), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax1, (0.15, s), (-0.25, s), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax1.text(0.68, s + a/2, r"$a$", color=u.DARK, fontsize=10.5)
    u.double_arrow(ax1, (-0.85, 0), (-0.85, s), color=u.GREEN, lw=1.2)
    ax1.text(-1.02, s/2, r"$s$", color=u.GREEN, fontsize=10.5, va="center")
    ax1.text(0.65, s+a-0.18, r"$I$", color=u.RED, fontsize=11, fontweight="bold")

    # (b) Equilateral triangle loop near infinite wire
    ax2.text(0, 1.92, r"$\mathrm{(b)\ Triangular\ Loop}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    ax2.plot([-1.35, 1.35], [0, 0], color=u.BLUE, lw=2.5, zorder=3)
    u.arrow(ax2, (-0.4, 0), (0.5, 0), color=u.BLUE, lw=2.5, mutation_scale=12, zorder=4)
    ax2.text(1.10, -0.25, r"$I$", color=u.BLUE, fontsize=11, fontweight="bold")
    tri_h = 0.5 * np.sqrt(3) * 1.25
    w = 1.25
    ax2.plot([-w/2, 0, w/2, -w/2], [s, s + tri_h, s, s], color=u.RED_DARK, lw=2.3, zorder=4)
    u.arrow(ax2, (0.20, s), (-0.20, s), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax2, (-w/4 - 0.08, s + tri_h/2 - 0.14), (-w/4 + 0.08, s + tri_h/2 + 0.14), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.double_arrow(ax2, (-0.95, 0), (-0.95, s), color=u.GREEN, lw=1.2)
    ax2.text(-1.12, s/2, r"$s$", color=u.GREEN, fontsize=10.5, va="center")
    ax2.text(0.45, s + tri_h*0.55, r"$a$", color=u.DARK, fontsize=10.5)
    ax2.text(0.0, s - 0.25, r"$a$", color=u.DARK, fontsize=10.5, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-10")


def fig_p5_11():
    fig, ax = u.setup_ax(figsize=(6.0, 3.0), xlim=(-2.4, 2.4), ylim=(-1.35, 1.45))
    # Horizontal solenoid from x=-1.4 to 1.4, half-height a=0.72
    a = 0.72
    ax.plot([-2.15, 2.15], [0, 0], ls="--", color=u.SLATE, lw=1.2, zorder=1)
    u.arrow(ax, (1.6, 0), (2.2, 0), color=u.SLATE, lw=1.3, mutation_scale=10)
    ax.text(2.22, 0, r"$z$", color=u.SLATE, fontsize=11, va="center")

    xs = np.linspace(-1.35, 1.35, 11)
    for xw in xs:
        draw_dot_b(ax, xw, a, r=0.068, color=u.RED)
        draw_x_b(ax, xw, -a, r=0.068, color=u.RED)
    # Highlight slice dz
    ax.add_patch(Rectangle((0.40, -a), 0.18, 2 * a, fc=u.AMBER_FILL, ec=u.AMBER, lw=1.2, alpha=0.6, zorder=2))
    ax.text(0.49, -a - 0.24, r"$dz$", color=u.AMBER, fontsize=10.5, ha="center")

    # Point P at x = -0.35 on axis
    Px = -0.35
    ax.plot(Px, 0, "o", color=u.BLUE, ms=5.5, zorder=6)
    ax.text(Px - 0.05, -0.22, r"$P$", color=u.BLUE, fontsize=11.5, fontweight="bold")
    # Radius a
    ax.plot([Px, Px], [0, a], color=u.DARK, lw=1.1, ls=":")
    ax.text(Px + 0.14, a * 0.56, r"$a$", color=u.DARK, fontsize=10.5)

    # Rays from P to ends (-1.35, a) and (+1.35, a)
    ax.plot([Px, -1.35], [0, a], color=u.GREEN, lw=1.5, zorder=4)
    ax.plot([Px, 1.35], [0, a], color=u.GREEN, lw=1.5, zorder=4)
    t1 = np.degrees(np.arctan2(a, -1.35 - Px))  # obtuse (~144 deg)
    t2 = np.degrees(np.arctan2(a, 1.35 - Px))   # acute (~23 deg)
    u.angle_arc(ax, (Px, 0), 0.36, 0, t1, label=r"$\theta_1$", label_pos=(Px - 0.55, 0.14), color=u.GREEN, fontsize=10.5)
    u.angle_arc(ax, (Px, 0), 0.62, 0, t2, label=r"$\theta_2$", label_pos=(Px + 0.72, 0.12), color=u.GREEN, fontsize=10.5)

    u.save_fig(fig, "ch5-p5-11")


def fig_p5_12():
    fig, ax = u.setup_ax(figsize=(5.0, 3.2), xlim=(-1.8, 1.85), ylim=(-1.4, 1.55))
    R = 1.08
    ax.add_patch(Circle((0, 0), R, fc=u.BLUE_FILL, ec=u.DARK, lw=1.6, alpha=0.45, zorder=2))
    u.arrow(ax, (0, -1.25), (0, 1.35), color=u.SLATE, lw=1.2, mutation_scale=10, zorder=3)
    ax.text(0.10, 1.28, r"$\vec{\omega}=\omega\hat{z}$", color=u.SLATE, fontsize=10.5)

    # Highlight ring band around theta = 48 deg
    th = np.radians(48)
    s_ring = R * np.sin(th)
    z_ring = R * np.cos(th)
    u.draw_ellipse_ring(ax, 0, z_ring, s_ring, 0.16, color=u.RED, fill=u.RED_FILL, lw=2.0, zorder=4, alpha=0.8)
    ax.plot([0, s_ring], [0, z_ring], color=u.DARK, lw=1.4, zorder=5)
    ax.text(0.45, 0.18, r"$R$", color=u.DARK, fontsize=10.5)
    u.angle_arc(ax, (0, 0), 0.34, 42, 90, label=r"$\theta$", label_pos=(0.14, 0.38), color=u.DARK, fontsize=10.5)
    ax.plot([0, s_ring], [z_ring, z_ring], ls="--", color=u.GREEN, lw=1.2, zorder=5)
    ax.text(s_ring * 0.5, z_ring + 0.22, r"$R\sin\theta$", color=u.GREEN, fontsize=9.8, ha="center")
    ax.text(s_ring + 0.12, z_ring - 0.05, r"$dI=K R\,d\theta$", color=u.RED_DARK, fontsize=9.8)
    u.arrow(ax, (0, -0.15), (0, 0.25), color=u.BLUE, lw=2.4, mutation_scale=12, zorder=6)
    ax.text(-0.55, -0.15, r"$\vec{B}(0)$", color=u.BLUE, fontsize=11, fontweight="bold")

    u.save_fig(fig, "ch5-p5-12")


def fig_p5_13():
    fig, ax = u.setup_ax(figsize=(5.6, 2.8), xlim=(-2.2, 2.2), ylim=(-1.35, 1.35))
    d = 0.65
    for y_wire, lbl in [(d, r"$\lambda,\ v$"), (-d, r"$\lambda,\ v$")]:
        ax.plot([-1.95, 1.95], [y_wire, y_wire], color=u.RED_DARK, lw=2.6, zorder=4)
        u.arrow(ax, (-0.4, y_wire), (0.5, y_wire), color=u.RED, lw=2.4, mutation_scale=12, zorder=5)
        ax.text(1.25, y_wire + (0.20 if y_wire > 0 else -0.28), lbl, color=u.RED_DARK, fontsize=10.5, ha="center")
    # Separation d
    u.double_arrow(ax, (-1.6, -d), (-1.6, d), color=u.DARK, lw=1.2)
    ax.text(-1.76, 0, r"$d$", color=u.DARK, fontsize=11, ha="right", va="center")
    # Electric repulsion outward vs magnetic attraction inward
    u.arrow(ax, (0.0, d), (0.0, d + 0.45), color=u.AMBER, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.14, d + 0.30, r"$f_e$", color=u.AMBER, fontsize=11, fontweight="bold")
    u.arrow(ax, (-0.25, d), (-0.25, d - 0.40), color=u.BLUE, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(-0.55, d - 0.30, r"$f_m$", color=u.BLUE, fontsize=11, fontweight="bold")

    u.arrow(ax, (0.0, -d), (0.0, -d - 0.45), color=u.AMBER, lw=2.0, mutation_scale=11, zorder=5)
    u.arrow(ax, (-0.25, -d), (-0.25, -d + 0.40), color=u.BLUE, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.85, 0.0, r"$f_m=f_e \Rightarrow v = c$", color=u.DARK, fontsize=10, ha="center")

    u.save_fig(fig, "ch5-p5-13")


def fig_p5_14():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    s_in = np.linspace(0, 1.0, 80)
    s_out = np.linspace(1.0, 2.8, 120)

    # (a) Surface current on s=a
    ax1.plot(s_in, np.zeros_like(s_in), color=u.BLUE, lw=2.3)
    ax1.plot([1.0, 1.0], [0.0, 1.0], ls=":", color=u.BLUE, lw=1.4)
    ax1.plot(s_out, 1.0 / s_out, color=u.BLUE, lw=2.3)
    ax1.set_title(r"$\mathrm{(a)\ Surface\ Current\ }(s=a)$", fontsize=10, fontweight="bold", color=u.DARK)
    ax1.set_xlabel(r"$s/a$", fontsize=10)
    ax1.set_ylabel(r"$B / (\mu_0 I / 2\pi a)$", fontsize=9.5)
    ax1.set_xlim(0, 2.8)
    ax1.set_ylim(-0.08, 1.2)
    ax1.set_xticks([0, 1, 2])
    ax1.set_xticklabels(["0", "1", "2"])
    ax1.grid(alpha=0.25)

    # (b) Volume current J = k s
    ax2.plot(s_in, s_in**2, color=u.RED, lw=2.3)
    ax2.plot(s_out, 1.0 / s_out, color=u.RED, lw=2.3)
    ax2.axvline(1.0, ls="--", color=u.SLATE, lw=1.0)
    ax2.text(0.55, 0.55, r"$\propto s^2$", color=u.RED, fontsize=10.5)
    ax2.text(1.75, 0.72, r"$\propto 1/s$", color=u.RED, fontsize=10.5)
    ax2.set_title(r"$\mathrm{(b)\ Volume\ Current}\ J\propto s$", fontsize=10, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$s/a$", fontsize=10)
    ax2.set_xlim(0, 2.8)
    ax2.set_ylim(-0.08, 1.2)
    ax2.set_xticks([0, 1, 2])
    ax2.set_xticklabels(["0", "1", "2"])
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.5)
    u.save_fig(fig, "ch5-p5-14")


def fig_p5_15():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    # Left: Thick slab with Amperian rectangle
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.8, 1.8)
    ax1.set_ylim(-1.45, 1.55)
    ax1.text(0, 1.42, r"$\mathrm{Thick\ Slab}\ (-a \leq z \leq a)$", fontsize=10,
             fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Rectangle((-1.55, -0.65), 3.1, 1.30, fc=u.AMBER_FILL, ec=u.AMBER, lw=1.4, alpha=0.65, zorder=2))
    ax1.plot([-1.55, 1.55], [0, 0], ls="--", color=u.SLATE, lw=1.0, zorder=3)
    ax1.text(1.48, 0.72, r"$+a$", color=u.DARK, fontsize=9.5, ha="right")
    ax1.text(1.48, -0.85, r"$-a$", color=u.DARK, fontsize=9.5, ha="right")
    for xj in [-0.9, 0.0, 0.9]:
        draw_dot_b(ax1, xj, 0.30, r=0.06, color=u.RED)
        draw_dot_b(ax1, xj, -0.30, r=0.06, color=u.RED)
    ax1.text(-1.35, 0.42, r"$\vec{J}=J\hat{x}$", color=u.RED, fontsize=10)
    # Amperian rectangle from z=0 to z=0.86
    ax1.add_patch(Rectangle((-0.65, 0.0), 1.30, 0.86, fc="none", ec=u.BLUE, lw=2.0, ls="--", zorder=5))
    u.arrow(ax1, (0.25, 0.86), (-0.25, 0.86), color=u.BLUE, lw=2.0, mutation_scale=11, zorder=6)
    ax1.text(0.0, 1.00, r"$l$", color=u.BLUE, fontsize=10, ha="center")

    # Right: B_y(z) profile
    z = np.linspace(-2.2, 2.2, 300)
    by = np.where(z < -1, 1.0, np.where(z > 1, -1.0, -z))
    ax2.plot(z, by, color=u.BLUE, lw=2.3)
    ax2.axhline(0, color=u.SLATE, lw=0.8)
    ax2.axvline(-1, ls=":", color=u.SLATE, lw=1.0)
    ax2.axvline(1, ls=":", color=u.SLATE, lw=1.0)
    ax2.set_title(r"$B_y(z) / (\mu_0 J a)$", fontsize=10, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$z/a$", fontsize=10)
    ax2.set_xticks([-2, -1, 0, 1, 2])
    ax2.set_yticks([-1, 0, 1])
    ax2.set_ylim(-1.3, 1.3)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-15")


def fig_p5_16():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 2.8), dpi=160)
    ax1.set_aspect("equal")
    ax1.axis("off")
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.35, 1.45)
    ax1.text(0, 1.28, r"$\mathrm{Coaxial\ Solenoids}\ (a, b)$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax1.add_patch(Circle((0, -0.05), 1.05, fc=u.BLUE_FILL, ec=u.BLUE, lw=2.2, alpha=0.45, zorder=2))
    ax1.add_patch(Circle((0, -0.05), 0.56, fc=u.RED_FILL, ec=u.RED, lw=2.2, alpha=0.65, zorder=3))
    ax1.plot([0, 0.56], [-0.05, -0.05], color=u.DARK, lw=1.3, zorder=5)
    ax1.text(0.28, 0.04, r"$a$", color=u.DARK, fontsize=10)
    ax1.plot([0, 0.0], [-0.05, -1.10], color=u.DARK, lw=1.3, zorder=5)
    ax1.text(0.10, -0.78, r"$b$", color=u.DARK, fontsize=10)
    ax1.text(0, 0.72, r"$n_2, I$", color=u.BLUE, fontsize=9.8, ha="center")
    ax1.text(0, -0.36, r"$n_1, I$", color=u.RED_DARK, fontsize=9.5, ha="center")

    # Right: Step profile for example n2 = 2, n1 = 1 -> B/(mu0 I) = +1 (s<a), +2 (a<s<b), 0 (s>b)
    s = np.array([0, 1.0, 1.0, 1.9, 1.9, 2.8])
    bz = np.array([1.0, 1.0, 2.0, 2.0, 0.0, 0.0])
    ax2.plot(s, bz, color=u.GREEN, lw=2.4)
    ax2.set_title(r"$B_z(s)\ \mathrm{(e.g.}\ n_2 > n_1\mathrm{)}$", fontsize=10, fontweight="bold", color=u.DARK)
    ax2.set_xlabel(r"$s$", fontsize=10)
    ax2.set_ylabel(r"$B_z / (\mu_0 I)$", fontsize=9.5)
    ax2.set_xticks([0, 1.0, 1.9])
    ax2.set_xticklabels([r"$0$", r"$a$", r"$b$"])
    ax2.set_yticks([0, 1, 2])
    ax2.set_yticklabels([r"$0$", r"$n_2-n_1$", r"$n_2$"])
    ax2.set_ylim(-0.25, 2.45)
    ax2.grid(alpha=0.25)

    plt.tight_layout(pad=0.4)
    u.save_fig(fig, "ch5-p5-16")


def fig_p5_17():
    fig, ax = u.setup_ax(figsize=(5.8, 3.1), xlim=(-2.2, 2.3), ylim=(-1.45, 1.55))
    # Upper +sigma plate moving right at v -> K+ = +sigma v x_hat
    ax.add_patch(Rectangle((-1.8, 0.55), 3.6, 0.16, fc=u.RED_FILL, ec=u.RED, lw=1.4, zorder=3))
    ax.add_patch(Rectangle((-1.8, -0.71), 3.6, 0.16, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4, zorder=3))
    u.arrow(ax, (-0.3, 0.88), (0.55, 0.88), color=u.RED, lw=2.0, mutation_scale=11)
    ax.text(0.0, 1.05, r"$+\sigma,\ \vec{v}\ (\vec{K}_+ = +\sigma v\hat{x})$", color=u.RED_DARK, fontsize=10, ha="center")
    ax.text(0.0, -1.00, r"$-\sigma,\ \vec{v}\ (\vec{K}_- = -\sigma v\hat{x})$", color=u.BLUE, fontsize=10, ha="center")

    # Between plates: B into page (x), plus f_e down vs f_m up
    for bx in [-1.2, -0.4, 0.4, 1.2]:
        draw_x_b(ax, bx, 0.0, r=0.075, color=u.GREEN)
    ax.text(1.88, 0.0, r"$\vec{B}=\mu_0\sigma v\hat{y}$", color=u.GREEN, fontsize=10, ha="left", va="center")
    ax.text(-1.55, 1.22, r"$\vec{B}=\vec{0}$", color=u.SLATE, fontsize=10)
    ax.text(-1.55, -1.30, r"$\vec{B}=\vec{0}$", color=u.SLATE, fontsize=10)

    # Forces on upper plate
    u.arrow(ax, (1.4, 0.71), (1.4, 1.28), color=u.PURPLE, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(1.52, 1.15, r"$\vec{f}_m$", color=u.PURPLE, fontsize=11, fontweight="bold")
    u.arrow(ax, (1.1, 0.55), (1.1, 0.05), color=u.AMBER, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.75, 0.28, r"$\vec{f}_e$", color=u.AMBER, fontsize=11, fontweight="bold")

    u.save_fig(fig, "ch5-p5-17")


def fig_p5_18():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.6, 3.0), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # Left: Arbitrary cross-section infinite solenoid with +/- z' symmetric pair
    ax1.set_xlim(-1.9, 1.9)
    ax1.set_ylim(-1.4, 1.55)
    ax1.text(0, 1.36, r"$\mathrm{Arbitrary\ Cross\ Section}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    # Oblique kidney cross-section rings at z' and -z'
    t = np.linspace(0, 2 * np.pi, 160)
    rx = 0.85 * np.cos(t) + 0.15 * np.sin(2 * t)
    ry_top = 0.72 + 0.25 * np.sin(t)
    ry_bot = -0.72 + 0.25 * np.sin(t)
    ax1.fill(rx, ry_top, color=u.BLUE_FILL, alpha=0.45)
    ax1.plot(rx, ry_top, color=u.RED, lw=1.8)
    ax1.fill(rx, ry_bot, color=u.BLUE_FILL, alpha=0.45)
    ax1.plot(rx, ry_bot, color=u.RED, lw=1.8)
    ax1.plot([-0.85, -0.85], [-0.72, 0.72], ls=":", color=u.SLATE, lw=1.1)
    ax1.plot([0.85, 0.85], [-0.72, 0.72], ls=":", color=u.SLATE, lw=1.1)
    # Field point in z=0 plane
    P = (1.35, 0.0)
    ax1.plot(*P, "o", color=u.BLUE, ms=5, zorder=6)
    ax1.text(1.48, 0.0, r"$P$", color=u.BLUE, fontsize=11, va="center")
    # Paired points +z' and -z'
    S1 = (0.35, 0.72 + 0.25 * np.sin(1.0))
    S2 = (0.35, -0.72 + 0.25 * np.sin(1.0))
    ax1.plot(*S1, "o", color=u.RED, ms=4)
    ax1.plot(*S2, "o", color=u.RED, ms=4)
    u.arrow(ax1, S1, P, color=u.GREEN, lw=1.3, mutation_scale=9)
    u.arrow(ax1, S2, P, color=u.GREEN, lw=1.3, mutation_scale=9)
    ax1.text(0.45, 1.06, r"$+z'$", color=u.RED_DARK, fontsize=10)
    ax1.text(0.45, -1.12, r"$-z'$", color=u.RED_DARK, fontsize=10)
    ax1.text(0, 0.0, r"$\vec{B}=\mu_0 nI\hat{z}$", color=u.BLUE, fontsize=10, ha="center")

    # Right: Large toroid local segment
    ax2.set_xlim(-1.6, 1.6)
    ax2.set_ylim(-1.4, 1.55)
    ax2.text(0, 1.36, r"$\mathrm{Large\ Toroid\ Limit}\ (n=\frac{N}{2\pi s})$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    # Large arc segment
    for R_arc, ls_w, c_w in [(0.75, "-", u.RED), (1.20, "-", u.RED), (0.975, "--", u.GREEN)]:
        th = np.linspace(0.18 * np.pi, 0.82 * np.pi, 100)
        ax2.plot(R_arc * np.cos(th), -0.65 + R_arc * np.sin(th), color=c_w, lw=1.8 if c_w == u.RED else 1.6, ls=ls_w)
    ax2.text(0, 0.80, r"$s \gg \mathrm{width}$", color=u.DARK, fontsize=10, ha="center")
    u.arrow(ax2, (0.3, -0.65 + 0.975 * 0.95), (-0.3, -0.65 + 0.975 * 0.95), color=u.GREEN, lw=1.8, mutation_scale=11)
    ax2.text(0, -0.35, r"$B=\frac{\mu_0 N I}{2\pi s}\approx\mu_0 n I$", color=u.GREEN, fontsize=10, ha="center")

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch5-p5-18")


def fig_p5_19():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.9, 1.9), ylim=(-1.45, 1.65))
    # Shared loop C in horizontal plane
    th = np.linspace(0, 2 * np.pi, 200)
    cx = 1.15 * np.cos(th)
    cy = 0.35 * np.sin(th)
    ax.plot(cx, cy, color=u.DARK, lw=2.3, zorder=5)
    u.arrow(ax, (cx[160], cy[160]), (cx[168], cy[168]), color=u.DARK, lw=2.2, mutation_scale=11, zorder=6)
    ax.text(1.30, -0.05, r"$\mathcal{C}$", color=u.DARK, fontsize=12, fontweight="bold")

    # Upper dome S1 (flat or gently curved) and lower balloon S2
    th_top = np.linspace(0, np.pi, 120)
    ax.fill(1.15 * np.cos(th_top), 0.72 * np.sin(th_top), color=u.BLUE_FILL, alpha=0.5, zorder=2)
    ax.plot(1.15 * np.cos(th_top), 0.72 * np.sin(th_top), color=u.BLUE, lw=1.7, zorder=3)
    ax.text(-0.92, 0.62, r"$S_1$", color=u.BLUE, fontsize=11.5, fontweight="bold")

    ax.fill(1.15 * np.cos(th_top), -1.15 * np.sin(th_top), color=u.GREEN_FILL, alpha=0.45, zorder=1)
    ax.plot(1.15 * np.cos(th_top), -1.15 * np.sin(th_top), color=u.GREEN, lw=1.7, zorder=3)
    ax.text(-1.22, -0.82, r"$S_2$", color=u.GREEN, fontsize=11.5, fontweight="bold")

    # Steady current piercing both surfaces
    for xj in [-0.25, 0.25]:
        u.arrow(ax, (xj, -1.35), (xj, 1.25), color=u.RED, lw=2.0, mutation_scale=11, zorder=4)
    ax.text(0.45, 1.05, r"$\vec{J}\ (\nabla\cdot\vec{J}=0)$", color=u.RED, fontsize=10.5)
    ax.text(0, 1.42, r"$\int_{S_1}\vec{J}\cdot d\vec{a} = \int_{S_2}\vec{J}\cdot d\vec{a}$", color=u.DARK, fontsize=10.5, ha="center")

    u.save_fig(fig, "ch5-p5-19")


def fig_p5_20():
    fig, ax = u.setup_ax(figsize=(6.0, 2.7), xlim=(-2.3, 2.3), ylim=(-1.15, 1.25))
    # Copper wire cylinder
    ax.add_patch(Rectangle((-2.0, -0.45), 4.0, 0.90, fc=u.AMBER_FILL, ec=u.SLATE, lw=1.5, alpha=0.7, zorder=2))
    u.double_arrow(ax, (-2.12, -0.45), (-2.12, 0.45), color=u.DARK, lw=1.1)
    ax.text(-2.20, 0.0, r"$1\,\mathrm{mm}$", color=u.DARK, fontsize=9.5, ha="right", va="center")

    # Slow electron drift left
    for ex, ey in [(-1.2, -0.15), (-0.2, 0.15), (0.8, -0.18)]:
        ax.add_patch(Circle((ex, ey), 0.10, fc=u.BLUE_FILL, ec=u.BLUE, lw=1.3, zorder=5))
        ax.text(ex, ey, r"$-$", color=u.BLUE, fontsize=10, ha="center", va="center", zorder=6)
        u.arrow(ax, (ex - 0.12, ey), (ex - 0.45, ey), color=u.BLUE, lw=1.5, mutation_scale=9, zorder=5)
    ax.text(-0.5, -0.78, r"$\mathrm{Drift:}\ v_d \approx 9.4\times 10^{-5}\ \mathrm{m/s}$", color=u.BLUE, fontsize=9.8, ha="center")

    # Fast EM signal right
    xs = np.linspace(-1.7, 1.7, 150)
    ys = 0.80 + 0.12 * np.sin(9 * xs)
    ax.plot(xs, ys, color=u.RED, lw=1.8, zorder=4)
    u.arrow(ax, (1.5, 0.80), (1.95, 0.80), color=u.RED, lw=2.0, mutation_scale=11, zorder=5)
    ax.text(0.0, 1.05, r"$\mathrm{EM\ Signal\ Wave}\ (\sim c)$", color=u.RED, fontsize=10.2, fontweight="bold", ha="center")

    u.save_fig(fig, "ch5-p5-20")


if __name__ == "__main__":
    funcs = [
        fig_p5_01, fig_p5_02, fig_p5_03, fig_p5_04, fig_p5_05,
        fig_p5_06, fig_p5_07, fig_p5_08, fig_p5_09, fig_p5_10,
        fig_p5_11, fig_p5_12, fig_p5_13, fig_p5_14, fig_p5_15,
        fig_p5_16, fig_p5_17, fig_p5_18, fig_p5_19, fig_p5_20,
    ]
    names = [f"ch5-p5-{i:02d}" for i in range(1, 21)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names[:12], "sheet_ch5_sec1_2", ncols=3)
    u.make_contact_sheet(names[12:], "sheet_ch5_sec3", ncols=3)
    print("Generated Chapter 5 problems 5.1 - 5.20.")
