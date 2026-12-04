---
title: "7. Special & General Relativity"
tab: "journey"
sectionId: "journey-relativity"
group: "IV. Relativity & Quantum Mechanics"
order: 7
---

## 7. Special &amp; General Relativity (Fast &amp; Heavy Regimes)

<div class="ssp-question">
  <span class="ssp-question-kicker">The Clashing Experiments Question (1887–1905)</span>
  <strong>"Maxwell's wave equation predicts light always travels at $c \approx 3\times 10^8\text{ m/s}$—without mentioning who measures it. If you chase a light beam at half light speed, shouldn't it look slower? And if gravity isn't an invisible instant string, what carries gravity across space?"</strong>
</div>

<div class="ssp-history">
  <strong>Experiment $\rightarrow$ Theory $\rightarrow$ Confirmation Cycle (1887–2016):</strong>
  <ul>
    <li><strong>Null Experiment (1887):</strong> Using an optical interferometer accurate enough to detect Earth's orbital drift through the hypothetical "luminiferous aether," <strong>Albert Michelson</strong> and <strong>Edward Morley</strong> found <strong>exact zero shift</strong>—light speed $c$ stayed identical regardless of Earth's motion!</li>
    <li><strong>Special Relativity (1905):</strong> Taking Maxwell seriously, <strong>Albert Einstein</strong> kept Galileo's Principle of Relativity <em>and</em> constant $c$ by abandoning absolute time and space: lengths contract and clocks tick slower for moving observers.</li>
    <li><strong>General Relativity (1915–1916):</strong> Extending invariance to accelerated/curved frames via the Equivalence Principle, Einstein replaced Newtonian instantaneous gravity with curved 4D spacetime geometry—solving Mercury's $43''$/century precession immediately!</li>
    <li><strong>Experiments (1919, 1955, 2016):</strong> Arthur Eddington measured starlight bending around the 1919 solar eclipse; <strong>A. K. Raychaudhuri (1955)</strong> proved geodesic focusing theorems behind gravitational collapse; and <strong>LIGO (2016)</strong> directly detected spacetime ripples (GW150914) from colliding black holes!</li>
  </ul>
</div>

### 7.1 Special Relativity: Lorentz Transformations &amp; Mass–Energy

Require two postulates: (1) all laws of physics take the same form in every inertial frame, and (2) the vacuum speed of light $c$ is invariant for all inertial observers. Keeping the spacetime interval $ds^2 = -(c\,dt)^2 + dx^2 + dy^2 + dz^2$ invariant between frames moving at velocity $v$ along $x$ uniquely derives the **Lorentz Transformations** ($\gamma = 1/\sqrt{1 - v^2/c^2}$):

$$
x' = \gamma(x - vt), \qquad t' = \gamma\left(t - \frac{vx}{c^2}\right)
$$

Time intervals stretch ($\Delta t = \gamma\,\Delta\tau$), lengths contract along motion ($L = L_0/\gamma$), and combining 4-momentum $p^\mu = (E/c, \vec{p})$ gives the relativistic energy-momentum invariant:

$$
\boxed{E^2 = (pc)^2 + (m c^2)^2}
$$

(Notice how $E = mc^2$ is just the rest-frame $p = 0$ limit—not the starting point of physics!)

### 7.2 General Relativity: Gravity as Spacetime Curvature

Why did Newton's gravitational mass equal his inertial mass ($m_g = m_i$) so precisely? Because inside a windowless falling elevator, gravity vanishes locally—**uniform gravity is indistinguishable from uniform acceleration (Equivalence Principle)**. Globally around stars and black holes, neighboring freely falling particles deviate along curved geodesics described by Einstein's Field Equations:

<div class="ssp-box is-key">

$$
R_{\mu\nu} - \frac{1}{2} R\,g_{\mu\nu} = \frac{8\pi G}{c^4} T_{\mu\nu}
$$

Matter and energy ($T_{\mu\nu}$) instruct spacetime how to curve ($g_{\mu\nu}, R_{\mu\nu}$), and curved spacetime instructs planets, light rays, and gravitational waves how to move.

</div>

<div class="ssp-box">
  <strong>Primary Research Papers:</strong>
  <ul>
    <li>Michelson &amp; Morley (1887) — <em>On the Relative Motion of the Earth and the Luminiferous Ether</em>, Am. J. Sci.: <a href="https://doi.org/10.2475/ajs.s3-34.203.333" target="_blank" rel="noopener noreferrer">doi:10.2475/ajs.s3-34.203.333</a></li>
    <li>A. Einstein (1905) — <em>Zur Elektrodynamik bewegter Körper</em> (Special Relativity), Annalen der Physik: <a href="https://doi.org/10.1002/andp.19053221004" target="_blank" rel="noopener noreferrer">doi:10.1002/andp.19053221004</a></li>
    <li>A. Einstein (1916) — <em>Die Grundlage der allgemeinen Relativitätstheorie</em> (General Relativity), Annalen der Physik: <a href="https://doi.org/10.1002/andp.19163540702" target="_blank" rel="noopener noreferrer">doi:10.1002/andp.19163540702</a></li>
    <li>A. K. Raychaudhuri (1955) — <em>Relativistic Cosmology. I.</em> (Raychaudhuri Focusing Equation), Phys. Rev.: <a href="https://doi.org/10.1103/PhysRev.98.1123" target="_blank" rel="noopener noreferrer">doi:10.1103/PhysRev.98.1123</a></li>
    <li>Abbott et al. / LIGO Scientific &amp; Virgo Collaborations (2016) — <em>Observation of Gravitational Waves from a Binary Black Hole Merger</em>, PRL: <a href="https://doi.org/10.1103/PhysRevLett.116.061102" target="_blank" rel="noopener noreferrer">doi:10.1103/PhysRevLett.116.061102</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>Spacetime Is Conquered—What About the Ultraviolet Catastrophe?</strong> Relativity mastered high speeds and cosmic gravity, yet still assumed energy varies smoothly. Meanwhile, atoms and ovens refused to obey classical curves! $\rightarrow$ <a href="#journey-quantum-birth">8. Photons, Nuclei &amp; Matter Waves</a>
</div>
