---
title: "1. Motion, Forces & Action"
tab: "journey"
sectionId: "journey-origins"
group: "I. Motion, Force & Gravity"
order: 1
---

## 1. Motion, Forces &amp; Least Action

<div class="ssp-question">
  <span class="ssp-question-kicker">The Starting Puzzle (Before Calculus Existed)</span>
  <strong>"If you slide a block across the floor, it stops. Throw a ball upward, it falls back. For 2,000 years everyone assumed an object needs a push just to keep moving. Wait—does motion require a continuous push, or does <em>changing</em> motion require a push?"</strong>
</div>

<div class="ssp-history">
  <strong>Experiment $\rightarrow$ Theory Cycle (1638–1918):</strong>
  <ul>
    <li><strong>Experiment (1638):</strong> Rolling bronze balls down smooth tilted ramps with a water clock, <strong>Galileo Galilei</strong> slowed falling motion down enough to measure $x \propto t^2$ cleanly and observed that on a flatter and flatter opposing ramp a ball tries to coast forever (inertia).</li>
    <li><strong>Theory (1687):</strong> Building on Galileo and René Descartes, <strong>Isaac Newton</strong> unified geometry, instantaneous rates of change (fluxions/calculus), and dynamics in <em>Principia Mathematica</em>—defining <em>force</em> as the rate of change of momentum.</li>
    <li><strong>Deeper Mathematical Reformulation (1788 &amp; 1918):</strong> Joseph-Louis Lagrange and William Rowan Hamilton showed Newton's vector force equations follow from a single scalar variational rule (Minimizing Action $S$), and <strong>Emmy Noether (1918)</strong> proved why conservation laws exist at all: every continuous symmetry creates a conserved quantity.</li>
  </ul>
</div>

### 1.1 Kinematics in Precise Language

To compare experiments quantitatively we first fix dimensions ($[\text{L}]$ length in meters, $[\text{M}]$ mass in kilograms, $[\text{T}]$ time in seconds) so that no equation ever adds incompatible quantities. If a particle's position vector is $\vec{r}(t) = (x(t), y(t), z(t))$, its instantaneous velocity and acceleration are:

$$
\vec{v}(t) = \frac{d\vec{r}}{dt}, \qquad \vec{a}(t) = \frac{d\vec{v}}{dt} = \frac{d^2\vec{r}}{dt^2}
$$

For constant acceleration $\vec{a}$ starting from $(\vec{r}_0, \vec{v}_0)$, integrating twice with respect to time gives the exact kinematic trajectory without guessing:

$$
\vec{v}(t) = \vec{v}_0 + \vec{a}t, \qquad \vec{r}(t) = \vec{r}_0 + \vec{v}_0 t + \frac{1}{2}\vec{a}t^2
$$

Notice what Galileo proved on his ramps: dropping any two dense objects from height $h$ follows $h = \frac{1}{2}gt^2$ **independently of mass $m$**. Why shouldn't heavier masses fall faster? Newton answered that brilliantly.

### 1.2 Newton's Three Laws &amp; Linear Momentum

Define **linear momentum** as $\vec{p} = m\vec{v}$—capturing both mass and speed in a single vector:

1. **Law I (Inertia — Existence of Inertial Frames):** An isolated body subject to zero net external force moves at constant velocity ($\vec{p} = \text{const}$). This defines **inertial reference frames** where straight unaccelerated motion is the natural baseline.
2. **Law II (Dynamics):** A net external force equals the instantaneous time rate of change of momentum:
   $$
   \vec{F}_{\text{net}} = \frac{d\vec{p}}{dt} = m\vec{a} \qquad (\text{for fixed mass } m)
   $$
   Why do heavy and light bricks fall with the *exact* same acceleration $g$? Because gravity pulls proportionally to mass ($F_g = mg$), while inertial mass $m$ in $F = ma$ resists acceleration equally ($ma = mg \implies a = g$)!
3. **Law III (Conservation of Momentum):** Whenever body $A$ pushes body $B$, body $B$ pushes back simultaneously with equal and opposite force: $\vec{F}_{AB} = -\vec{F}_{BA}$. Summing over an isolated system of particles, internal forces cancel pairwise:
   $$
   \frac{d}{dt}\left(\sum_i \vec{p}_i\right) = \sum_{i \neq j} \vec{F}_{ji} = \vec{0} \implies \vec{P}_{\text{total}} = \text{constant}
   $$

### 1.3 Work, Energy, Action &amp; Why Conservation Laws Exist

Integrating $\vec{F} = m\frac{d\vec{v}}{dt}$ along a displacement path $d\vec{r} = \vec{v}\,dt$ eliminates time cleanly:

$$
W = \int_A^B \vec{F}\cdot d\vec{r} = \int_{t_A}^{t_B} m\frac{d\vec{v}}{dt}\cdot\vec{v}\,dt = \int_{t_A}^{t_B} \frac{d}{dt}\left(\frac{1}{2}m v^2\right) dt = \frac{1}{2}mv_B^2 - \frac{1}{2}mv_A^2 = \Delta K
$$

Whenever a force derives from a scalar potential ($\vec{F} = -\nabla V$), mechanical energy $E = K + V$ is conserved! Centuries later, **Lagrange (1788)** noticed you don't even need vector forces to do mechanics: define **Lagrangian** $L = K - V$ and **Action** $S = \int_{t_1}^{t_2} L(q, \dot{q}, t)\,dt$. Setting $\delta S = 0$ reproduces $\vec{F} = m\vec{a}$ identically via the **Euler–Lagrange Equation**:

$$
\frac{d}{dt}\left(\frac{\partial L}{\partial \dot{q}_i}\right) - \frac{\partial L}{\partial q_i} = 0
$$

And in **1918**, **Emmy Noether** proved the deepest theorem connecting geometry and dynamics: **time-translation invariance conserves energy**, **space-translation invariance conserves momentum**, and **rotational invariance conserves angular momentum**! This exact variational language—not $F = ma$—is the staircase leading straight to Quantum Mechanics and String Theory.

<div class="ssp-box">
  <strong>Primary Sources &amp; Paper Links:</strong>
  <ul>
    <li>Galileo Galilei (1638) — <em>Dialogues Concerning Two New Sciences</em>: <a href="https://oll.libertyfund.org/titles/galilei-dialogues-concerning-two-new-sciences" target="_blank" rel="noopener noreferrer">Online Library of Liberty Full Text</a> | <a href="https://archive.org/details/two-new-sciences-galileo-galilei" target="_blank" rel="noopener noreferrer">Internet Archive</a></li>
    <li>Isaac Newton (1687) — <em>Philosophiæ Naturalis Principia Mathematica</em>: <a href="https://archive.org/details/1686IsaacNewtonPhilosophiaeNaturalisPrincipiaMathematica" target="_blank" rel="noopener noreferrer">Royal Society First-Edition Scan (Archive.org)</a></li>
    <li>Emmy Noether (1918) — <em>Invariante Variationsprobleme</em> (English translation M. A. Tavel): <a href="https://arxiv.org/abs/physics/0503066" target="_blank" rel="noopener noreferrer">arXiv:physics/0503066</a></li>
  </ul>
</div>

<div class="ssp-next">
  <strong>What Remains Unanswered → <a href="#journey-gravity">2. Universal Gravitation &amp; Orbits</a>:</strong> Newton's laws tell us <em>how</em> objects respond to a force—but they don't tell us what force holds the Moon in orbit or pulls an apple to the ground!
</div>
