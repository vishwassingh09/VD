---
title: "9. Quantum Mechanics"
tab: "journey"
sectionId: "journey-qm"
group: "IV. Relativity & Quantum Mechanics"
order: 9
---

## 9. Matrix &amp; Wave Quantum Mechanics

<div class="ssp-question">
  <span class="ssp-question-kicker">The Wave Equation Question (1925–1926)</span>
  <strong>"If an electron is genuinely a wave of wavelength $\lambda = h/p$, what wave equation tells it how to bend inside an atom, tunnel through barriers, or spread across space—and why can't you pinpoint its exact position and momentum simultaneously?"</strong>
</div>

<div class="ssp-history">
  <strong>Two Complementary Breakthroughs Converge (1925–1926):</strong>
  <ul>
    <li><strong>Heisenberg (1925):</strong> Throwing away unobservable classical electron orbits completely, <strong>Werner Heisenberg</strong> reformulated physics strictly around transition frequencies and intensities—discovering observables behave as <em>non-commuting matrices</em> ($xp - px = i\hbar$).</li>
    <li><strong>Schrödinger (1926) &amp; Born (1926):</strong> Inspired by de Broglie's waves and Hamilton–Jacobi optics, <strong>Erwin Schrödinger</strong> wrote down the wave equation $i\hbar\partial_t\psi = \hat{H}\psi$, solving hydrogen's full 3D orbitals analytically—while Max Born interpreted $|\psi(\vec{r},t)|^2$ as <strong>probability density</strong>!</li>
  </ul>
</div>

### 9.1 Where Do the Quantum Operators Come From?

Fundamentally, energy and momentum are the conserved generators of time and space translation symmetries (Noether's Theorem, Chapter 1). For a plane matter wave $\psi(x,t) = e^{i(kx - \omega t)}$ with de Broglie relations $p = \hbar k$ and $E = \hbar\omega$:

$$
i\hbar\frac{\partial}{\partial t}\psi = (\hbar\omega)\psi = E\psi, \qquad -i\hbar\nabla\psi = (\hbar\vec{k})\psi = \vec{p}\psi
$$

Thus observables promote cleanly to differential operators acting on state vectors $|\psi\rangle$:

$$
E \longrightarrow i\hbar\frac{\partial}{\partial t}, \qquad \hat{\mathbf{p}} \longrightarrow -i\hbar\nabla \implies [\hat{x}, \hat{p}_x] = i\hbar
$$

Non-commutativity immediately implies Heisenberg's **Uncertainty Principle** ($\Delta x\,\Delta p_x \ge \hbar/2$): a wave localized sharply in $x$ necessarily mixes a wide spread of wavenumbers $k = p/\hbar$!

### 9.2 The Schrödinger Equation &amp; Exact Conservation of Probability

Starting from classical non-relativistic energy conservation $E = \frac{p^2}{2m} + V(\mathbf{r})$ and substituting the quantum operators yields the **Time-Dependent Schrödinger Equation**:

$$
i\hbar \frac{\partial \psi}{\partial t} = -\frac{\hbar^2}{2m} \nabla^2 \psi + V(\mathbf{r})\psi
$$

Taking the complex conjugate for $\psi^*$ (with real potential $V$):

$$
-i\hbar \frac{\partial \psi^*}{\partial t} = -\frac{\hbar^2}{2m} \nabla^2 \psi^* + V(\mathbf{r})\psi^*
$$

Does Born's probability density $\rho = \psi^*\psi = |\psi|^2 \ge 0$ remain conserved over time? Differentiating $\rho$ directly:

$$
\frac{\partial \rho}{\partial t} = \psi^* \frac{\partial \psi}{\partial t} + \frac{\partial \psi^*}{\partial t} \psi = \frac{i\hbar}{2m}\big(\psi^*\nabla^2\psi - \psi\nabla^2\psi^*\big) = \frac{i\hbar}{2m}\nabla\cdot(\psi^*\nabla\psi - \psi\nabla\psi^*)
$$

Defining the probability current $\mathbf{j} = -\frac{i\hbar}{2m}(\psi^*\nabla\psi - \psi\nabla\psi^*)$ gives the exact **continuity equation** $\frac{\partial \rho}{\partial t} + \nabla\cdot\mathbf{j} = 0$! Non-relativistic probability is strictly positive ($\rho \ge 0$) and strictly conserved!

<div class="ssp-box">
  <strong>Primary Research Papers:</strong>
  <ul>
    <li>Werner Heisenberg (1925) — <em>Über quantentheoretische Umdeutung kinematischer und mechanischer Beziehungen</em>, Z. Phys.: <a href="https://doi.org/10.1007/BF01328377" target="_blank" rel="noopener noreferrer">doi:10.1007/BF01328377</a></li>
    <li>Erwin Schrödinger (1926) — <em>Quantisierung als Eigenwertproblem</em> (Part I), Annalen der Physik: <a href="https://doi.org/10.1002/andp.19263840404" target="_blank" rel="noopener noreferrer">doi:10.1002/andp.19263840404</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>Two Open Directions From Non-Relativistic Quantum Mechanics:</strong>
  Now quantum physics splits into two vast arenas—mirroring the two questions any curious student asks next:
  <ol>
    <li><strong>Many-Body Matter ($N \sim 10^{23}$ at low speeds):</strong> What happens when $10^{23}$ quantum electrons and lattice vibrations interact inside real crystals, metals, and superconductors? $\rightarrow$ <a href="#journey-cmp">10. Many-Body Quantum Solids</a></li>
    <li><strong>Relativistic High Speeds ($v \to c$):</strong> What happens when we force Schrödinger's equation to obey Einstein's Special Relativity? $\rightarrow$ <a href="#journey-qft">11. Quantum Field Theory &amp; Dirac Equation</a></li>
  </ol>
</div>
