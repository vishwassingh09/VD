---
title: "11. Quantum Field Theory & Dirac"
tab: "journey"
sectionId: "journey-qft"
group: "V. Fields, Solids & Fundamental Particles"
order: 11
---

## 11. Relativistic Quantum Theory &amp; Quantum Fields

<div class="ssp-question">
  <span class="ssp-question-kicker">The Fast + Small Unification Question (1926–1948)</span>
  <strong>"Schrödinger's equation violates Einstein's Special Relativity because it uses $\partial/\partial t$ (first order) alongside $\nabla^2$ (second order). What happens when you try to force quantum wavefunctions to satisfy Einstein's $E^2 = p^2c^2 + m^2c^4$?"</strong>
</div>

<div class="ssp-history">
  <strong>Mathematical Crisis $\rightarrow$ Prediction of Antimatter $\rightarrow$ Discovery (1926–1948):</strong>
  <ul>
    <li><strong>The Crisis (1926):</strong> Plugging $E \to i\hbar\partial_t$ and $\mathbf{p} \to -i\hbar\nabla$ directly into $E^2 = p^2c^2 + m^2c^4$ produced the <strong>Klein–Gordon equation</strong>—whose "probability density" $\rho$ could become <em>negative!</em></li>
    <li><strong>Theoretical Breakthrough (1928):</strong> <strong>Paul Dirac</strong> refused to accept negative probabilities; taking a matrix "square root" of $E^2 = p^2c^2 + m^2c^4$ forced him to use $4\times 4$ matrices, spontaneously predicting electron spin-$1/2$ <em>and</em> a mirror particle of opposite charge (<strong>antimatter</strong>)!</li>
    <li><strong>Experimental Confirmation (1932 &amp; 1947):</strong> Carl Anderson spotted tracks of the <strong>positron</strong> in cosmic-ray cloud chambers (1932), while Willis Lamb's precision hydrogen spectrum shift (1947) pushed Schwinger, Feynman, and Tomonaga to elevate wavefunctions into full <strong>Quantum Electrodynamics (QED)</strong> fields!</li>
  </ul>
</div>

QFT unifies the rules of the fast world ($c$) with the rules of the small world ($\hbar$). Below, we derive step-by-step why Klein–Gordon fails as a single-particle wavefunction, how Dirac's $4\times 4$ spinors rescue first-order covariance, and how elevating $\psi$ to a **field operator** creating and annihilating particles resolves relativistic causality completely.

---

### 1. Review: Why Non-Relativistic Probability Stays Positive

From classical kinetic energy $E = \frac{p^2}{2m}$ and symmetry generators ($E \to i\hbar\partial_t$, $\mathbf{p} \to -i\hbar\nabla$), Schrödinger gave:

$$
i\hbar \frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi, \qquad -i\hbar\frac{\partial \psi^*}{\partial t} = -\frac{\hbar^2}{2m}\nabla^2\psi^*
$$

Evaluating $\frac{\partial \rho}{\partial t}$ for $\rho = \psi^*\psi \ge 0$ yielded $\frac{\partial\rho}{\partial t} + \nabla\cdot\mathbf{j} = 0$ with $\mathbf{j} = -\frac{i\hbar}{2m}(\psi^*\nabla\psi - \psi\nabla\psi^*)$. Because $\rho = |\psi|^2 \ge 0$, single-particle probability is strictly positive and conserved.

---

### 2. The Relativistic Failure: Klein–Gordon Negative Probability

Attempting the exact same operator substitution on Einstein's $E^2 = p^2 c^2 + m^2 c^4$ produces the **Klein–Gordon equation**:

$$
-\hbar^2 \frac{\partial^2 \phi}{\partial t^2} = -\hbar^2 c^2 \nabla^2 \phi + m^2 c^4 \phi
$$

Subtracting $\phi$ times the complex-conjugate equation from $\phi^*$ times the original equation:

$$
-\hbar^2\left(\phi^*\frac{\partial^2\phi}{\partial t^2} - \phi\frac{\partial^2\phi^*}{\partial t^2}\right) = -\hbar^2 c^2\left(\phi^*\nabla^2\phi - \phi\nabla^2\phi^*\right)
$$

This packs into $\frac{\partial \rho}{\partial t} + \nabla\cdot\mathbf{j} = 0$, except this time the density evaluates to:

$$
\rho = \frac{i\hbar}{2mc^2}\left(\phi^*\frac{\partial\phi}{\partial t} - \phi\frac{\partial\phi^*}{\partial t}\right)
$$

Because Klein–Gordon is **second-order in time**, both $\phi$ and $\partial_t\phi$ can be chosen independently at $t = 0$—forcing **$\rho$ to turn negative** for negative-frequency solutions! Negative probability is nonsensical. The cure is revolutionary: $\phi$ cannot be a single-particle probability amplitude; $\rho$ is a **charge density** ($\pm$) and $\phi(x)$ must become a **Quantum Field Operator** creating particles ($+e$) and antiparticles ($-e$).

---

### 3. Dirac's First-Order Solution: Why $4\times 4$ Matrices?

In **1928**, Paul Dirac recognized that guaranteeing $\rho \ge 0$ requires an equation **first-order in time**—and Lorentz symmetry therefore requires it to be **first-order in space** as well. Dirac sought a linear Hamiltonian satisfying:

$$
E = c(\alpha_1 p_1 + \alpha_2 p_2 + \alpha_3 p_3) + \beta m c^2
$$

<div class="ssp-box is-key">

**The Algebraic Deduction: Why Dirac Needed $4\times 4$ Spinors**

Squaring Dirac's linear expression:

$$
E^2 = c^2 \sum_{i=1}^3 \alpha_i^2 p_i^2 + c^2 \sum_{i &lt; j}(\alpha_i\alpha_j + \alpha_j\alpha_i)p_i p_j + mc^3 \sum_{i=1}^3(\alpha_i\beta + \beta\alpha_i)p_i + \beta^2 m^2 c^4
$$

To reduce cleanly back to $E^2 = p^2 c^2 + m^2 c^4$ identically, the coefficients must obey **Clifford anticommutation algebra**:

1. $\alpha_1^2 = \alpha_2^2 = \alpha_3^2 = \beta^2 = I$
2. $\alpha_i\alpha_j + \alpha_j\alpha_i = 0$ ($i \neq j$)
3. $\alpha_i\beta + \beta\alpha_i = 0$

Numbers commute, so $\alpha_i, \beta$ must be **matrices**. Because they square to $I$ (eigenvalues $\pm 1$) and mutually anticommute (trace zero), their matrix size must be even. In $2\times 2$ matrices, only **three** mutually anticommuting matrices exist (the Pauli matrices $\sigma_x, \sigma_y, \sigma_z$). Needing **four** ($\alpha_1, \alpha_2, \alpha_3, \beta$), Dirac was forced up to **$4\times 4$ matrices**!

</div>

Promoting $E, \mathbf{p}$ to operators gives the **Dirac Equation**:

$$
i\hbar\frac{\partial \psi}{\partial t} = (-i\hbar c\,\boldsymbol{\alpha}\cdot\nabla + \beta m c^2)\psi \quad \xrightarrow{\hbar=c=1,\ \gamma^0=\beta,\ \gamma^i=\beta\alpha_i} \quad \boxed{(i\gamma^\mu\partial_\mu - m)\psi = 0}
$$

Those $4$ components of the **Dirac spinor** describe spin-$\uparrow$/spin-$\downarrow$ particles *and* spin-$\uparrow$/spin-$\downarrow$ **antiparticles**! Common representations include:
- **Dirac (Standard) Basis** ($\gamma^0 = \operatorname{diag}(I, -I)$): cleanly isolates large upper particle components from small lower antiparticle components in the non-relativistic limit.
- **Weyl (Chiral) Basis** ($\gamma^0 = \begin{pmatrix}0&I\\I&0\end{pmatrix}$): ideal for massless / ultra-relativistic limits and weak-interaction parity violation.
- **Majorana Basis**: purely imaginary $\gamma^\mu$ making the Dirac equation purely real (particles equal to their own antiparticles).

<div class="ssp-box">
  <strong>Primary Research Paper:</strong>
  <ul>
    <li>P. A. M. Dirac (1928) — <em>The Quantum Theory of the Electron</em>, Proc. R. Soc. A: <a href="https://doi.org/10.1098/rspa.1928.0023" target="_blank" rel="noopener noreferrer">doi:10.1098/rspa.1928.0023</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>From One Field (QED) to All Fundamental Forces → <a href="#journey-standard-model">12. Nuclear Physics &amp; The Standard Model</a>:</strong> Dirac's equation quantized electromagnetism into photons + electrons (QED). Inside the atomic nucleus, however, two brand-new short-range forces operate—one holding protons together, another triggering radioactive decay!
</div>
