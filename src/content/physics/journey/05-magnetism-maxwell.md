---
title: "5. Magnetism & Maxwell's Waves"
tab: "journey"
sectionId: "journey-maxwell"
group: "II. Light & Electromagnetism"
order: 5
---

## 5. Magnetism, Induction &amp; Maxwell's Prediction of Light

<div class="ssp-question">
  <span class="ssp-question-kicker">The Symmetry Question (1820–1865)</span>
  <strong>"Oersted proved moving electric charges create magnetic fields. Wait—does nature work backward too? Can magnetism create electric currents—and if changing fields create each other forever, what happens when they shake in empty space?"</strong>
</div>

<div class="ssp-history">
  <strong>Experiment $\rightarrow$ Theory $\rightarrow$ Experiment Triumph (1820–1887):</strong>
  <ul>
    <li><strong>Experiment (1820–1826):</strong> Ørsted discovers current deflects a compass; Jean-Baptiste Biot, Félix Savart, and André-Marie Ampère write the exact laws connecting currents $I$ to magnetic fields $\vec{B}$.</li>
    <li><strong>Experiment (1831):</strong> After 10 years of trying stationary magnets, <strong>Michael Faraday</strong> discovered that only a <em>changing</em> magnetic flux induces an electric current ($\mathcal{E} = -d\Phi_B/dt$).</li>
    <li><strong>Theory (1865):</strong> <strong>James Clerk Maxwell</strong> spotted a mathematical inconsistency in Ampère's law for charging capacitors, added the missing <em>displacement current</em> $\mu_0\varepsilon_0\frac{\partial \vec{E}}{\partial t}$, and watched a wave equation pop out whose predicted wave speed $1/\sqrt{\mu_0\varepsilon_0}$ matched the measured speed of light $c$!</li>
    <li><strong>Experimental Confirmation (1887):</strong> <strong>Heinrich Hertz</strong> built a spark-gap oscillator and wire loop detector across his laboratory, generating, reflecting, and measuring electromagnetic radio waves traveling at $c$!</li>
  </ul>
</div>

### 5.1 Magnetic Forces, Biot–Savart &amp; Ampère's Law

A charge $q$ moving at velocity $\vec{v}$ in magnetic field $\vec{B}$ experiences the **Lorentz magnetic force** $\vec{F} = q(\vec{v}\times\vec{B})$ (or $\vec{F} = I(\vec{l}\times\vec{B})$ on a wire, torque $\vec{\tau} = \vec{m}\times\vec{B}$ on a loop). Notice $\vec{F}\perp\vec{v}$ always—so magnetic forces bend paths into circles without doing mechanical work!

Current elements $I d\vec{l}$ generate magnetic fields according to **Biot–Savart's Law** and **Ampère's Circuital Law** (alongside $\oint \vec{B}\cdot d\vec{A} = 0$, zero magnetic monopoles):

$$
d\vec{B} = \frac{\mu_0}{4\pi}\frac{I d\vec{l}\times\hat{r}}{r^2}, \qquad \oint \vec{B}\cdot d\vec{l} = \mu_0 I_{\text{enc}} \quad (\text{steady currents})
$$

### 5.2 Faraday's Induction &amp; Maxwell's Missing Term

Faraday showed that changing magnetic flux $\Phi_B = \int \vec{B}\cdot d\vec{A}$ induces an electromotive force opposing the flux change (**Lenz's Law**, required by energy conservation):

$$
\mathcal{E} = \oint \vec{E}\cdot d\vec{l} = -\frac{d\Phi_B}{dt} \quad \Longleftrightarrow \quad \vec{\nabla}\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}
$$

Wait—Maxwell asked: what happens if you apply $\vec{\nabla}\times\vec{B} = \mu_0\vec{J}$ to a charging capacitor? Because the divergence of any curl is zero ($\vec{\nabla}\cdot(\vec{\nabla}\times\vec{B}) = 0$), Ampère's original equation forced $\vec{\nabla}\cdot\vec{J} = 0$! Yet charge accumulates on capacitor plates obeying continuity $\vec{\nabla}\cdot\vec{J} + \frac{\partial\rho}{\partial t} = 0$! Using Gauss's law $\rho = \varepsilon_0\vec{\nabla}\cdot\vec{E}$, Maxwell restored consistency by adding **displacement current** $\vec{J}_d = \varepsilon_0 \frac{\partial\vec{E}}{\partial t}$:

<div class="ssp-box is-key">

**Maxwell's Four Unified Equations (in vacuum $\rho=0, \vec{J}=\vec{0}$):**

$$
\vec{\nabla}\cdot\vec{E} = 0, \qquad \vec{\nabla}\cdot\vec{B} = 0, \qquad \vec{\nabla}\times\vec{E} = -\frac{\partial\vec{B}}{\partial t}, \qquad \vec{\nabla}\times\vec{B} = \mu_0\varepsilon_0\frac{\partial\vec{E}}{\partial t}
$$

Take the curl of $\vec{\nabla}\times\vec{E} = -\partial_t\vec{B}$ using $\vec{\nabla}\times(\vec{\nabla}\times\vec{E}) = -\nabla^2\vec{E}$ (since $\vec{\nabla}\cdot\vec{E} = 0$):

$$
\nabla^2\vec{E} = \mu_0\varepsilon_0\frac{\partial^2\vec{E}}{\partial t^2} \implies c = \frac{1}{\sqrt{\mu_0\varepsilon_0}} \approx 2.998 \times 10^8\text{ m/s}
$$

**Light IS a self-sustaining transverse electromagnetic wave!** A changing $\vec{B}$ creates $\vec{E}$, which changes and creates $\vec{B}$, racing through empty vacuum at speed $c$!

</div>

<div class="ssp-box">
  <strong>Primary Landmark Papers:</strong>
  <ul>
    <li>Michael Faraday (1832) — <em>Experimental Researches in Electricity</em> (First Series on Induction), Phil. Trans. R. Soc.: <a href="https://doi.org/10.1098/rstl.1832.0006" target="_blank" rel="noopener noreferrer">doi:10.1098/rstl.1832.0006</a></li>
    <li>James Clerk Maxwell (1865) — <em>A Dynamical Theory of the Electromagnetic Field</em>, Phil. Trans. R. Soc.: <a href="https://doi.org/10.1098/rstl.1865.0008" target="_blank" rel="noopener noreferrer">doi:10.1098/rstl.1865.0008</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>The Hidden Time Bomb in Maxwell's Equations:</strong> Look closely at $c = 1/\sqrt{\mu_0\varepsilon_0}$: <em>with respect to WHO is light moving at speed $c$?</em> Galileo says if you chase light at half speed, it should move at $c/2$—yet Maxwell's laws contain NO observer velocity! Before resolving that shock (Chapter 7), we must also ask: <strong>what is heat, and what breaks when we apply Maxwell + Newton to atoms and ovens?</strong> $\rightarrow$ <a href="#journey-thermo">6. Heat, Entropy &amp; Statistical Mechanics</a>
</div>
