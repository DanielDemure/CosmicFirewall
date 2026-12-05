<!-- Source chat: https://chatgpt.com/c/6b14780f-e7c0-83ea-9b62-11e66163047e | Saved: 2026-12-05 22:22 CET | Copied via page copy button (web search enabled, model 6 Pro) -->

**My assessment: the stated argument does not derive a finite upper propagation speed, and it does not derive \(c\).** I agree with the reviewers’ central objection. However, several of their supporting claims need qualifications, and I dispute Claude’s reversed implication and SI wording, as well as Gemini’s presentation of “bandwidth congestion” as an explanation of time dilation.

There is also a more fundamental problem than the inequality’s direction: **\(T_{\rm process}\geq T_{\rm cross}\) is not a general requirement of causal consistency.** It can describe a particular task that requires communication across a whole system. Ordinary local evolution does not require that synchronization before every update.

I checked the literature and official metrology sources cited below. **No literature-specific claim below is offered solely from memory.** The algebra, counterexample, and assessment of what follows from the premises are my own analysis.

## 1. Where I agree and disagree

Here is the disagreement record, followed by the reasoning.

| Reviewer claim | My assessment |
|---|---|
| The inequality gives a lower bound, approximately \(0.07c\). | **Correct direction; conditional numerical value.** The coefficient requires particular substitutions and assumptions. |
| The derivation is circular because Bekenstein already contains \(c\). | **Agree for a foundational derivation of \(c\).** Combining the bounds can still produce useful consistency relations within existing physics. |
| Finite rate plus locality gives a finite speed through Lieb–Robinson. | **Agree with precise hypotheses.** The standard result gives an effective cone with exponentially small tails, not generally a strict relativistic light cone. |
| Lorentz invariance needs the relativity principle. | **Too categorical.** It must be imposed or recovered dynamically; it need not always be an independent microscopic postulate. |
| Linear Planck-scale Lorentz violation is largely excluded; quadratic survives. | **Too broad.** This is a reasonable shorthand for particular photon time-of-flight models, not for all Lorentz violation. |
| A QCA/Lieb–Robinson construction is the constructive route. | **Agree that it is a viable route.** It adds substantive assumptions and must do more than establish a finite cone. |
| Claude: finite capacity follows from finite \(c\). | **Disagree as a sufficient implication.** Finite \(c\) alone does not establish finite information capacity. |
| Claude: nonrelativistic quantum mechanics is a counterexample. | **Agree against a quantum-speed-limit-only argument.** It is not a counterexample to a correctly specified Lieb–Robinson theorem. |
| Claude: “exactly \(c\)” is a convention since 2019. | **Partly wrong.** The exact SI numeral dates to 1983; the physical equality of different limiting speeds is not a unit convention. |
| Gemini: time dilation is bandwidth congestion. | **An undeveloped interpretation.** The cited bounds do not derive that mechanism or the Lorentz time-dilation law. |

### 1.1 The inequality gives a lower bound—and \(0.07c\) is not unconditional

Let:

- \(I>0\) be the number of bits to be updated;
- \(r>0\) be the aggregate operation rate;
- \(R>0\) be the communication distance used in the model;
- \(v>0\) be the propagation speed.

Assuming one operation per bit,

\[
T_{\rm process}=\frac{I}{r},
\qquad
T_{\rm cross}=\frac{R}{v}.
\]

Then, by elementary algebra,

\[
\frac{I}{r}\geq\frac{R}{v}
\quad\Longrightarrow\quad
\boxed{v\geq\frac{Rr}{I}}.
\]

Both reviewers are right about that direction.

The decisive observation is that **increasing \(v\) makes the proposed constraint easier to satisfy**. In the limit \(v\rightarrow\infty\), \(T_{\rm cross}\rightarrow0\), so the inequality still holds. It cannot establish that propagation speed must be finite.

Now distinguish the two energy quantities that the original calculation merged:

\[
I\leq I_B
=
\frac{2\pi R E_{\rm tot}}{\hbar c\ln2},
\]

\[
r\leq r_{\rm ML}
=
\frac{2E_{\rm exc}}{\pi\hbar},
\qquad
E_{\rm exc}=\langle H\rangle-E_0.
\]

Here \(E_{\rm tot}\) is the energy entering the Bekenstein bound; \(E_{\rm exc}\) is the average energy above the ground state entering Margolus–Levitin. The relevant references are Bekenstein’s **1981** entropy-to-energy paper, DOI [10.1103/PhysRevD.23.287](https://doi.org/10.1103/PhysRevD.23.287), and Margolus–Levitin, [arXiv:quant-ph/9710043](https://arxiv.org/abs/quant-ph/9710043). [Phys. Rev. D](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.23.287?utm_source=chatgpt.com)

Dividing the **bound values** gives

\[
\frac{r_{\rm ML}}{I_B}
=
\frac{E_{\rm exc}}{E_{\rm tot}}
\frac{c\ln2}{\pi^2R}.
\]

If we additionally set \(E_{\rm exc}=E_{\rm tot}\), fill the Bekenstein capacity, and operate at the ML rate, then

\[
v\geq \frac{\ln2}{\pi^2}c
\approx 0.0702305c.
\]

But those equalities are additional assumptions. Two upper bounds do not automatically establish a bound on their ratio.

To make this explicit, write

\[
I=\eta I_B,
\qquad
r=\epsilon r_{\rm ML},
\qquad
0<\eta,\epsilon\leq1.
\]

The actual implication is

\[
\boxed{
v\geq
\frac{\epsilon}{\eta}
\frac{E_{\rm exc}}{E_{\rm tot}}
\frac{\ln2}{\pi^2}c
}.
\]

Neither bound fixes \(\epsilon/\eta\), nor establishes that their limiting values are simultaneously attainable.

The numerical coefficient also depends on the architecture: using the diameter \(2R\) as the communication distance doubles it; requiring several operations per bit changes it again.

**My correction to both reviewers:** \(0.07c\) is a useful benchmark for the particular substitutions, not a universal lower speed bound derived from Bekenstein and Margolus–Levitin alone.

### 1.2 The synchronization inequality itself needs justification

This is the most consequential additional objection.

The quantity \(I/r\) is a time for an average operation per bit, under the chosen counting convention. It is not necessarily the completion time of a task whose dependencies span the whole region.

Two separated clocks can both tick before either receives a message from the other. Two local processors can update independent registers concurrently. Nothing becomes causally inconsistent: each process acts on locally available information.

The proposed inequality becomes reasonable if the task is something like:

> Produce a result that incorporates information from every part of the region.

Such a task has a communication latency. But treating **every physical update** as such a task imposes a global synchronization requirement that has not been established.

There is particularly relevant prior work here. In *Ultimate physical limits to computation*, Seth Lloyd explicitly compares communication time with average bit-flip time. His theoretical “ultimate laptop” has

\[
\frac{t_{\rm com}}{t_{\rm flip}}\sim10^{10},
\]

so bit updates occur much faster than communication across the device. Lloyd treats this as highly parallel computation. The paper already analyzes energy, memory capacity, operation rate, and crossing time together. See [arXiv:quant-ph/9908043](https://arxiv.org/abs/quant-ph/9908043), DOI [10.1038/35023282](https://doi.org/10.1038/35023282). [arxiv.org](https://arxiv.org/pdf/quant-ph/9908043?utm_source=chatgpt.com)

Therefore:

**CosmicFirewall would need to explain why its fundamental dynamics require whole-region synchronization, and what physical region must synchronize. “Causal coherence” alone does not supply that requirement.**

Changing the inequality’s sign would not repair this missing premise.

### 1.3 Circularity: yes. “Finite \(c\) therefore finite capacity”: no

I agree that the argument is circular **when presented as an independent explanation for the existence or finitude of \(c\)**.

The Bekenstein expression already contains \(c\), and its established justification uses relativistic physics. Bekenstein’s original paper derives the bound for negligible self-gravity through a black-hole thought experiment and the generalized second law, and also discusses relativistic field systems. [Phys. Rev. D](https://journals.aps.org/prd/abstract/10.1103/PhysRevD.23.287?utm_source=chatgpt.com)

That does not make combining the bounds mathematically pointless. It can reveal relationships between storage and processing in a theory that already has a causal speed. It does mean the combination cannot establish that causal speed from independent premises.

Margolus–Levitin also needs a narrower interpretation than “the universe has a clock rate.” It bounds the time required for distinguishable orthogonal evolution at a specified excitation energy. It does not impose universal discrete ticks, and its rate depends on energy. [arxiv.org](https://arxiv.org/pdf/quant-ph/9710043?utm_source=chatgpt.com)

Claude’s proposed reversal goes too far:

\[
\text{finite }c
\quad\not\Rightarrow\quad
\text{finite information capacity by itself}.
\]

A capacity statement additionally needs energy and size restrictions, quantum/statistical assumptions, and an appropriate definition of information.

There is a further distinction between **bounded usable information** and **a finite-dimensional microscopic state space**. Relativistic continuum quantum field theory does not generally assign a finite-dimensional Hilbert space to each bounded region. Bare local entanglement entropy is divergent; rigorous Bekenstein-type formulations use suitably subtracted entropy and energy-related quantities.

Casini’s *Relative entropy and the Bekenstein bound*, [arXiv:0804.2182](https://arxiv.org/abs/0804.2182), DOI [10.1088/0264-9381/25/20/205021](https://doi.org/10.1088/0264-9381/25/20/205021), is directly relevant. [arxiv.org](https://arxiv.org/pdf/0804.2182?utm_source=chatgpt.com)

My replacement for Claude’s statement is:

> Relativistic causal structure is among the premises of established entropy-bound arguments. This prevents using those arguments as an independent derivation of that structure. It does not establish that finite \(c\) alone causes finite capacity.

### 1.4 Lieb–Robinson supports a repaired claim, with important qualifications

Lieb–Robinson results concern specified local dynamics: finite-range or sufficiently rapidly decaying interactions, controlled interaction strengths, and suitable spatial geometry.

A representative form is

\[
\|[A_X(t),B_Y]\|
\leq
C\|A_X\|\|B_Y\|
e^{-\mu[d(X,Y)-v_{\rm LR}|t|]}.
\]

Here \(A_X,B_Y\) are observables supported in separated regions, \(d(X,Y)\) is their separation, and \(v_{\rm LR}\) is a model-dependent propagation-bound velocity. The constants \(C,\mu\) depend on the bound and model.

The original reference is Lieb and Robinson, *The finite group velocity of quantum spin systems*, DOI [10.1007/BF01645779](https://doi.org/10.1007/BF01645779). [www-thphys.physics.ox.ac.uk](https://www-thphys.physics.ox.ac.uk/talks/CMTjournalclub/sources/LR.pdf?utm_source=chatgpt.com)

Three distinctions matter:

1. **A finite mean-energy quantum speed limit is not the same as a uniform bound on local interaction strengths.** One cannot substitute the ML theorem for all the hypotheses of a Lieb–Robinson theorem.
2. **The usual cone has exponentially small tails.** It is not generally an exactly zero-influence region outside a sharp relativistic light cone. Bravyi, Hastings, and Verstraete explicitly characterize this effective cone in DOI [10.1103/PhysRevLett.97.050401](https://doi.org/10.1103/PhysRevLett.97.050401). [Phys. Rev. Lett.](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.97.050401?utm_source=chatgpt.com)
3. **The bound need not equal an attained propagation speed**, let alone a speed shared by every particle species and every inertial observer.

Finite local state dimension is also not universally necessary. Lieb–Robinson results extend to some infinite-dimensional local systems under suitable interaction conditions; see Nachtergaele and Sims, [arXiv:1004.2086](https://arxiv.org/abs/1004.2086). [arxiv.org](https://arxiv.org/pdf/1004.2086?utm_source=chatgpt.com)

Thus the strongest established connection is between **local interaction structure and propagation constraints**. Finite information capacity alone is not doing the essential work.

### 1.5 Nonrelativistic QM is a useful counterexample—but specify what it counters

Claude is right that a quantum speed limit does not by itself imply a spatial light cone.

For a free nonrelativistic particle,

\[
E(p)=\frac{p^2}{2m},
\qquad
v_g=\frac{\partial E}{\partial p}=\frac{p}{m}.
\]

There is no universal upper group velocity. Initially localized free Schrödinger wavefunctions also spread outside their original support immediately. Hegerfeldt discusses this in *Instantaneous Spreading and Einstein Causality in Quantum Theory*, [arXiv:quant-ph/9809030](https://arxiv.org/abs/quant-ph/9809030). [arxiv.org](https://arxiv.org/abs/quant-ph/9809030?utm_source=chatgpt.com)

However, continuum nonrelativistic QM does not satisfy all the assumptions of a finite-dimensional, uniformly bounded, short-range lattice model. It therefore does not refute the properly stated Lieb–Robinson result.

Also, wavefunction tails should not be equated automatically with operational faster-than-light signaling in relativistic QFT; the relationship is subtler.

**My own cleaner counterexample to the two-premise claim** is a pair of qubits at separation \(L\), coupled directly by

\[
H=\hbar g
\left(
|10\rangle\langle01|
+
|01\rangle\langle10|
\right),
\]

where \(g\) is a finite interaction frequency.

This system has finite information capacity and a finite energy scale. An excitation transfers from one qubit to the other in

\[
t_{\rm transfer}=\frac{\pi}{2g}.
\]

That time is independent of \(L\), so the transfer speed is

\[
v_{\rm transfer}=\frac{2gL}{\pi},
\]

with no distance-independent upper limit as \(L\) is increased.

The deliberately missing assumption is geometric locality: the model permits direct coupling across arbitrary separation. This example demonstrates why **finite capacity plus finite rate does not suffice**. A restriction on how far interactions reach is a substantive additional premise.

### 1.6 Lorentz symmetry and the QCA route: promising, but not automatic

A finite propagation cone in one reference frame does not establish Lorentz transformations. A model can have a preferred rest frame and finite disturbance speeds.

In the Ignatowski-style approach, represented by Lévy-Leblond’s *One more derivation of the Lorentz transformation*, additional assumptions about inertial-frame equivalence, homogeneity, isotropy, transformation-group structure, and causality constrain the transformations. The Galilean limit remains among the possibilities.

Reference: DOI [10.1119/1.10490](https://doi.org/10.1119/1.10490). [web.physics.utah.edu](https://web.physics.utah.edu/~lebohec/P3740/levy-leblond_ajp_44_271_76.pdf?utm_source=chatgpt.com#page=1)

But “the relativity principle must always be an independent input” is too strong.

D’Ariano and Perinotti construct automata satisfying unitarity, locality, homogeneity, discrete isotropy, and minimality, and recover low-energy free Dirac dynamics **without initially postulating the relativity principle**. Their result is [arXiv:1306.1934](https://arxiv.org/abs/1306.1934), DOI [10.1103/PhysRevA.90.062106](https://doi.org/10.1103/PhysRevA.90.062106). [arxiv.org](https://arxiv.org/abs/1306.1934?utm_source=chatgpt.com)

There are important limits to what this establishes:

- Ordinary relativistic behavior is recovered in an appropriate low-energy regime.
- Assigning physical dimensions still requires a lattice-length/time-step calibration.
- Their paper explicitly distinguishes the microscopic causal speed from the low-energy relativistic speed; in its three-dimensional construction, the former is \(\sqrt3\) times the latter. [arxiv.org](https://arxiv.org/html/1306.1934v2?utm_source=chatgpt.com)

A later paper by Bisio, D’Ariano, and Perinotti explicitly invokes the relativity principle to identify changes of observer with symmetries of the dynamics, recovering ordinary Lorentz symmetry at low energies and a nonlinear deformation at higher energies: [arXiv:1503.01017](https://arxiv.org/abs/1503.01017), DOI [10.1103/PhysRevA.94.042120](https://doi.org/10.1103/PhysRevA.94.042120). [arxiv.org](https://arxiv.org/abs/1503.01017?utm_source=chatgpt.com)

**My verdict:** relativity must be imposed or demonstrated to emerge. Locality and a rate limit do not establish it by themselves. A QCA is a viable way to investigate emergence, but removing the symbol \(c\) from a microscopic update rule is not yet a derivation of the observed universal causal structure.

### 1.7 “Linear excluded; quadratic survives” needs a particle sector and a model

This statement is acceptable only after narrowing it substantially.

A common photon-propagation parametrization is

\[
v_g(E)\simeq
c\left[
1-s\frac{n+1}{2}
\left(\frac{E}{E_{{\rm QG},n}}\right)^n
\right],
\]

where \(n=1\) or \(2\), \(s=+1\) denotes the subluminal case, and \(E_{{\rm QG},n}\) is the suppression scale. This is a particular family of modified dispersion relations.

As a representative result, the LHAASO collaboration’s analysis of GRB 221009A gives these 95% confidence lower limits in its full-text summary:

| Photon dispersion model | Subluminal | Superluminal |
|---|---:|---:|
| Linear, \(E_{{\rm QG},1}\) | \(1.0\times10^{20}\) GeV | \(1.1\times10^{20}\) GeV |
| Quadratic, \(E_{{\rm QG},2}\) | \(6.9\times10^{11}\) GeV | \(7.0\times10^{11}\) GeV |

These are limits within the analysis’s emission-profile and propagation assumptions. Reference: [arXiv:2402.06009](https://arxiv.org/abs/2402.06009), DOI [10.1103/PhysRevLett.133.071501](https://doi.org/10.1103/PhysRevLett.133.071501). [arxiv.org](https://arxiv.org/html/2402.06009v3?utm_source=chatgpt.com)

A newer, method-dependent DisCan analysis reports a quadratic subluminal limit of \(10^{13}\) GeV: Xi and Shu, [arXiv:2508.00656](https://arxiv.org/abs/2508.00656). That remains far below the Planck energy, of order \(10^{19}\) GeV. [arxiv.org](https://arxiv.org/abs/2508.00656?utm_source=chatgpt.com)

The defensible conclusion is:

> Order-one linear Planck-suppressed photon dispersion is strongly constrained by these timing observations. Quadratic Planck-suppressed photon dispersion remains beyond their sensitivity.

But this does **not** establish that every linear violation is excluded or every quadratic violation survives. Arbitrarily small linear coefficients remain possible. Other particle sectors and observables impose different constraints.

For example, Maccione and colleagues constrain certain dimension-six proton/pion Lorentz-violating operators well below their naïve Planck-suppressed strengths, within a specified effective-field-theory and cosmic-ray model: [arXiv:0902.1756](https://arxiv.org/abs/0902.1756), DOI [10.1088/1475-7516/2009/04/022](https://doi.org/10.1088/1475-7516/2009/04/022). [arxiv.org](https://arxiv.org/abs/0902.1756?utm_source=chatgpt.com)

**“Quadratic” is not a general safe category for a proposed theory.**

### 1.8 Claude’s SI point confuses a number with a physical relationship

The exact SI value

\[
c=299\,792\,458\ {\rm m\,s^{-1}}
\]

dates to the **1983** definition of the metre. The 2019 SI revision retained that value; it did not originate its exactness. The primary source is the 17th CGPM’s Resolution 1, DOI [10.59161/CGPM1983RES1E](https://doi.org/10.59161/CGPM1983RES1E). [BIPM](https://www.bipm.org/en/committees/cg/cgpm/17-1983/resolution-1?utm_source=chatgpt.com)

Two questions must remain distinct:

- **Why that numeral in metres per second?** This depends on the units.
- **Why does a physical limiting speed coincide with vacuum photon propagation, and why do different matter systems share the same relativistic structure?** These are physical questions.

For example,

\[
\frac{v_{\rm fundamental}}{c_{\rm photon}}=1
\]

is a dimensionless assertion. Choosing metres and seconds cannot make it true.

Thus Claude is right to reject the SI numeral as a fundamental explanatory target, but wrong if that dismisses the physical problem of explaining a common invariant speed.

### 1.9 Gemini’s “bandwidth congestion” does not yet explain time dilation

The proposal would need to derive, for inertial motion in flat spacetime,

\[
\frac{d\tau}{dt}
=
\sqrt{1-\frac{v^2}{c^2}},
\]

where \(\tau\) is proper time along the moving clock’s worldline and \(t\) is the comparison frame’s coordinate time.

A resource budget alone does not select this square-root relationship. Different assumptions about how resources are divided can produce different slowdown laws. Choosing a quadratic budget specifically to reproduce the Lorentz factor adds the mathematical structure that requires explanation.

The model would also need to recover:

- the same relativistic behavior for different clock mechanisms;
- reciprocal inertial-frame descriptions;
- the correct relation between clock comparison and simultaneity;
- ordinary local clock behavior when measured in the clock’s own rest frame.

“Congestion” ordinarily suggests dependence on workload or a preferred processing frame. Those features would need explicit treatment.

There is a precise experimental target: Chou and colleagues measured motion-related clock shifts at speeds of several metres per second, as well as gravitational shifts from sub-metre height changes. See *Optical Clocks and Relativity*, DOI [10.1126/science.1192720](https://doi.org/10.1126/science.1192720). [tf.nist.gov](https://tf.nist.gov/general/pdf/2447.pdf?utm_source=chatgpt.com)

**I would retain bandwidth congestion as a possible modeling intuition. I would not record it as an established mechanism or a consequence of Bekenstein plus Margolus–Levitin.**

## 2. The strongest CosmicFirewall claim that survives

I would formulate it this way:

> **CosmicFirewall investigates whether a specified dynamics of locally interacting quantum information can produce a finite propagation cone and a common effective relativistic causal structure. Finite interaction range and controlled update dynamics can establish propagation constraints. Identifying their observable low-energy limit with \(c\), and recovering universal clock behavior and Lorentz symmetry, remain additional model-building requirements.**

That survives the objections. The original implication

\[
\text{finite capacity}+\text{finite rate}
\Longrightarrow
\text{finite universal }c
\]

does not.

### A concrete conditional result is available

Consider a hypothetical discrete model with:

- a finite local Hilbert-space dimension \(d_{\rm cell}\);
- \(N\) cells in a finite region;
- spatial step length \(a\);
- a nonzero update interval \(\tau\);
- a rule that propagates influence by at most \(r\) lattice steps per update.

Its maximum distinguishable classical storage capacity is bounded by

\[
I_{\rm region}\leq N\log_2d_{\rm cell}.
\]

After \(n\) updates, influence cannot have travelled farther than \(nra\). Consequently,

\[
\boxed{
v_{\rm front}\leq\frac{ra}{\tau}
}.
\]

This is an actual finite-propagation statement. Its proof is simply repeated application of the locality rule.

But it exposes exactly where the result comes from: **finite spatial reach per update and a nonzero time per update**. Finite capacity is a separate property of the model.

Nor does this automatically establish:

\[
v_{\rm front}=c_{\rm photon},
\]

or that all low-energy excitations share the same limiting speed. Those require analysis of the dynamics.

For continuous-time Hamiltonian models, the analogous starting point is a Lieb–Robinson bound, with its effective-cone qualification. This separates two mathematically different constructions rather than treating “QCA/Lieb–Robinson” as a single theorem.

### What would make the project a substantive contribution?

The next scientific result would need to come from a defined model. Four requirements stand out:

1. **Specify the dynamics.** Give the cells or observables, interaction graph, update operator or Hamiltonian, and physical interpretation of the scales.
2. **Derive the observable propagation law.** Calculate dispersion, anisotropy, and which excitations approach which limiting speeds.
3. **Recover relativistic universality.** Explain why clocks and interacting matter share the appropriate effective geometry, rather than having unrelated speeds or an observable preferred frame.
4. **Derive an empirical distinction or a new theorem.** Establish something beyond the already known existence of propagation bounds in local quantum systems.

Interactions are a substantial part of requirement 3. A microscopic preferred frame can generate much larger low-energy violations through quantum corrections unless protected by a mechanism. Collins and colleagues discuss this issue in [arXiv:gr-qc/0403053](https://arxiv.org/abs/gr-qc/0403053), DOI [10.1103/PhysRevLett.93.191301](https://doi.org/10.1103/PhysRevLett.93.191301). It is a challenge to particular constructions, not a proof that every discrete model fails. [arxiv.org](https://arxiv.org/abs/gr-qc/0403053?utm_source=chatgpt.com)

Bekenstein and Margolus–Levitin can then serve as consistency constraints or results to recover in the appropriate regime. They should not be presented as having already supplied the microscopic locality rule, the universal clock, or the invariant causal speed.

The surviving project is therefore **a conditional mechanism to investigate through explicit dynamics**. It is not yet a proof that finite information capacity makes finite \(c\) ontologically necessary. Instantaneous communication, by itself, would not force local evolution to become instantaneous or erase temporal ordering.

## 3. Is there one testable prediction with a clear null outcome?

**There is no distinctive, quantitative CosmicFirewall prediction yet from the stated premises.**

A finite propagation cone is compatible with many different dispersion relations and symmetry structures. The premises do not fix an energy-dependent photon delay, polarization effect, gravitational-wave echo, or workload-dependent clock shift.

The distinction matters: an idea can suggest a category of observations without predicting a result.

### One possible future test—conditional on a completed model

Suppose a specified update rule actually predicts a fixed, nonzero coefficient \(\beta_*\) in

\[
v_g(E)=c\left[1-\beta_*E^2\right],
\]

where \(\beta_*\) has units of inverse energy squared.

Under the usual cosmological propagation assumptions, the leading additional arrival-time difference would be

\[
\Delta t_{\rm prop}
=
\beta_*(E_h^2-E_l^2)
\int_0^z
\frac{(1+z')^2}{H(z')}\,dz'.
\]

Here \(E_h,E_l\) are the observed photon energies, \(z\) is source redshift, and \(H(z)\) is the expansion rate. The cosmological factor is treated by Jacob and Piran in [arXiv:0712.2170](https://arxiv.org/abs/0712.2170), DOI [10.1088/1475-7516/2008/01/031](https://doi.org/10.1088/1475-7516/2008/01/031). The coefficient here is defined directly in the group-velocity law. [arxiv.org](https://arxiv.org/pdf/0712.2170?utm_source=chatgpt.com)

**Clear null outcome:** after accounting for intrinsic source emission lags, a predeclared analysis finds the propagation coefficient consistent with zero, with a confidence interval that excludes the model’s predicted \(\beta_*\).

That would reject the specified completion. If the coefficient can instead be adjusted arbitrarily close to zero after each null result, the observation only constrains a free parameter.

At present, CosmicFirewall has not supplied that update rule or fixed coefficient. A non-detection could falsify such a future model; it could not, by itself, falsify every theory built from finite local information processing.