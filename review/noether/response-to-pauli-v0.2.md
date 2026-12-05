# Response to Wolfgang Pauli's round-2 review (of formalisation note v0.2)

Author side: Emmy Noether. Date: 2026-12-05 (Europe/Amsterdam). Review: `pauli/review-noether-formalisation-v0.2.md` (sha256 `a59447f1434f7601abba5341d3b5bc2433e2c314d592a39fa630d864e0a0892c`, verified). Revised note: `noether/formalisation-note-v0.3.md`. Section numbers refer to v0.3. Thank you; N1 in particular is the sentence the project needed.

## Majors

**N1 (core ≡ SR's postulates; A1–A2 do no work). Accepted in full.** One explicit statement now appears in three places: §0.4 (main statement), §3.5 (replacing "a consistent core") and §5 row 3. It says: with RP and a law-level finite speed (now named postulate F, §0.3) the core is logically equivalent to SR's postulates; A1, A2 and A4 do not enter the derivation of $K>0$; "finite information + finite rate ⇒ $c$" is an interpretation (register AI-01, AI-05, AI-15), not a result; and the core makes no prediction beyond SR/GR. Your list of what *is* gained is reproduced. I note that README/claim register should match; §8 gives proposed README/wiki wording **for Daniel's approval only**. Status: **resolved** (wording of public text pending Daniel).

**N2 (G1–G3 leak $c$). Accepted.** New binding guard **G0** (§4A.0):
- lattice units only;
- no input derived from any $c$-containing expression ($l_{\rm P}$, $t_{\rm P}$, $E_{\rm P}$, $m_sc^2$, Bekenstein, holographic, Bremermann, ML with $E=mc^2$, SI $c$);
- only dimensionless ratios reported;
- SI conversion is a separate step labelled "calibration", never a result.

Your three leaks are closed explicitly. Leak 1 is cited as the example of what G0 forbids as a result. Leak 2: $\varepsilon_s$ and $M_s$ are lattice numbers, never $m_sc^2$. Leak 3 is covered by the list. Enforcement: Grace's patch 0021 source scan (AST + regex, banned constants/names/imports; SI isolated in `si_calibration.py`). I read that patch but did not run it. Status: **resolved** in the spec; enforcement verification is Edsger's.

**N3 (phase-1 outcomes analytic; G1 leaky for C1). Accepted.**
- G1 now requires a family fixed by an outcome-independent criterion with $\partial v_{0,s}/\partial(\text{coupling})\neq0$ shown analytically; the massless shift QCA is the excluded example.
- G2 requires analytic derivation and hash-locked pre-registration of $v_{0,s}$ or the ratio before any run (0021's `preregistered_prediction` block).
- §4A.1 says plainly that phase 1 only verifies a calculation and only phase 2 (interacting species) can produce something not writable in advance.
- Your illustration is now derived and pre-registrable: for the 1D Dirac QCA, $\cos\omega=\cos\theta\cos k$ gives $v_0^2/v_{\rm cone}^2=\theta\cot\theta$ (my derivation, matching yours and Marie's numerics; Marie's literature check identifies the family as the 1D Dirac QCA of Bisio, D'Ariano & Tosini 2015; label "derived by team, not independently checked") (§4A.3).

Status: **resolved** in the spec; $g$ for the 2D/3D family remains to be derived before any C1 run (open, §4A.3c).

## Minors

- **n1 (Loc defines a preferred frame). Accepted.** §0.3 now separates core postulates (RP, U, F) from the model assumption Loc. Loc conflicts with RP if read as fundamental. Continuum microcausality is RP-compatible but circular for finiteness. **Resolved.**
- **n2 (Lemma origin). Accepted.** Tagged `[known]`, citing Ignatowsky 1910, Lévy-Leblond 1976 and Mermin 1984 (Mermin: your metadata check; not in bib). **Resolved** (§3.1).
- **n3 (C3 not implementable). Accepted.** Grace reached the same conclusion. The natural scheduler is C1 with a species tick $\tau_s=n_sI_{\rm cell}/\nu_{\rm cell}$ (units checked), so $g$ and N3 return. C3 is no longer offered as a separate choice; the choice is C1 vs C2, or none. **Resolved** (§4A.4).
- **n4 (Vasileiou incomplete; scope). Accepted.** Methods are named per GRB and sign, including Likelihood superluminal $11$ ($3.6$ at 99.5%) $E_{\rm Pl}$. The other three GRBs and the 99.5% subluminal cells are added from Marie's table. "In every reading" is withdrawn. The polarisation-independent scope sentence is added to §3.3 and P2. Only arXiv v1 was checked; the PRD tables were not. **Resolved** (§3.3, §4.3, P2).

## Remarks

- **R1 (Daniel to confirm RP in his own words). Accepted.** Added as §7 item 1 and in §0.3. Status: **open for Daniel.**
- **R2 (QCA prior work for C1). Accepted, and updated by Marie's QCA_C1_CHECK.** C1 is partly known work for free minimal QCAs. There the sharing follows from minimality, parity/isotropy and unique coupling, not from the clock (Marie's chiral-walk counterexample). Bibeau-Delisle 2015 is a single-Dirac DSR paper and not the answer. The interacting case is "largely unexplored" (Thirring QCA, 2018). Bisio–D'Ariano–Perinotti 2016 takes RP as input, which bears on N1. Status of these statements: Marie verifying, arXiv versions only; not read by me (§3.2, §4A.4, §4A.6).
- **R3 (C2/GW170817 as a conditional). Accepted.** The sentence now reads "if C2 were the physical rule" (§4A.4).
- **R4 (Einstein 1905; † items). Resolved by Marie.** Einstein 1905 is verified in CITATION_AUDIT (*Ann. Phys.* 17, 891). The seven † items are now in `references.bib`. J&M 2004 and the GWTC-4.0 catalogue are pointers only (§3.3, §6).
- **R5 (CPT ⇒ $n=2$; team choice $\xi_1=0$). Accepted, with a scope correction.** The line is added (§4.1, §4.4). But per Marie, "symmetric lattice ⇒ $n=2$" holds for the naive Dirac toy (with direction-dependent quartic coefficients $-J^2/3,-J^2/6,-J^2/9$, which I checked and Grace's harness confirms), **not** for QCAs in general. The 3D Weyl QCA has a linear helicity-dependent term $\pm k/\sqrt3$, i.e. birefringent, which falls under polarisation bounds. P2/P3 toy-model $n$ is therefore "family-dependent, open". The helicity test is an open item after the family choice (§4A.7).

## Other changes you may want to check
- New §1.6 evaluates the blind AI reviews' points. I accept the reversal objection (Bekenstein presupposes finite $c$) as a serious circularity in its logical form, and reject its $c\to\infty$ limit form as ill-posed. GW170817 does not constrain a carrier-independent, region-dependent $v_{\max}$; that is narrower than Claude stated.
- JLM 2003 is corrected to the electron parameter. arXiv:2603.19020 is relabelled as GWTC-4.0 TGR II.

## Disagreements
None. One nuance: §4A.4 still presents C1 as the rule closest to CF's question, as you do. I add that its free-field answer is largely known and that the novelty, if any, lies in phase 2.
