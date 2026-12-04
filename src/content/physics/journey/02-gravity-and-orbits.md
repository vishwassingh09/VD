---
title: "2. Universal Gravity & Orbits"
tab: "journey"
sectionId: "journey-gravity"
group: "I. Motion, Force & Gravity"
order: 2
---

## 2. Universal Gravitation, Rotations &amp; Mechanical Oscillations

<div class="ssp-question">
  <span class="ssp-question-kicker">The Sky-Meets-Earth Question</span>
  <strong>"An apple falls straight down toward Earth's center, yet the Moon hangs high overhead without crashing into us. Could the exact same invisible force pulling an apple also bend the Moon—and every planet around the Sun—into closed orbits?"</strong>
</div>

<div class="ssp-history">
  <strong>Observational Data $\rightarrow$ Unified Law $\rightarrow$ Precision Measurement (1580–1798):</strong>
  <ul>
    <li><strong>Experiment / Observations (1580s–1619):</strong> Without telescopes, Danish astronomer <strong>Tycho Brahe</strong> compiled planetary positions to arcminute accuracy. Using Tycho's Mars tables, <strong>Johannes Kepler (1609)</strong> discovered that planets trace ellipses with the Sun at one focus, sweep equal areas in equal times, and obey $T^2 \propto a^3$.</li>
    <li><strong>Theory (1687):</strong> Newton compared the Moon's centripetal acceleration ($a_{\text{Moon}} \approx v^2/r \approx g/3600$) at distance $r \approx 60\,R_{\text{Earth}}$ directly against $g$ at $1\,R_{\text{Earth}}$, deducing an inverse-square universal law $F = GMm/r^2$ that derives all three of Kepler's empirical rules cleanly!</li>
    <li><strong>Experiment (1798):</strong> <strong>Henry Cavendish</strong> used a sensitive torsion balance to measure the tiny gravitational tug between laboratory lead spheres, weighing Earth and determining Newton's constant $G = 6.674 \times 10^{-11}\text{ N}\cdot\text{m}^2/\text{kg}^2$.</li>
  </ul>
</div>

### 2.1 Deriving Kepler's Laws from $F = GMm/r^2$

Suppose two masses $M$ and $m$ attract radially with force:

$$
\vec{F} = -\frac{G M m}{r^2}\hat{r}
$$

1. **Equal Areas (Kepler II = Angular Momentum Conservation):** Because the gravitational force acts strictly along $\hat{r}$, the torque about the center vanishes: $\vec{\tau} = \vec{r} \times \vec{F} = \vec{0} \implies \frac{d\vec{L}}{dt} = \vec{0}$. Since orbital angular momentum $\vec{L} = \vec{r}\times(m\vec{v})$ is constant, motion stays locked in one flat plane, and area swept per unit time $\frac{dA}{dt} = \frac{1}{2}r^2\dot{\theta} = \frac{L}{2m}$ is strictly constant!
2. **Circular Period Law ($T^2 \propto r^3$):** Setting gravitational pull equal to centripetal force for a circular orbit of radius $r$:
   $$
   \frac{G M m}{r^2} = m\omega^2 r = m\left(\frac{2\pi}{T}\right)^2 r \implies \boxed{T^2 = \frac{4\pi^2}{GM}r^3}
   $$
   (Solving the radial ODE for $u(\theta) = 1/r(\theta)$ yields conic sections $r(\theta) = \frac{p}{1 + e\cos\theta}$—closed ellipses for $0 \le e &lt; 1$, hyperbolae for $e &gt; 1$.)
3. **Gravitational Potential Energy &amp; Escape Speed:** Integrating work from $r$ to $\infty$ gives $U(r) = -\frac{GMm}{r}$. A rocket launched from Earth escapes completely ($E = K + U = 0$) when $v_{\text{esc}} = \sqrt{2GM/R}$.

### 2.2 Rigid Rotations, Oscillations &amp; Mechanical Waves

Extend point-particle mechanics to extended objects:
- **Center of Mass &amp; Collisions:** $\vec{R}_{\text{cm}} = \frac{1}{M}\sum m_i \vec{r}_i$ obeys $M\vec{A}_{\text{cm}} = \vec{F}_{\text{ext}}$.
- **Rotational Dynamics:** Replacing mass by moment of inertia $I = \sum m_i r_i^2$ and force by torque $\vec{\tau} = \vec{r}\times\vec{F}$ mirrors linear laws cleanly: $\vec{\tau} = I\vec{\alpha}$, $L = I\omega$, and rotational kinetic energy $K_{\text{rot}} = \frac{1}{2}I\omega^2$.
- **Simple Harmonic Motion (SHM) &amp; Waves:** Expanding *any* smooth potential energy minimum $V(x) \approx V(x_0) + \frac{1}{2}k(x-x_0)^2$ gives Hooke's restoring force $m\ddot{x} = -kx \implies x(t) = A\cos(\omega t + \phi)$ with $\omega = \sqrt{k/m}$. Coupling neighboring oscillators continuously turns local SHM into propagating **mechanical waves** obeying the wave equation:
  $$
  \frac{\partial^2 y}{\partial t^2} = v^2 \frac{\partial^2 y}{\partial x^2}, \qquad v = \sqrt{\frac{T}{\mu}}
  $$

<div class="ssp-box">
  <strong>Primary References &amp; Breakthrough Paper:</strong>
  <ul>
    <li>Isaac Newton (1687) — Universal Gravitation &amp; Orbital Mechanics, <em>Principia</em> Book I &amp; III: <a href="https://archive.org/details/1686IsaacNewtonPhilosophiaeNaturalisPrincipiaMathematica" target="_blank" rel="noopener noreferrer">Archive.org Scan</a></li>
    <li>Urbain Le Verrier (1859) &amp; Albert Einstein (1916) — Explaining Mercury's missing $43''$/century orbit precession: <a href="https://doi.org/10.1002/andp.19163540702" target="_blank" rel="noopener noreferrer">doi:10.1002/andp.19163540702</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>Where Newtonian Gravity Shows a Tiny Crack:</strong> Newton's law predicted planetary orbits with breathtaking precision—<em>except one stubborn anomaly:</em> Mercury's perihelion shifts faster than all planetary tugs predict by $43$ arcseconds per century! We will uncover why in Chapter 7 (General Relativity). First, an equally basic mystery awaits: <strong>what is light, and how do electric and magnetic forces work?</strong> $\rightarrow$ <a href="#journey-optics">3. Rays, Waves &amp; Interference</a>
</div>
