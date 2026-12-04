---
title: "4. Electrostatics & Currents"
tab: "journey"
sectionId: "journey-electrostatics"
group: "II. Light & Electromagnetism"
order: 4
---

## 4. Static Charges, Electric Fields, Capacitors &amp; Currents

<div class="ssp-question">
  <span class="ssp-question-kicker">Curiosity Question</span>
  <strong>"Rub a glass rod with silk and it attracts dry paper bits across empty air—yet gravity between those light scraps is billions of times weaker. What hidden property of matter creates a force trillions of times stronger than gravity, and how does it turn into electric currents powering wires?"</strong>
</div>

<div class="ssp-history">
  <strong>Experiments Leading to Field Theory (1785–1827):</strong>
  <ul>
    <li><strong>Coulomb (1785):</strong> Using a torsion balance just sensitive enough to measure micro-Newton twists, <strong>Charles-Augustin de Coulomb</strong> proved electrostatic forces drop strictly as $1/r^2$ just like gravity—except charge comes in <strong>two signs ($+,-$)</strong>!</li>
    <li><strong>Ohm (1827):</strong> Using voltaic batteries and temperature-controlled wires, <strong>Georg Simon Ohm</strong> showed steady current scales strictly linearly with potential difference ($V = IR$).</li>
    <li><strong>Faraday's Insight:</strong> Instead of mysterious instantaneous "action at a distance" across emptiness, Michael Faraday pictured every charge filling space around it with real physical **lines of force** (fields $\vec{E}$).</li>
  </ul>
</div>

### 4.1 Coulomb's Law, Electric Field &amp; Gauss's Law

The electrostatic force exerted by charge $q_1$ on $q_2$ separated by distance $r$ is:

$$
\vec{F}_{12} = \frac{1}{4\pi\varepsilon_0} \frac{q_1 q_2}{r^2} \hat{r}_{12}, \qquad \varepsilon_0 \approx 8.854 \times 10^{-12}\text{ C}^2\text{N}^{-1}\text{m}^{-2}
$$

Factor out the test charge $q_0$ to define the **Electric Field** $\vec{E}(\vec{r}) = \vec{F}/q_0 = \frac{1}{4\pi\varepsilon_0}\frac{q}{r^2}\hat{r}$, and define **Electric Potential** $V(\vec{r}) = \frac{1}{4\pi\varepsilon_0}\frac{q}{r}$ ($\vec{E} = -\nabla V$, conservative so $\oint \vec{E}\cdot d\vec{l} = 0$ in electrostatics).

Because $E \propto 1/r^2$ while spherical surface area grows as $4\pi r^2$, the electric flux $\Phi_E = \oint \vec{E}\cdot d\vec{A}$ leaving *any* closed surface is independent of shape and equals the enclosed charge divided by $\varepsilon_0$:

<div class="ssp-box is-key">

$$
\oint \vec{E} \cdot d\vec{A} = \frac{q_{\text{enc}}}{\varepsilon_0} \quad \Longleftrightarrow \quad \vec{\nabla}\cdot\vec{E} = \frac{\rho}{\varepsilon_0} \qquad (\text{Gauss's Law})
$$

</div>

### 4.2 Storing Field Energy: Capacitors &amp; Dielectrics

Two conductors separated by distance $d$ store opposite charges $\pm Q$ at voltage $V$, with **capacitance** $C = Q/V$. Applying Gauss's Law between parallel plates of area $A$ gives uniform field $E = \sigma/\varepsilon_0 = Q/(A\varepsilon_0)$ and $V = Ed$, yielding:

$$
C_0 = \frac{\varepsilon_0 A}{d}, \qquad U = \frac{1}{2}CV^2 = \frac{Q^2}{2C} \implies u_E = \frac{1}{2}\varepsilon_0 E^2 \text{ (energy lives IN the field!)}
$$

Sliding an insulator (dielectric constant $K$) between the plates polarizes bound dipoles opposing the internal field, raising capacitance to $C = K C_0$ (explored microscopically via the Lorentz Local Field in *MSc Notes $\rightarrow$ Solid State Physics*). For series vs. parallel banks: $\frac{1}{C_{\text{eq}}} = \sum \frac{1}{C_i}$ (series), and $C_{\text{eq}} = \sum C_i$ (parallel).

### 4.3 Moving Charges: Drift Speed, Ohm's Law &amp; Circuits

When a potential difference drives electrons of density $n$ and charge $-e$ through wire area $A$ at average drift speed $v_d$, current is $I = n e A v_d$, obeying macroscopic **Ohm's Law** $V = IR$ and microscopic **$\vec{J} = \sigma \vec{E}$** (derived cleanly from Poisson collisions in Drude's kinetic model!). Complex circuits follow charge conservation at nodes ($\sum I = 0$, KCL), electrostatic energy conservation around closed loops ($\sum \Delta V = 0$, KVL), and balanced bridge ratios $R_1/R_2 = R_3/R_4$ (Wheatstone bridge).

<div class="ssp-next">
  <strong>Surprise Discovery (1820) → <a href="#journey-maxwell">5. Magnetism &amp; Maxwell's Unification</a>:</strong> For centuries electricity and magnetism seemed completely unrelated. Then in 1820, Hans Christian Ørsted switched on an electric current during a lecture and watched a nearby compass needle snap perpendicular to the wire!
</div>
