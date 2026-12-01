"""Generate Chapter 1 problems 1.54 - 1.64 diagrams (Review Problems)."""
import sys
from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, FancyBboxPatch, Polygon, Rectangle, Arc, Wedge

sys.path.insert(0, str(Path(__file__).parent))
import ed_diag_utils as u

u.OUT_PNG = Path(r"C:\Users\vishw\.gemini\antigravity-cli\brain\ad1c2a62-4472-4c89-9bd7-7c99c96c9b68\scratch\diag_preview")
u.OUT_PNG.mkdir(parents=True, exist_ok=True)


def fig_p1_54():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.2, 1.9), ylim=(-0.95, 1.75))
    # First octant of sphere radius R
    ax.plot([0, 0], [0, 1.55], color=u.SLATE, lw=1.1)
    ax.plot([0, 1.55], [0, 0], color=u.SLATE, lw=1.1)
    ax.plot([0, -1.05], [0, -0.75], color=u.SLATE, lw=1.1)
    ax.text(-0.14, 1.50, r"$z$", color=u.SLATE, fontsize=10.5)
    ax.text(1.60, 0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")
    ax.text(-1.18, -0.82, r"$x$", color=u.SLATE, fontsize=10.5)

    px = (-0.75, -0.53)
    py = (1.15, 0.0)
    pz = (0.0, 1.25)
    ax.plot([0, px[0]], [0, px[1]], color=u.BLUE, lw=2.0)
    ax.plot([0, py[0]], [0, py[1]], color=u.BLUE, lw=2.0)
    ax.plot([0, pz[0]], [0, pz[1]], color=u.BLUE, lw=2.0)
    t = np.linspace(0, 1, 50)
    ax.plot((1 - t) * px[0] + t * py[0] + 0.16 * np.sin(np.pi * t),
            (1 - t) * px[1] + t * py[1] - 0.16 * np.sin(np.pi * t), color=u.BLUE, lw=2.0)
    th = np.linspace(0, np.pi / 2, 50)
    ax.plot(1.15 * np.cos(th), 1.25 * np.sin(th), color=u.BLUE, lw=2.0)
    ax.plot((1 - t) * px[0] + 0 - 0.18 * np.sin(np.pi * t),
            (1 - t) * px[1] + t * pz[1] + 0.18 * np.sin(np.pi * t), color=u.BLUE, lw=2.0)
    ax.text(0.55, 0.65, r"$r=R$", color=u.RED, fontsize=10.5)
    ax.text(0.65, 1.56, r"$\mathrm{Spherical\ Octant}\ (4\ \mathrm{faces})$", color=u.DARK, fontsize=9.8, ha="center")
    u.save_fig(fig, "ch1-p1-54")


def fig_p1_55():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.7, 1.7), ylim=(-1.35, 1.55))
    u.arrow(ax, (-1.45, 0), (1.5, 0), color=u.SLATE, lw=1.0, mutation_scale=9)
    u.arrow(ax, (0, -1.2), (0, 1.4), color=u.SLATE, lw=1.0, mutation_scale=9)
    ax.text(1.55, 0, r"$x$", color=u.SLATE, fontsize=10.5, va="center")
    ax.text(-0.15, 1.38, r"$y$", color=u.SLATE, fontsize=10.5)
    R = 0.92
    ax.add_patch(Circle((0, 0), R, fc=u.BLUE_FILL, ec=u.RED_DARK, lw=2.2, alpha=0.5))
    u.arrow(ax, (0.2, R), (-0.25, R), color=u.RED, lw=2.2, mutation_scale=11)
    u.arrow(ax, (-0.2, -R), (0.25, -R), color=u.RED, lw=2.2, mutation_scale=11)
    ax.text(0.68, 0.68, r"$R$", color=u.DARK, fontsize=10.5)
    ax.text(0, -1.20, r"$\mathrm{CCW\ circle,\ } d\vec{a}=dx\,dy\,\hat{z}$", color=u.BLUE, fontsize=9.8, ha="center")
    u.save_fig(fig, "ch1-p1-55")


def fig_p1_56():
    fig, ax = u.setup_ax(figsize=(5.2, 3.1), xlim=(-0.6, 2.0), ylim=(-0.55, 1.85))
    u.arrow(ax, (-0.3, 0), (1.75, 0), color=u.SLATE, lw=1.1, mutation_scale=10)
    u.arrow(ax, (0, -0.3), (0, 1.65), color=u.SLATE, lw=1.1, mutation_scale=10)
    ax.text(1.80, 0, r"$y$", color=u.SLATE, fontsize=11, va="center")
    ax.text(-0.18, 1.60, r"$z$", color=u.SLATE, fontsize=11)
    tri = Polygon([(0, 0), (0.85, 0), (0, 1.35)], fc=u.GREEN_FILL, ec=u.RED_DARK, lw=2.2, alpha=0.55, zorder=3)
    ax.add_patch(tri)
    u.arrow(ax, (0.25, 0), (0.62, 0), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    u.arrow(ax, (0.50, 0.56), (0.25, 0.96), color=u.RED, lw=2.2, mutation_scale=11, zorder=5)
    ax.text(0.88, -0.22, r"$(0,1,0)$", color=u.DARK, fontsize=9.8, ha="center")
    ax.text(-0.12, 1.35, r"$(0,0,2)$", color=u.DARK, fontsize=9.8, ha="right")
    ax.text(0.32, 0.38, r"$+\hat{x}$", color=u.GREEN, fontsize=10.5)
    u.save_fig(fig, "ch1-p1-56")


def fig_p1_57():
    fig, ax = u.setup_ax(figsize=(5.3, 3.2), xlim=(-1.2, 1.9), ylim=(-0.95, 1.75))
    ax.plot([0, 0], [0, 1.55], color=u.SLATE, lw=1.0)
    ax.plot([0, 1.55], [0, 0], color=u.SLATE, lw=1.0)
    ax.plot([0, -1.05], [0, -0.75], color=u.SLATE, lw=1.0)
    p1 = (-0.65, -0.45)  # (1,0,0)
    p2 = (0.95, 0.0)    # (0,1,0)
    p3 = (0.95, 1.25)   # (0,1,2)
    u.arrow(ax, (0, 0), p1, color=u.RED, lw=2.1, mutation_scale=10)
    t = np.linspace(0, 1, 40)
    ax.plot((1-t)*p1[0] + t*p2[0] + 0.14*np.sin(np.pi*t), (1-t)*p1[1] + t*p2[1] - 0.14*np.sin(np.pi*t), color=u.RED, lw=2.1)
    u.arrow(ax, p2, p3, color=u.RED, lw=2.1, mutation_scale=10)
    u.arrow(ax, p3, (0, 0), color=u.RED, lw=2.1, mutation_scale=10)
    ax.text(-0.75, -0.62, r"$(1,0,0)$", fontsize=9.2, color=u.DARK)
    ax.text(1.05, -0.15, r"$(0,1,0)$", fontsize=9.2, color=u.DARK)
    ax.text(1.05, 1.28, r"$(0,1,2)$", fontsize=9.2, color=u.DARK)
    u.save_fig(fig, "ch1-p1-57")


def fig_p1_58():
    fig, ax = u.setup_ax(figsize=(5.4, 3.2), xlim=(-1.3, 2.2), ylim=(-1.0, 1.95))
    ax.plot([0, 0], [0, 1.65], color=u.SLATE, lw=1.1)
    ax.plot([0, 1.85], [0, 0], color=u.SLATE, lw=1.1)
    ax.plot([0, -0.95], [0, -0.70], color=u.SLATE, lw=1.1)
    ax.text(-0.14, 1.60, r"$z$", color=u.SLATE, fontsize=10.5)
    ax.text(1.90, 0, r"$y$", color=u.SLATE, fontsize=10.5, va="center")
    ax.text(-1.10, -0.78, r"$x$", color=u.SLATE, fontsize=10.5)

    p1 = (-0.60, -0.45)  # (a,0,0)
    p2 = (1.35, 0.0)    # (0,2a,0)
    p3 = (0.0, 0.95)    # (0,0,a)
    ax.add_patch(Polygon([p1, p2, p3], fc=u.BLUE_FILL, ec=u.RED_DARK, lw=2.0, alpha=0.55, zorder=3))
    ax.add_patch(Polygon([(0,0), p2, p3], fc=u.GREEN_FILL, ec=u.GREEN, lw=1.3, ls="--", alpha=0.45, zorder=2))
    ax.text(p1[0] - 0.10, p1[1] - 0.18, r"$(a,0,0)$", fontsize=9.2, color=u.DARK)
    ax.text(p2[0] + 0.06, p2[1] - 0.20, r"$(0,2a,0)$", fontsize=9.2, color=u.DARK)
    ax.text(-0.12, p3[1] + 0.08, r"$(0,0,a)$", fontsize=9.2, color=u.DARK, ha="right")
    ax.text(0.55, 0.55, r"$\mathrm{proj}_{yz}=a^2$", color=u.GREEN, fontsize=9.5)
    u.save_fig(fig, "ch1-p1-58")


def fig_p1_59():
    fig, ax = u.setup_ax(figsize=(5.2, 3.2), xlim=(-1.6, 1.7), ylim=(-0.65, 1.75))
    th = np.radians(30)
    R = 1.25
    ax.plot([0, 0], [-0.25, 1.55], ls=":", color=u.SLATE, lw=1.1)
    # Ice-cream cone
    ax.plot([0, R * np.sin(th)], [0, R * np.cos(th)], color=u.AMBER, lw=2.0)
    ax.plot([0, -R * np.sin(th)], [0, R * np.cos(th)], color=u.AMBER, lw=2.0)
    arc_t = np.linspace(np.pi / 2 - th, np.pi / 2 + th, 80)
    ax.fill(np.concatenate([[0], R * np.cos(arc_t), [0]]), np.concatenate([[0], R * np.sin(arc_t), [0]]),
            color=u.BLUE_FILL, alpha=0.45, zorder=1)
    ax.plot(R * np.cos(arc_t), R * np.sin(arc_t), color=u.BLUE, lw=2.2, zorder=3)
    u.draw_ellipse_ring(ax, 0, R * np.cos(th), R * np.sin(th), 0.13, color=u.SLATE, lw=1.1, ls="--")
    u.angle_arc(ax, (0, 0), 0.45, 60, 90, label=r"$30^\circ$", label_pos=(0.20, 0.66), color=u.DARK, fontsize=9.8)
    u.arrow(ax, (0.25, 1.22), (0.38, 1.55), color=u.BLUE, lw=1.8, mutation_scale=10)
    ax.text(0.45, 1.52, r"$\hat{r}$", color=u.BLUE, fontsize=10.5)
    u.arrow(ax, (0.42, 0.72), (0.72, 0.54), color=u.AMBER, lw=1.8, mutation_scale=10)
    ax.text(0.78, 0.50, r"$\hat{\theta}$", color=u.AMBER, fontsize=10.5)
    ax.text(0, -0.45, r"$r=R,\ \theta=\pi/6$", color=u.DARK, fontsize=10, ha="center")
    u.save_fig(fig, "ch1-p1-59")


def fig_p1_60():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.2, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Second-Derivative\ Identities\ from\ Integral\ Theorems}$",
            fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-3.0, 0.12), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4))
    ax.text(0, 0.48, r"$\mathrm{(a)}\ \oint(\nabla T)\cdot d\mathbf{l}=0 \Rightarrow \int(\nabla\times\nabla T)\cdot d\mathbf{a}=0 \Rightarrow \nabla\times(\nabla T)=\mathbf{0}$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-3.0, -0.88), 6.0, 0.72, boxstyle="round,pad=0.05,rounding_size=0.10", fc=u.GREEN_FILL, ec=u.GREEN, lw=1.4))
    ax.text(0, -0.52, r"$\mathrm{(b)}\ \oint(\nabla\times\mathbf{v})\cdot d\mathbf{a}=0 \Rightarrow \int\nabla\cdot(\nabla\times\mathbf{v})\,d\tau=0 \Rightarrow \nabla\cdot(\nabla\times\mathbf{v})=0$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    u.save_fig(fig, "ch1-p1-60")


def fig_p1_61():
    fig, ax = u.setup_ax(figsize=(6.4, 2.8), xlim=(-3.2, 3.2), ylim=(-1.3, 1.4))
    ax.text(0, 1.18, r"$\mathrm{Constant-Vector\ and\ Green's\ Integral\ Corollaries}$", fontsize=10, fontweight="bold", color=u.DARK, ha="center")
    ax.add_patch(FancyBboxPatch((-2.95, 0.25), 5.9, 0.65, boxstyle="round,pad=0.04,rounding_size=0.10", fc=u.AMBER_FILL, ec=u.AMBER, lw=1.4))
    ax.text(0, 0.58, r"$\mathbf{v}=\mathbf{c}T\ \Rightarrow\ \int_{\mathcal{V}}\nabla T\,d\tau=\oint_{\mathcal{S}} T\,d\mathbf{a};\quad \int_{\mathcal{S}}\nabla T\times d\mathbf{a}=-\oint_{\mathcal{P}}T\,d\mathbf{l}$",
            ha="center", va="center", fontsize=9.0, color=u.DARK)
    ax.add_patch(FancyBboxPatch((-2.95, -0.95), 5.9, 0.90, boxstyle="round,pad=0.04,rounding_size=0.10", fc=u.BLUE_FILL, ec=u.BLUE, lw=1.4))
    ax.text(0, -0.32, r"$\mathbf{v}=T\nabla U\ \Rightarrow\ \mathrm{Green's\ I:\ }\int(T\nabla^2 U+\nabla T\cdot\nabla U)\,d\tau=\oint T\nabla U\cdot d\mathbf{a}$",
            ha="center", va="center", fontsize=8.8, color=u.DARK)
    ax.text(0, -0.74, r"$\mathrm{Green's\ II:\ }\int(T\nabla^2 U-U\nabla^2 T)\,d\tau=\oint(T\nabla U-U\nabla T)\cdot d\mathbf{a}$",
            ha="center", va="center", fontsize=8.8, color=u.BLUE)
    u.save_fig(fig, "ch1-p1-61")


def fig_p1_62():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(7.4, 2.8), dpi=160)
    for ax in (ax1, ax2):
        ax.set_aspect("equal")
        ax.axis("off")

    # (a) Hemisphere bowl vector area = pi R^2 z_hat
    ax1.set_xlim(-1.5, 1.5)
    ax1.set_ylim(-1.1, 1.5)
    ax1.text(0, 1.32, r"$\mathrm{(a)\ Hemisphere:}\ \mathbf{a}=\pi R^2\hat{z}$", fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    th = np.linspace(0, np.pi, 100)
    ax1.fill(0.95 * np.cos(th), -0.25 + 0.95 * np.sin(th), color=u.BLUE_FILL, alpha=0.5)
    ax1.plot(0.95 * np.cos(th), -0.25 + 0.95 * np.sin(th), color=u.BLUE, lw=2.0)
    u.draw_ellipse_ring(ax1, 0, -0.25, 0.95, 0.22, color=u.BLUE, lw=1.5, ls="--")
    u.arrow(ax1, (0, -0.25), (0, 1.05), color=u.RED, lw=2.2, mutation_scale=12)
    ax1.text(0.14, 0.85, r"$\mathbf{a}$", color=u.RED, fontsize=11.5, fontweight="bold")

    # (d) Conical triangles a = 1/2 oint r x dl
    ax2.set_xlim(-1.6, 1.6)
    ax2.set_ylim(-1.1, 1.5)
    ax2.text(0, 1.32, r"$\mathrm{(d)\ Cone:}\ \mathbf{a}=\frac{1}{2}\oint \mathbf{r}\times d\mathbf{l}$", fontsize=9.8, fontweight="bold", color=u.DARK, ha="center")
    ax2.plot(0, -0.75, "o", color=u.DARK, ms=4.5)
    ax2.text(-0.18, -0.82, r"$O$", fontsize=10, color=u.DARK)
    u.draw_ellipse_ring(ax2, 0, 0.45, 1.05, 0.35, color=u.RED_DARK, fill=u.RED_FILL, lw=2.0, alpha=0.45)
    p1 = (0.45, 0.14)
    p2 = (0.78, 0.22)
    ax2.add_patch(Polygon([(0, -0.75), p1, p2], fc=u.AMBER_FILL, ec=u.AMBER, lw=1.6, alpha=0.85))
    ax2.text(0.55, -0.35, r"$\mathbf{r}$", color=u.DARK, fontsize=10)
    ax2.text(0.68, 0.02, r"$d\mathbf{l}$", color=u.RED, fontsize=10)

    plt.tight_layout(pad=0.3)
    u.save_fig(fig, "ch1-p1-62")


def fig_p1_63():
    fig, ax = u.setup_ax(figsize=(6.4, 2.7), xlim=(-3.2, 3.2), ylim=(-1.25, 1.35))
    ax.text(0, 1.15, r"$\mathrm{Divergence\ of\ Radial\ Power\ Law}\ \mathbf{v} = r^n\hat{r}$", fontsize=10.5, fontweight="bold", color=u.DARK, ha="center")
    rows = [
        (0.45, u.GREEN_FILL, u.GREEN, r"$n > -2:\quad \nabla\cdot(r^n\hat{r}) = (n+2)r^{n-1}\ \ (\mathrm{e.g.}\ n=-1 \Rightarrow 1/r^2)$"),
        (-0.22, u.RED_FILL, u.RED, r"$n = -2:\quad \nabla\cdot(\hat{r}/r^2) = 4\pi\,\delta^3(\mathbf{r})\ \ (\mathrm{point\ source})$"),
        (-0.89, u.BLUE_FILL, u.BLUE, r"$\mathrm{All}\ n:\quad \nabla\times(r^n\hat{r}) = \mathbf{0}\ \ (\mathrm{purely\ radial})$"),
    ]
    for y, fc, ec, txt in rows:
        ax.add_patch(FancyBboxPatch((-2.95, y - 0.16), 5.9, 0.50, boxstyle="round,pad=0.04,rounding_size=0.10", fc=fc, ec=ec, lw=1.3))
        ax.text(0, y + 0.09, txt, ha="center", va="center", fontsize=9.4, color=u.DARK)
    u.save_fig(fig, "ch1-p1-63")


def fig_p1_64():
    fig, ax = plt.subplots(figsize=(5.6, 2.9), dpi=160)
    r = np.linspace(0, 1.8, 300)
    for eps, c, lbl in [(0.75, u.SLATE, r"$\epsilon=0.75$"), (0.45, u.BLUE, r"$\epsilon=0.45$"), (0.28, u.RED, r"$\epsilon=0.28$")]:
        D = 3 * eps**2 / (4 * np.pi * (r**2 + eps**2) ** 2.5)
        ax.plot(r, D, color=c, lw=2.2, label=lbl)
    ax.set_title(r"$D(r,\epsilon)=\frac{3\epsilon^2}{4\pi(r^2+\epsilon^2)^{5/2}} \to \delta^3(\mathbf{r})$",
                 fontsize=10, fontweight="bold", color=u.DARK)
    ax.set_xlabel(r"$r$", fontsize=10)
    ax.set_ylabel(r"$D(r,\epsilon)$", fontsize=9.5)
    ax.set_xlim(0, 1.8)
    ax.legend(fontsize=8.8, frameon=True)
    ax.grid(alpha=0.25)
    plt.tight_layout(pad=0.35)
    u.save_fig(fig, "ch1-p1-64")


if __name__ == "__main__":
    funcs = [
        fig_p1_54, fig_p1_55, fig_p1_56, fig_p1_57, fig_p1_58,
        fig_p1_59, fig_p1_60, fig_p1_61, fig_p1_62, fig_p1_63, fig_p1_64,
    ]
    names = [f"ch1-p1-{i:02d}" for i in range(54, 65)]
    for fn in funcs:
        fn()
    u.make_contact_sheet(names, "sheet_ch1_sec7", ncols=3)
    print("Generated Chapter 1 problems 1.54 - 1.64.")
