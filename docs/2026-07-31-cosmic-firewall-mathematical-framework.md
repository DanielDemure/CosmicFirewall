# Cosmic Firewall: Mathematical Framework & Ontological Argument

Subtitle: Why the speed of light must be finite, from a systems-engineering perspective

Author: Daniel Demure  
Baseline date: 2026-07-31  
Repository baseline: v0.2 working hypothesis  
Epistemic status: open, conceptual, falsifiable, and explicitly not a completed derivation of the numerical value of `c`

Note (2026-12-05, PR #27): The public wording of the research question is now in the README. The historical text is left unchanged.

*Superseded: see README wording (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*

## Abstract

The Cosmic Firewall hypothesis proposes that the speed of light, `c`, is not merely a kinematic speed limit imposed by special relativity, but the maximum information-processing rate, clock rate, or frame-rate constraint of the universe itself.

This document presents a mathematical and ontological baseline for that claim by synthesizing three established physical bounds:

- the Bekenstein bound,
- the Margolus-Levitin theorem,
- Bremermann's limit.

The argument is not that these bounds algebraically derive the numerical value of `c`. They already contain `c`, directly or indirectly, so such a derivation would be circular. The claim is narrower: finite information capacity, finite update speed, and coherent causal order require a finite synchronization factor between spatial and temporal scale. The Cosmic Firewall hypothesis interprets the observed invariant speed `c` as that synchronization factor, while leaving open the harder problem of why this specific numerical value is selected.

If the maximum propagation/update constraint were infinite, the universe would not merely become faster. It would lose ordered causal structure. The resulting state is called the Ontological Singularity: a hypothetical state in which all quantum possibilities decohere simultaneously, collapsing the distinction between before and after and making coherent observer-experience impossible.

## 1. Foundational Bounds

Three physical results constrain information storage and processing from different directions.

### 1.1 Bekenstein Bound: Spatial Information Capacity

The Bekenstein bound gives an upper limit on the entropy or information that can be contained in a finite region of space with total energy `E` and characteristic radius `R`.

In bits:

```math
I \leq \frac{2 \pi R E}{\hbar c \ln 2}
```

where:

- `I` is information content in bits,
- `R` is the characteristic radius of the system,
- `E` is total energy,
- `hbar` is the reduced Planck constant,
- `c` is the speed of light,
- `ln 2` converts nats to bits.

In holographic form, using the Planck length `l_P` and boundary area `A`:

```math
I \leq \frac{A}{4 l_P^2 \ln 2}
```

Physical meaning: a finite spatial region cannot encode infinite information. The bound scales with surface area rather than volume, suggesting that information in physical reality is constrained holographically.

References:

- Bekenstein, J. D. (1973). "Black holes and entropy." Physical Review D, 7(8), 2333-2346.
- Bekenstein, J. D. (1981). "Universal upper bound on the entropy-to-energy ratio for bounded systems." Physical Review D, 23(2), 287-298.

### 1.2 Margolus-Levitin Theorem: Temporal Processing Speed

The Margolus-Levitin theorem limits how fast a quantum system with average energy above its ground state can evolve into an orthogonal, distinguishable state.

```math
\nu_{\max} \leq \frac{2 E}{\pi \hbar}
```

where:

- `nu_max` is the maximum rate of orthogonal state transitions,
- `E` is average energy above the ground state,
- `hbar` is the reduced Planck constant.

Physical meaning: a physical system has a finite maximum update rate. This is the temporal complement to Bekenstein's spatial information bound.

References:

- Margolus, N. and Levitin, L. B. (1998). "The maximum speed of dynamical evolution." Physica D: Nonlinear Phenomena, 120(1-2), 188-195.

### 1.3 Bremermann's Limit: Computational Capacity Per Mass

Bremermann's limit expresses a maximum computational rate for a self-contained material system in terms of mass:

```math
R_{\max} \sim \frac{m c^2}{h}
```

or, using the Margolus-Levitin convention:

```math
R_{\max} \leq \frac{2 m c^2}{\pi \hbar}
```

Physical meaning: a finite mass-energy system cannot compute arbitrarily fast. The limit combines mass-energy equivalence with quantum speed limits.

References:

- Bremermann, H. J. (1962). "Optimization through evolution and recombination." In Self-Organizing Systems 1962.
- Lloyd, S. (2000). "Ultimate physical limits to computation." Nature, 406, 1047-1054.

## 2. The Synchronization Problem

The key question is not whether each bound exists independently. The key question is what keeps spatial capacity, temporal processing, and causal propagation mutually consistent inside one physical system.

Consider a region with:

- information capacity `I_max`,
- processing rate `R_ops`,
- characteristic radius `R`,
- maximum propagation velocity `v_max`.

A simple causal-coherence requirement is:

```math
T_{\text{process}} = \frac{I_{\max}}{R_{\text{ops}}}
\geq
T_{\text{cross}} = \frac{R}{v_{\max}}
```

If processing outruns propagation, local regions can update faster than causal coordination can occur across the system. In systems terms, the universe would be writing state faster than its own consistency protocol can synchronize it.

This inequality is not yet the final formal theory. It is the baseline synchronization constraint that future work must sharpen.

## 3. What Happens If the Propagation Limit Is Infinite?

If `v_max` were infinite, all regions could in principle update or correlate without sequential delay. The Cosmic Firewall hypothesis argues that this would not merely remove inconvenience. It would erase the operational distinction between:

- before and after,
- local and distant,
- cause and effect,
- pending possibility and decohered actuality.

This is the Ontological Singularity: a hypothetical state in which all quantum possibilities decohere simultaneously rather than through ordered causal frames.

The systems analogy is deliberate, but it is a heuristic scaffold rather than a derivation. Distributed systems without synchronization do not become more coherent because communication latency disappears; without ordering semantics, they risk race conditions, state corruption, and undefined global behavior. The Cosmic Firewall hypothesis asks whether physical reality has an analogous causal ordering constraint.

## 4. The Role of `c` as Synchronization Factor

Planck units reveal the structural role of `c`.

```math
l_P = \sqrt{\frac{\hbar G}{c^3}}
```

```math
t_P = \sqrt{\frac{\hbar G}{c^5}}
```

Their ratio is:

```math
\frac{l_P}{t_P} = c
```

This is not a derivation of `c`. It is an algebraic identity showing that `c` is structurally embedded as the ratio between the smallest physically meaningful spatial and temporal scales in the Planck-unit system.

The Cosmic Firewall interpretation is:

- `l_P` acts as a minimal meaningful spatial scale,
- `t_P` acts as a minimal meaningful temporal scale,
- `c = l_P / t_P` acts as the pixel-to-frame-rate ratio of physical reality.

## 5. The Circularity Problem

The framework explicitly acknowledges the circularity issue.

One cannot derive `c` from Bremermann's limit, because Bremermann's limit already contains `c` through `E = mc^2`. The Bekenstein bound also contains `c`. Planck units contain `c` by construction.

Therefore, this framework does not claim:

> We algebraically derive the numerical value of `c` from existing bounds.

It claims:

> A coherent causal universe with finite information capacity and finite update speed requires a finite spatial-temporal synchronization factor. In our universe, that factor is `c`.

*Superseded: see README wording (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*

This shifts the claim from algebraic derivation to ontological necessity.

## 6. Ontological Necessity, Not Numerical Derivation

The core argument:

1. Physical systems have finite information capacity.
2. Physical systems have finite update rates.
3. Coherent causal order requires that updates be sequentially ordered across finite spatial extension.
4. Sequential causal order requires a finite ratio between spatial and temporal scale.
5. That ratio is physically represented by `c`.

Conclusion: some finite synchronization factor is a necessary condition for coherent causal reality. The hypothesis identifies the observed invariant speed `c` as the physical expression of that factor, while treating the exact value problem as open.

*Superseded: see README wording (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*

This is analogous to how special relativity postulates invariant `c`. Cosmic Firewall proposes an ontological reason for that postulate: a universe without finite throttling would not produce a stable classical world in which observers can experience ordered causality.

## 7. Sequential Decoherence as Frame Rate

The hypothesis proposes that decoherence should be interpreted not as globally instantaneous collapse, but as a sequentially constrained process.

Within this framing:

- decoherence occurs at a maximum rate governed by `c`,
- each physical "frame" is bounded by Planck-scale spatial and temporal constraints,
- the flow of time is the ordered sequence of physically resolved frames,
- time dilation acts as a throttling protocol that prevents local information overload.

This is an interpretive claim. It requires a more precise model of measurement and decoherence before it can become a mature mathematical theory.

## 8. Entanglement and the No-Communication Theorem

Quantum entanglement raises an immediate objection: entangled systems display non-local correlations.

The response is that entanglement does not transmit usable classical information faster than `c`. The no-communication theorem prevents superluminal signaling through entanglement alone. Measurement outcomes are correlated but not controllably message-bearing without a classical channel.

Within the Cosmic Firewall framework:

- entanglement describes correlation structure in the quantum substrate,
- `c` restricts usable classical information transfer,
- `c` also restricts the sequential decoherence pathway by which quantum possibility becomes stable classical experience.

Analogy: database records can be relationally linked without performing a query. But extracting a usable result requires processing. Entanglement is the join structure; `c` constrains the query speed into classical reality.

## 9. Extended Interpretive Context: Demure Laws of Information Dynamics

The Cosmic Firewall can be situated inside the broader Demure Laws of Information Dynamics. This section is interpretive context, not part of the core physics claim:

1. Information is conserved, not created.
2. Perfect information is impossible for any embedded observer.
3. Systems require throttling to maintain coherence.
4. Agency requires causal sandboxing.

Cosmic Firewall provides a candidate physical mechanism for Law 3: `c` is interpreted as the throttle that prevents ontological collapse and preserves the causal arena in which agency can operate.

## 10. Candidate Falsifiability Directions

A useful hypothesis must expose itself to failure. This baseline proposes three candidate test families. These are not yet mature predictions; each requires quantitative parameterization before it can function as a strict falsification test.

### 10.1 Candidate Direction: Gravitational Wave Dispersion

Candidate prediction: high-frequency gravitational waves from black hole mergers may exhibit dispersion anomalies, or frequency-dependent propagation behavior, due to information-density constraints beyond standard general relativity.

Rationale: if `c` functions as an information-processing throttle, regions of extreme information density may create measurable propagation signatures.

Test path:

- compare merger/ringdown signals against standard GR dispersion expectations,
- prioritize high-information-density regimes near compact objects,
- use current constraints and future LISA-era data to bound the hypothesis.

Null result: no dispersion beyond standard GR weakens this prediction.

Important constraint: this prediction must be checked against existing strong constraints on Lorentz invariance and gravitational-wave propagation speed.

### 10.2 Candidate Direction: Non-Random Decoherence Patterns

Candidate prediction: systems approaching extreme informational density may show structured deviations in decoherence behavior, such as clustering or threshold effects, rather than perfectly scale-free randomness.

Rationale: if decoherence is sequentially throttled, then high-density quantum systems may reveal bottleneck signatures.

Test path:

- monitor high-qubit-density quantum systems,
- search for statistically significant threshold-correlated decoherence patterns,
- compare against Born-rule-compliant null models.

Null result: decoherence remains standard across relevant scales.

### 10.3 Extended Speculation: Quantum Veto Mechanism

Candidate prediction: if agency depends on a quantum-biological veto channel, then specific tubulin-binding anesthetics may impair executive inhibition differently from sedatives that act through more classical synaptic mechanisms.

Rationale: the Demure Fulcrum framework proposes that consciousness navigates possibility through a veto-like window rather than generating choices ex nihilo.

Test path:

- compare go/no-go and executive inhibition tasks,
- compare tubulin-binding and non-tubulin-binding compounds,
- separate selective executive-veto impairment from general cognitive impairment.

Epistemic status: this is the most speculative extension and is not required for the core Cosmic Firewall claim. It should remain separate from the main physics argument until stronger biological evidence exists.

## 11. What Can Be Shown Mathematically

The current mathematical baseline can show:

- `l_P / t_P = c` as a structural identity.
- Bekenstein, Margolus-Levitin, and Bremermann jointly constrain capacity, update rate, and computation.
- These bounds cannot derive `c` without circularity.
- A causal-coherence inequality can express why processing and propagation must remain mutually consistent.
- A finite synchronization factor is necessary for ordered causal experience.
  *Superseded: see README wording (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*
- Identifying the exact observed value of `c` as the selected synchronization factor remains an open problem.

## 12. What Cannot Be Shown Yet

The current baseline cannot yet show:

- the exact numerical value of `c` from deeper first principles,
- a fully formal mathematical definition of the Ontological Singularity,
- a complete quantum measurement/decoherence model,
- a complete derivation of Lorentz invariance from information-processing assumptions,
- validated biological evidence for the Demure Fulcrum extension.

These gaps should be tracked openly as issues rather than hidden.

## 13. Epistemic Stance

This framework is presented as:

- an interpretive synthesis,
- a mathematical scaffolding attempt,
- a falsifiable working hypothesis,
- an invitation for critique.

It is not presented as settled physics.

Consistent with the Law of Incompleteness, the framework acknowledges that absolute truth about the nature of `c` may be inaccessible from within the system governed by `c`. The goal is not final certainty. The goal is a better approximation.

## 14. References

Foundational physics:

- Einstein, A. (1905). "Zur Elektrodynamik bewegter Korper." Annalen der Physik, 17, 891-921.
- Bekenstein, J. D. (1973). "Black holes and entropy." Physical Review D, 7(8), 2333-2346.
- Bekenstein, J. D. (1981). "Universal upper bound on the entropy-to-energy ratio for bounded systems." Physical Review D, 23(2), 287-298.
- Margolus, N. and Levitin, L. B. (1998). "The maximum speed of dynamical evolution." Physica D: Nonlinear Phenomena, 120(1-2), 188-195.
- Bremermann, H. J. (1962). "Optimization through evolution and recombination." In Self-Organizing Systems 1962.

Physics of information:

- Landauer, R. (1961). "Irreversibility and heat generation in the computing process." IBM Journal of Research and Development, 5(3), 183-191.
- Lloyd, S. (2000). "Ultimate physical limits to computation." Nature, 406, 1047-1054.
- Lloyd, S. (2002). "Computational capacity of the universe." Physical Review Letters, 88(23), 237901.

Quantum mechanics and entanglement:

- Peres, A. (1978). "On the existence of quantum correlations lacking a joint probability distribution." Letters in Mathematical Physics, 2(6), 439-442.
- Wootters, W. K. and Zurek, W. H. (1982). "A single quantum cannot be cloned." Nature, 299, 802-803.

Consciousness and quantum biology:

- Hameroff, S. and Penrose, R. (2014). "Consciousness in the universe: A review of the Orch OR theory." Physics of Life Reviews, 11(1), 39-78.

Fine-tuning and anthropic reasoning:

- Rees, M. (1999). Just Six Numbers: The Deep Forces That Shape the Universe. Basic Books.
- Barrow, J. D. and Tipler, F. J. (1986). The Anthropic Cosmological Principle. Oxford University Press.

Related work:

- 't Hooft, G. (1993). "Dimensional reduction in quantum gravity." arXiv:gr-qc/9310026.
- Susskind, L. (1995). "The world as a hologram." Journal of Mathematical Physics, 36(11), 6377-6396.

## Appendix A: Glossary

Ontological Singularity: a hypothetical state in which all quantum possibilities decohere simultaneously due to an infinite information-processing/update rate, destroying causal ordering and coherent observer-experience.

Sequential Decoherence: the proposed process by which quantum possibilities resolve into definite states through ordered, finite-rate updates.

Throttling Protocol: the systems-engineering interpretation of `c` as the finite constraint that prevents information-processing overload.

Demure Fulcrum: a proposed extension in which conscious agency operates through a veto-like quantum-biological window inside the causal sandbox maintained by the Cosmic Firewall.

Frame Rate of Reality: shorthand for the maximum update-rate interpretation of physical time, approximately one Planck interval per frame in the most speculative version of the hypothesis.

## Appendix B: Discussion Challenges

Circular derivation: the framework does not derive `c` algebraically from bounds that already contain `c`; it argues for finitude as a causal-coherence condition.

Entanglement: the no-communication theorem prevents entanglement from transmitting usable classical information faster than `c`.

Arbitrary value: the baseline explains why the synchronization factor must be finite, not why the measured numerical value of `c` has its exact value.

*Superseded: see README wording (PR #27). The claim that coherent causal order (or the relativity principle) alone requires a finite invariant speed is withdrawn (Pauli P2).*

Unit conventionality: SI values are conventional, but the Planck ratio `l_P / t_P = c` reflects a structural relationship among fundamental constants.

## License and Open Science Note

This work is published as an open working hypothesis under the principles of open science and #nomoresecrets. It is available for critique, extension, and revision under the repository license.

The author is a systems researcher, not a theoretical physicist. The framework stands on existing work by Einstein, Bekenstein, Margolus, Levitin, Bremermann, Lloyd, Landauer, and others, and attempts to synthesize their work into a systems-level architectural perspective.
