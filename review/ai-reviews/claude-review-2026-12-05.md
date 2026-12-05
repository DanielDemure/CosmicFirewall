# Claude review of CosmicFirewall (verbatim capture)

- Source: https://claude.ai/chat/7f0f3dce-be5c-4bbf-8ca8-9e800eb856da
- Captured: Daniel pasted the answer into Mario's chat on 2026-12-05 at about 21:59 Europe/Amsterdam
- Prompt: the same blind review prompt Mario sent in t174s786 (reproduced below)

## User prompt

You are an independent, critical physics reviewer. Please assess the open research project CosmicFirewall: https://github.com/DanielDemure/CosmicFirewall

Its core idea: the speed of light c is finite because physical reality has a finite information capacity (Bekenstein bound) and a finite update rate (Margolus-Levitin / Bremermann), which together require a finite "synchronization factor" between space and time.

Key formulas in the repo:
- T_process = I_max / R_ops >= T_cross = R / v_max
- Margolus-Levitin: nu_max <= 2E/(pi*hbar)
- Bekenstein in bits: N_max <= 2*pi*R*E/(hbar*c*ln2)
- Ratio: nu_max/N_max ~ c*ln2/(pi^2*R)
- With bit spacing d ~ R/N^(1/3), "v_max scales with c up to prefactors"

Please answer each point separately and label each conclusion as proven, plausible, speculative or does not hold:
1. Is T_process >= T_cross dimensionally and logically sound? What exactly follows from it: an upper bound on speed, a lower bound, or nothing?
2. Is the reasoning circular, given that c already appears in the Bekenstein bound and in E = mc^2?
3. Can a finite update rate give Lorentz invariance and exactly c, or only "some finite maximum speed"? Which extra assumption would be needed (e.g. the relativity principle, a preferred frame)?
4. Which concrete, falsifiable prediction could this framework make, with an order of magnitude and a null criterion? Check it against existing constraints (e.g. Fermi-LAT photon dispersion, GW170817).
5. Which existing theories already cover this ground (causal sets, Lieb-Robinson bounds, quantum cellular automata, etc.), and what, if anything, is new here?
6. The single strongest objection, and the single most promising direction.

Rules: cite only sources you are certain exist, with authors, year and journal or arXiv ID. If you're unsure of a reference or number, say so instead of guessing. Be blunt; don't be polite at the expense of accuracy.

## Claude answer

I'll read the repository first, then assess each point against the published literature.

Scope. I could read only the README. hypothesis.md was blocked by a rate limit on the fetch service (not by GitHub), and formalization/ is off-limits to crawlers. So the formulas are assessed as you quoted them. The README itself disclaims any non-circular derivation of c's numerical value, which is the right disclaimer, but the problems go deeper than that.

Overall verdict: the algebra is correct, but the argument does not explain why c is finite. It takes c as an input through the Bekenstein bound and returns it as an output. What remains is a known observation (Lloyd 2000) in new vocabulary.

1. Is T_process ≥ T_cross sound, and what follows?

- Dimensions: proven fine. Bits divided by bits per second is seconds, and R/v is seconds.
- Your ratio: proven correct. ν_max/N_max = [2E/(πħ)]·[ħc ln2/(2πRE)] = c ln2/(π²R). E and ħ cancel, so T_process = π²R/(c ln2) ≈ 14.2 R/c.
- What follows: a lower bound, not an upper bound. Substituting gives v_max ≥ R·ν_max/N_max = (ln2/π²)c ≈ 0.07c. The inequality says signals must be at least that fast, and says nothing about a maximum.
- The step itself: does not hold as a derivation. There are three gaps:
  - I_max and ν_max are both upper bounds. A ratio of two upper bounds constrains no actual system unless both are saturated at once, which happens only for black holes.
  - The direction of the inequality is postulated, not derived. No reason is given why processing must take longer than crossing.
  - Margolus-Levitin counts transitions of the whole system between orthogonal states. Treating that as "bit operations per second" spread over N bits is an interpretation (Lloyd's), not a theorem.
- The spacing step: does not hold. With d ~ R/N^(1/3), the two natural readings give:
  - parallel updating: v ~ d·ν/N = c ln2/(π²N^(1/3)), which goes to zero as N grows;
  - serial updating: v ~ d·ν = c ln2·N^(2/3)/π², which diverges.
  Neither "scales with c up to prefactors" unless the prefactor hides N. Volume packing (N^(1/3)) also contradicts the area scaling that Bekenstein saturation implies. The result is dimensional analysis: c is the only velocity among the inputs, so it is the only velocity that can come out.

2. Is it circular?

Yes: proven circular.

- Margolus-Levitin is clean. It is non-relativistic quantum mechanics with no c.
- All the c in the result comes from the Bekenstein bound. That bound is derived from black-hole thermodynamics (Bekenstein 1981, Phys. Rev. D 23, 287) or relativistic QFT (Casini 2008, Class. Quantum Grav. 25, 205021).
- E = mc² is a secondary issue. You can treat E as primitive, and it cancels anyway.
- The inference actually runs the other way. Write the bound in terms of mass: N ≤ 2πRmc/(ħ ln2). As c → ∞ the bound disappears. Finite information capacity is therefore a consequence of finite c (plus ħ, plus G for the holographic version), not a cause of it.
- A counterexample to the weaker claim "finite capacity plus finite rate implies finite speed": non-relativistic quantum mechanics obeys Margolus-Levitin and has no maximum signal speed. You also need locality of interactions, and then you get a Lieb-Robinson velocity that depends on the model and is not universal.

3. Lorentz invariance and exactly c?

- Finite update rate plus locality gives some finite maximum speed: proven. This is the Lieb-Robinson bound, or strict causality in quantum cellular automata.
- It gives Lorentz invariance: does not hold. A lattice with a tick rate has a preferred frame and anisotropic, dispersive propagation. Lorentz symmetry appears at best approximately at long wavelengths.
- The extra assumption needed is the relativity principle with homogeneity and isotropy. Then the Ignatowsky argument applies (Lévy-Leblond 1976, Am. J. Phys. 44, 271): the transformations are either Galilean or Lorentzian with one invariant speed. A finite maximum speed selects Lorentz. At that point the relativity principle is doing the work, not the information bounds.
- If you instead accept a preferred frame, you must explain why every particle species sees the same limiting speed. That generically needs fine-tuning (Collins, Perez, Sudarsky, Urrutia, Vucetich 2004, Phys. Rev. Lett. 93, 191301).
- "Exactly c" is not a well-posed target. c is dimensionful and fixed by definition in SI since 2019. Only two things are derivable in principle: dimensionless ratios, and the universality of the limiting speed across fields.

4. A falsifiable prediction

As written, the framework predicts nothing: speculative at best. The ratio returns c exactly by construction, so there is no deviation to look for. To become testable it needs a discreteness scale ℓ and a dispersion law. The generic form is v(E) ≈ c[1 ± ξₙ(E/E_Pl)ⁿ].

- Linear case (n = 1): a 10 GeV photon from about 1 Gpc gives Δt ~ (E/E_Pl)·D/c ~ 10⁻¹⁸ × 10¹⁷ s ~ 0.1 s, ignoring redshift factors of order one. The null criterion is ξ₁ < 1. This is already ruled out:
  - Fermi-LAT, GRB 090510 (Abdo et al. 2009, Nature 462, 331): E_QG,1 above roughly 1.2 E_Pl, from memory.
  - Vasileiou et al. 2013 (Phys. Rev. D 87, 122001): a linear-case floor of 7.6 Planck energies.
  - GRB 221009A in LHAASO data (Piran & Ofengeim 2024, Phys. Rev. D 109, L081501): the linear scale must exceed about 5.9 E_Pl for subluminal and 6.2 E_Pl for superluminal propagation.
  - The LHAASO Collaboration's own analysis (arXiv:2402.06009) reports limits of similar or better strength. I'm not certain of its exact figure.
- Quadratic case (n = 2): time-of-flight limits sit near 5×10⁻⁸ E_Pl. A Planck-scale quadratic effect is therefore allowed but about seven orders of magnitude in energy scale beyond reach. It is unfalsifiable in practice.
- GW170817 (Abbott et al. 2017, ApJL 848, L13): gravity and light differ in speed by no more than −3×10⁻¹⁵ to +7×10⁻¹⁶ of c. This tests universality across carriers at very low energy (about 100 Hz), not high-energy dispersion. Any version where v_max depends on the carrier, or on a region's size or information content, fails here at the 10⁻¹⁵ level.

So a viable version must predict ξ₁ = 0 for a stated symmetry reason and a specific ξ₂. Without that, there is no test.

5. Prior work and novelty

- Lloyd 2000, "Ultimate physical limits to computation", Nature 406, 1047. It combines Margolus-Levitin with Bekenstein. It also notes that for a black-hole computer the bit-flip time is comparable to the light-crossing time, which is your ratio.
- Margolus & Levitin 1998, Physica D 120, 188; Bremermann 1962. The rate bounds. I'm unsure of the exact venue for Bremermann, so check it.
- Lieb & Robinson 1972, Commun. Math. Phys. 28, 251. Emergent maximum speed from locality.
- Quantum cellular automata. Bialynicki-Birula 1994, Phys. Rev. D 49, 6920; D'Ariano & Perinotti 2014, Phys. Rev. A 90, 062106 (Dirac equation from information-processing principles); review by Farrelly 2020, Quantum 4, 368.
- Causal sets. Bombelli, Lee, Meyer, Sorkin 1987, Phys. Rev. Lett. 59, 521. This is discreteness that keeps Lorentz invariance through random sprinkling.
- Holography and thermodynamic gravity. Bousso 2002, Rev. Mod. Phys. 74, 825; Jacobson 1995, Phys. Rev. Lett. 75, 1260.

What is new: from what I could read, only the framing ("synchronization factor", "causal consistency inequality"). No new equation, model or prediction. Label: speculative, with no demonstrated novelty.

6. Strongest objection and best direction

Strongest objection. The explanation runs backwards. The Bekenstein bound is a theorem of relativistic physics. Using it to explain why c is finite assumes the conclusion. The identity ν_max/N_max ∝ c/R is the statement "c is the only velocity in my inputs."

Most promising direction. Drop Bekenstein as a premise and work constructively:

1. Take a concrete quantum cellular automaton or lattice model with finite local Hilbert-space dimension. Here finite capacity and finite rate are real axioms with no c in them.
2. Ask a sharp question: under what conditions is the Lieb-Robinson velocity isotropic and identical for all emergent low-energy excitations?
3. Derive the leading Lorentz-violating coefficient ξ₂, and derive a Bekenstein-type entropy bound as an output.

That would be non-circular and would yield a number to test. It puts you in direct competition with the D'Ariano-Perinotti programme, so read that first.
