---
title: "Introduction to Physics"
tab: "introduction"
sectionId: "introduction"
order: 0
---

## How Physics Actually Develops: Question $\rightarrow$ Experiment $\rightarrow$ Theory

Textbooks often split physics into disconnected boxes—*high school mechanics*, *undergraduate electromagnetism*, *graduate quantum field theory*, *research papers*—hiding why anyone invented those equations in the first place. Nature makes no such division. From Kepler plotting Tycho Brahe's Mars data to particle physicists colliding protons at CERN, every branch of physics grows inside one continuous historical feedback loop:

1. **A Curious Question &amp; Observation:** Someone refuses to accept an everyday assumption (*"Why don't heavy stones fall faster than light ones? Why doesn't a heated iron bar glow infinitely bright in the ultraviolet?"*).
2. **A Clean Experimental Measurement:** Precise instruments isolate numbers and uncover an unexpected pattern—or an **anomaly** where the old model fails.
3. **A Unified Mathematical Law:** Mathematics turns those numbers into predictive principles that unify seemingly unrelated phenomena (falling apples and planetary orbits; electricity, magnetism, and light).
4. **Pushing Until It Breaks:** Pushing the model to extreme **speeds ($v \to c$)**, **tiny action scales ($\sim \hbar$)**, or **vast particle numbers ($N \sim 10^{23}$)** exposes fresh anomalies—forcing a deeper revolution, and eventually opening modern **research papers**.

That is how **Physics Path** is organized on this site: **one continuous sidebar from Newton's Laws to String Theory**, written in plain language without skipping mathematical prerequisites, with direct links to the **primary landmark papers** at every step so a curious beginner sees exactly how everyday questions grow into active research.

---

### The Map of Physical Regimes

Every tested physical framework occupies a domain governed by three physical knobs—**number of interacting bodies ($N$)**, **characteristic speed ($v/c$)**, and **quantum action ($\hbar / S$)**:

<div class="table-container" style="overflow-x: auto; margin: 18px 0;">
    <table class="evolution-table">
        <thead>
            <tr>
                <th>Framework</th>
                <th>1. Classical Mechanics (CM)</th>
                <th>2. Statistical Mechanics (SM)</th>
                <th>3. Quantum Mechanics (QM)</th>
                <th>4. Condensed Matter (CMP)</th>
                <th>5. Relativity (STR + GR)</th>
                <th>6. Quantum Field Theory (QFT)</th>
            </tr>
        </thead>
        <tbody>
            <tr>
                <td><strong>Regime</strong></td>
                <td>Few bodies, $v \ll c$, large action</td>
                <td>$N \sim 10^{23}$ classical particles</td>
                <td>Few bodies, scale $\sim \hbar$, $v \ll c$</td>
                <td>$N \sim 10^{23}$ quantum lattice</td>
                <td>High speed ($v \to c$) &amp; gravity</td>
                <td>High speed ($v \to c$) + quantum</td>
            </tr>
            <tr>
                <td><strong>State</strong></td>
                <td>$(\mathbf{x}, \mathbf{p})$</td>
                <td>$\rho(\mathbf{q}, \mathbf{p})$</td>
                <td>$|\psi\rangle$</td>
                <td>Many-body $|\Psi\rangle$</td>
                <td>Spacetime metric $g_{\mu\nu}$</td>
                <td>Field operator $\hat{\phi}(x), |0\rangle$</td>
            </tr>
            <tr>
                <td><strong>Evolution</strong></td>
                <td>$m\ddot{\mathbf{x}} = -\nabla V$</td>
                <td>$\frac{\partial \rho}{\partial t} = \{H, \rho\}$</td>
                <td>$i\hbar\frac{\partial}{\partial t}|\psi\rangle = \hat{H}|\psi\rangle$</td>
                <td>$\hat{H} = -t\sum_{\langle ij\rangle\sigma}\hat{c}_{i\sigma}^\dagger \hat{c}_{j\sigma} + U\sum_i \hat{n}_{i\uparrow}\hat{n}_{i\downarrow}$</td>
                <td>$R_{\mu\nu} - \frac{1}{2}Rg_{\mu\nu} = \frac{8\pi G}{c^4}T_{\mu\nu}$</td>
                <td>$\mathcal{L} = \bar{\psi}(i\gamma^\mu\partial_\mu - m)\psi$</td>
            </tr>
        </tbody>
    </table>
</div>

### How to Navigate This Section

- **[Physics Path](#physics-path):** Start from **1. Asking How Things Move &amp; Newton's Laws** and follow the unified **Experiment $\rightleftarrows$ Theory** chain all the way to **Hubbard Model Quantum Simulation** and **String Theory**, with clickable DOIs/arXiv links along the route.
- **[MSc Notes](#msc-notes):** Deep handwritten &amp; digital graduate lecture modules (MMP, CM, QM, SM, Electrodynamics, Solid State Physics, Nuclear, Particle).
- **[Exercises](#exercises) &amp; [Academic Lineage](#genealogy):** Problem sets and the interactive 2D mentorship-and-paper tree at the end.
