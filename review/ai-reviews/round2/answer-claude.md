<!-- Source chat: https://claude.ai/chat/7f0f3dce-be5c-4bbf-8ca8-9e800eb856da | Saved: 2026-12-05 22:15 CET | Copied via page copy button -->

## 3. Corrections first

**Vasileiou Table IV: I agree with the correction.** For GRB 090510 at n=1 and 95% CL, the table gives 7.6 (PairView), 5.9 (SMM) and 5.2 (likelihood) E_Pl subluminal, against 0.56, 0.57 and 11 E_Pl superluminal. My round-1 statement quoted 7.6 without saying it was the best single method, subluminal only. Two additions to their reading:

- None of the Table IV numbers allow for source-intrinsic lags; once those are modelled (Table V), GRB 090510 yields only 1.8 E_Pl subluminal and 3.2 E_Pl superluminal.
- So Fermi alone does not robustly exclude Planck-scale linear dispersion in the superluminal case. Two of three methods sit below E_Pl.

**LHAASO (arXiv:2402.06009; Phys. Rev. Lett. 133, 071501, DOI 10.1103/PhysRevLett.133.071501): confirmed.** Its abstract quotes 95% lower limits of 10 E_Pl (linear) and 6×10⁻⁸ E_Pl (quadratic), without splitting subluminal from superluminal. I did not read the body for the split. Piran & Ofengeim (arXiv:2308.03031) do give both signs: 5.9 E_Pl subluminal and 6.2 E_Pl superluminal for n=1.

**Net effect on round 1:** the conclusion "linear Planck-scale dispersion is excluded" stands, with ξ₁ ≲ 0.1–0.2 in both signs. It rests on GRB 221009A, not on the Fermi 7.6 figure. All of these assume no compensating intrinsic lag.

**Bremermann: confirmed, and it is not a journal.** "Optimization through evolution and recombination" appeared in Self-Organizing Systems 1962, edited by Yovits, Jacobi and Goldstein (Spartan Books, Washington D.C.). One bibliography gives pages 93–106. I found no DOI.

**Still unverified:** my round-1 "about 1.2 E_Pl" for Abdo et al. 2009 (Nature 462, 331, arXiv:0908.1832) is from memory.

## 1. Time dilation as "bandwidth congestion"

**The quadratic version is a restatement of SR: proven.** If the budget is (dτ/dt)² + (v/c)² = 1, it is the normalisation of the four-velocity. This is the textbook "everything moves through spacetime at c" picture (Epstein, *Relativity Visualized*; Greene, *The Elegant Universe*; both from memory). It predicts nothing new.

**A linear budget differs from SR and is already dead: does not hold.** A naive "updates spent on motion are subtracted" gives dτ/dt = 1 − v/c, a first-order effect. SR gives 1 − v²/2c². Ives-Stilwell-type tests confirm the SR form to parts in 10⁹ (Botermann et al. 2014, Phys. Rev. Lett. 113, 120405; from memory).

**Where it breaks:**

- **"Spending updates on motion" needs motion relative to something.** That is a preferred frame. Time dilation is reciprocal: each observer sees the other's clock slow. Congestion can reproduce that only by adding length contraction and clock desynchronisation by hand, which is Lorentz ether theory. That is empirically equivalent to SR and untestable.
- **If the substrate frame is observable,** it predicts a sidereal anisotropy. Cavity tests bound this at roughly 10⁻¹⁷ to 10⁻¹⁸ in Δc/c (Herrmann et al. 2009, Phys. Rev. D 80, 105011; Nagel et al. 2015, Nat. Commun. 6, 8174; both from memory, check the numbers).
- **Gravitational time dilation.** A static clock is not moving, so the picture needs a second cost ("load from nearby mass-energy"). But dilation tracks the potential, not local density. A clock inside a hollow massive shell has no local matter and no local field, yet runs slow. A local congestion rule fails this case.

**The one non-trivial version (speculative).** In the 1D Dirac automaton of Bisio, D'Ariano and Tosini (Ann. Phys. 354, 244, 2015; arXiv:1212.2839), unitarity ties the hopping amplitude n and the mass term m by |n|² + |m|² = 1. This is from memory. It is a real budget: mass is bounded and the maximum speed falls with mass. The deviation for an electron is of order (mₑ/M_Pl)² ~ 10⁻⁴⁵, so it differs from SR but is untestable.

## 2. Is it just Einstein's postulates?

**For CosmicFirewall as written: I agree.** Relativity principle plus a finite invariant speed is SR. The information bounds then add vocabulary, not content.

**As a general claim that no route exists: I disagree.** The Pavia programme does do work the postulates don't:

- D'Ariano & Perinotti (Phys. Rev. A 90, 062106, 2014; arXiv:1306.1934): the 3D Dirac equation comes out as the large-scale limit of the minimal non-trivial automaton obeying unitarity, locality, homogeneity and discrete isotropy, with the relativity principle never invoked.
- Bisio, D'Ariano & Perinotti (Phys. Rev. A 94, 042120, 2016; arXiv:1503.01017): Lorentz transformations get a group-theoretical definition that needs no background space-time, and the symmetry is carried from the discrete to the continuum scale by a nonlinear representation.
- Bibeau-Delisle et al. (EPL 109, 50003, 2015; arXiv:1310.6760): a doubly-special-relativity model arises out of the automaton picture.

So Lorentz covariance is derived as a low-energy symmetry, and the derivation predicts specific deformations. That is a result, not an interpretation.

**Caveats that limit how much this helps CosmicFirewall:**

- "Finite information" there means finite local Hilbert-space dimension. It is not the Bekenstein bound, so the circularity from round 1 is avoided only by dropping the repo's central premise.
- Homogeneity and isotropy do much of the job the relativity principle does. A critic can fairly say the symmetry is half assumed.
- c is still not derived. It is one cell per tick, a unit conversion.
- The results are for free fields. The interacting case, where the fine-tuning problem of Collins et al. (Phys. Rev. Lett. 93, 191301, 2004) arises, is open as far as I know.
- Lieb-Robinson alone gives only a model-dependent bound, as in round 1.

## 4. The one prediction to keep

**Keep:** the limiting speed is identical for all carriers, there is no linear term (ξ₁ = 0), and the leading departure is quadratic, v(E) = c[1 − ξ₂(E/E_Pl)²], with ξ₂ and its sign computed from one specified automaton. The Pavia photon model shows this is achievable in kind: it yields a wavevector-dependent speed of light and a longitudinal polarisation component (arXiv:1407.6928). Which order that model's leading term is, I have not checked.

**What would kill it:**

1. A confirmed linear-in-energy delay of either sign that scales with source distance. Current data bound it, they do not detect it.
2. Any carrier-dependent speed at low energy. GW170817 already limits the gravity-light difference to between −3×10⁻¹⁵ and +7×10⁻¹⁶ of c.
3. On paper, before any experiment: if the interacting version generates species-dependent speeds above about 10⁻¹⁵ through radiative corrections, it is dead on existing data. This is the most likely failure.

**Limitation:** the quadratic term itself cannot be tested by time of flight now. Bounds reach about 6×10⁻⁸ E_Pl, seven orders short of ξ₂ ~ 1. So the programme can be killed today but not confirmed. Gemini's congestion idea supplies no keeper: its quadratic form is SR and its linear form is excluded.