---
title: "13. Frontier: Hubbard Model"
tab: "journey"
sectionId: "journey-hubbard"
group: "VI. Research Frontiers"
order: 13
---

## 13. Strongly Correlated Quantum Matter: The Hubbard Model

<div class="ssp-question">
  <span class="ssp-question-kicker">Where Band Theory Fails (Mott Insulators)</span>
  <strong>"Conventional quantum band theory (Chapter 10) predicts that any crystal with half-filled outer electron orbitals must conduct electricity like a metal. Yet real transition-metal oxides like $\text{NiO}$ and $\text{TiO}$ are rock-solid insulators! Why do electrons freeze when electron–electron repulsion turns fierce?"</strong>
</div>

<div class="ssp-history">
  <strong>Origin &amp; Open Frontier (1963–Present):</strong>
  In <strong>1963</strong>, British physicist <strong>John Hubbard</strong> formulated the minimal lattice Hamiltonian capturing both electron quantum tunneling ($t$) and same-site Coulomb repulsion ($U$). While solvable analytically in 1D, in 2D and 3D (relevant to high-$T_c$ cuprate superconductivity and quantum magnetism) the Hilbert space grows exponentially as $4^N$, driving modern research in exact diagonalization and quantum simulation algorithms like VQE!
</div>

---

<div class="report-container" style="max-width: 900px; margin: 0 auto; line-height: 1.65;">

<h3>Simulating the Hubbard Model using Exact Diagonalization &amp; Quantum Computation</h3>

#### Second Quantization

In formulating quantum mechanics from classical mechanics, we elevate dynamical variables $q_i$ and $p_i$ to operators obeying $[q_i,p_i]=i\hbar$ (**First Quantization**).

When we elevate the wavefunction $\psi(r)$ itself to a **Field Operator** $\vu{\psi}(r)$, this formalism is **Second Quantization**. Its canonical conjugate $\vu{\psi}^{\dagger}(r)$ obeys $[\vu{\psi}(r_1),\vu{\psi}^{\dagger}(r_2)]=\delta(r_1 - r_2)$ for Bosons and anti-commutation $\{\vu{\psi}(r_1),\vu{\psi}^{\dagger}(r_2)\}=\delta(r_1 - r_2)$ for Fermions:

$$
\vu{\psi}(r)=\sum_n c_n \phi_n(r), \qquad \vu{\psi}^{\dagger}(r)=\sum_n c_n^{\dagger} \phi_n^*(r)
$$

These creation and annihilation operators act on occupation states in **Fock Space**, $\ket{n_1, n_2, \dots, n_N}$, built out of the vacuum state $\ket{0, 0, \dots, 0}$.

---

#### System Hamiltonian

While extended $s$-orbital metals spread cleanly into Bloch plane waves $\psi = e^{i\vec{k}\cdot\vec{r}}$, narrower $d$-orbital electrons localize closely around their host ions while still tunneling between neighboring sites. Balancing hopping kinetics ($t$) against same-site repulsion ($U$) yields the **Hubbard Model**:

$$
H = -t \sum_{\langle i, j\rangle, \sigma} \left(c_{i,\sigma}^\dagger c_{j,\sigma} + \text{h.c.}\right) + U \sum_{i} n_{i\uparrow} n_{i\downarrow}
$$

- $c_{i,\sigma}^\dagger, c_{i,\sigma}$: Fermionic creation and annihilation operators for spin $\sigma \in \{\uparrow, \downarrow\}$ at site $i$.
- $t$: Nearest-neighbor hopping amplitude.
- $n_{i\sigma} = c_{i,\sigma}^\dagger c_{i,\sigma}$: Spin-$\sigma$ occupation number operator at site $i$.
- $U$: On-site Coulomb energy penalty when $\uparrow$ and $\downarrow$ double-occupy the same site.

When $U \gg t$ at half-filling (one electron per site), hopping creates costly double-occupancy ($+U$), locking electrons in place as a **Mott Insulator**!

---

#### Wannier Basis States

Choosing spatially localized **Wannier wave functions** (Fourier transforms of Bloch states):

$$
W_\gamma(\vec{r}-\vec{R}_i) = \frac{1}{\sqrt{N}} \sum_{k} e^{-i \vec{k}\cdot\vec{R}_i} \phi_{k,\gamma}(\vec{r}), \qquad \bra{W_n(\vec{r}-\vec{R}_i)}\ket{W_n(\vec{r}-\vec{R}_j)} = \delta_{R_i,R_j}
$$

each site takes four possible local occupancy configurations: $\ket{0}, \ket{\uparrow}, \ket{\downarrow}, \ket{\uparrow\downarrow}$.

---

#### Exact Diagonalization: Worked $2$-Site, $2$-Electron Matrix

All $\binom{4}{2} = 6$ possible two-electron Fock states across $2$ sites are:

$$
\ket{\uparrow,\uparrow}, \quad \ket{0,\uparrow\downarrow}, \quad \ket{\uparrow, \downarrow}, \quad \ket{\downarrow,\uparrow}, \quad \ket{\uparrow\downarrow, 0}, \quad \ket{\downarrow,\downarrow}
$$

Operating $H = -t(c_{1\uparrow}^\dagger c_{2\uparrow} + c_{2\uparrow}^\dagger c_{1\uparrow} + c_{1\downarrow}^\dagger c_{2\downarrow} + c_{2\downarrow}^\dagger c_{1\downarrow}) + U(n_{1\uparrow}n_{1\downarrow} + n_{2\uparrow}n_{2\downarrow})$ on all six basis states yields:

<div class="ssp-box">

- $H\ket{\uparrow,\uparrow} = 0$ (Pauli exclusion blocks double-occupancy triplet!)
- $H\ket{0,\uparrow\downarrow} = -t(\ket{\uparrow,\downarrow} - \ket{\downarrow,\uparrow}) + U\ket{0,\uparrow\downarrow}$ (magnitude signs depend on fermion ordering convention)
- Acting across all $6$ basis states for $t = 1, U = 1$ produces the $6\times 6$ matrix representation:

$$
\begin{bmatrix} 0 & 0 & 0 & 0 & 0 & 0 \\ 0 & 1 & -1 & -1 & 0 & 0 \\ 0 & -1 & 0 & 0 & -1 & 0 \\ 0 & -1 & 0 & 0 & -1 & 0 \\ 0 & 0 & -1 & -1 & 1 & 0 \\ 0 & 0 & 0 & 0 & 0 & 0 \end{bmatrix}
$$

Diagonalizing numerically gives eigenvalues $\{2.56,\ -1.56,\ 1,\ 0,\ 0,\ 0\}$, with Ground State Energy $E_0 = -1.56\,t$.

</div>

---

#### Nagaoka's Theorem &amp; Quantum Simulation (Jordan–Wigner + VQE)

**Nagaoka's Theorem:** With one hole less than half-filling in the infinite-repulsion limit ($U \to \infty$), kinetic hole motion lowers energy most when all electron spins align **ferromagnetically**! Meanwhile, at exact half-filling and large $U$, virtual second-order hopping ($t^2/U$) turns the Hubbard model cleanly into the **antiferromagnetic Heisenberg spin model**.

<div style="text-align: center; margin: 24px 0;">
    <img src="/images/Nagaoka.png" alt="Nagaoka's Theorem Graph" style="max-width: 100%; height: auto; border: 1px solid var(--vd-border, #ccc); border-radius: 6px;">
    <p style="font-size: 0.9em; margin-top: 8px; opacity: 0.85;"><em>For 4 sites and 3 electrons: Ground state energies vs. on-site repulsion $U$.</em></p>
</div>

##### Mapping Fermions to Quantum Computer Qubits

A qubit state $\ket{\psi} = \cos(\theta/2)\ket{0} + e^{i\phi}\sin(\theta/2)\ket{1}$ encodes orbital occupation ($0$ empty, $1$ filled), requiring two qubits per site ($\ket{00}, \ket{01}, \ket{10}, \ket{11}$ for empty, $\downarrow$, $\uparrow$, $\uparrow\downarrow$).

<div style="text-align: center; margin: 24px 0;">
    <img src="/images/Bloch.png" alt="Bloch Sphere" style="max-width: 50%; height: auto; border: 1px solid var(--vd-border, #ccc); border-radius: 6px;">
    <p style="font-size: 0.9em; margin-top: 8px; opacity: 0.85;"><em>Bloch Sphere representation of a single qubit.</em></p>
</div>

To preserve fermionic anticommutation signs across qubits, the **Jordan–Wigner Transformation** attaches string operators $\prod_{k=1}^{j-1} Z_k$:

$$
c_j^\dagger = \frac{1}{2}\left(\prod_{k=1}^{j-1} Z_k\right)(X_j - iY_j), \qquad c_j = \frac{1}{2}\left(\prod_{k=1}^{j-1} Z_k\right)(X_j + iY_j)
$$

A hybrid quantum–classical **Variational Quantum Eigensolver (VQE)** then prepares a parameterized ansatz $|\psi(\theta)\rangle$ on quantum hardware and optimizes classical parameters $\theta$ to bound $E_{\text{ground}} = \min_\theta \langle \psi(\theta)|H|\psi(\theta)\rangle$.

<div style="text-align: center; margin: 24px 0;">
    <img src="/images/VQE.png" alt="Variational Quantum Eigensolver" style="max-width: 100%; height: auto; border: 1px solid var(--vd-border, #ccc); border-radius: 6px;">
    <p style="font-size: 0.9em; margin-top: 8px; opacity: 0.85;"><em>Hybrid quantum–classical Variational Quantum Eigensolver (VQE) loop.</em></p>
</div>

<div class="ssp-box">
  <strong>Primary Research Papers:</strong>
  <ul>
    <li>John Hubbard (1963) — <em>Electron Correlations in Narrow Energy Bands</em>, Proc. R. Soc. A: <a href="https://doi.org/10.1098/rspa.1963.0204" target="_blank" rel="noopener noreferrer">doi:10.1098/rspa.1963.0204</a></li>
    <li>Subir Sachdev &amp; Jinwu Ye (1993) — <em>Gapless Spin-Fluid Ground State in a Random, Quantum Heisenberg Magnet</em> (SY Model): <a href="https://arxiv.org/abs/cond-mat/9212030" target="_blank" rel="noopener noreferrer">arXiv:cond-mat/9212030</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>Final Stop on Our Path → <a href="#journey-string">14. String Theory &amp; Quantum Gravity</a>:</strong> Notice we have reached modern quantum simulation in materials—yet one fundamental puzzle remains completely open across the whole universe: <em>can spacetime geometry itself be quantized alongside the Standard Model?</em>
</div>

</div>
