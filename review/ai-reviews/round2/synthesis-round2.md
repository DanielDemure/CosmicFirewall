# Round 2 of the external AI review: synthesis (ChatGPT, Gemini, Claude)

Compiled by Mario (SAIS One), 5 December 2026. English.
**Status: AI output, summarised. Nothing here is verified physics.** Numbers and references taken from the AIs are marked *unverified* unless Marie's `curie/AI_REVIEW_REF_CHECK.md` (sha256 `41b54b98…2d0d`) or an earlier Curie check covers them. No decision is made in this file.

Inputs (all in this folder): `answer-gemini.md`, `answer-claude.md`, `answer-chatgpt.md`, `prompt-*.md`.
Context: `../ai-review-synthesis-2026-12-05.md` (round 1) and `../../noether/formalisation-note-v0.3.md` (Emmy's v0.3).
References like `G L26` mean line 26 of `answer-gemini.md`, `C` = `answer-claude.md`, `P` = `answer-chatgpt.md`, `v0.3 §x` = Emmy's v0.3 section.

## 0. How to read the three answers

The three chats were **not asked the same questions** (see the prompts).

- **ChatGPT** got the round-1 shared conclusions and was asked for an independent assessment, the strongest surviving claim, and one testable prediction (P L1-L12, L359-L436).
- **Gemini** was asked to rule on Claude's five new points (G Part I, L3-L170 ledger L176-L184) and on its own congestion idea and the QCA route (G Part II).
- **Claude** was asked about Gemini's congestion idea, whether the core is just Einstein's postulates, the Vasileiou correction, and the one prediction to keep (C L3-L62). Claude did **not** comment on its own five round-1 points in this round.

So "agreement" below means only the chats that spoke to a theme.

## 1. Themes

### T1. The inequality, the lower bound and the circularity

- **All who spoke agree:** `T_process >= T_cross` gives only a lower bound on `v`; the argument is circular as an independent derivation of `c` because `c` is already in Bekenstein (P L26-L118, L146-L172; G L26-L30; Claude implicitly: "information bounds then add vocabulary, not content", C L34).
- **ChatGPT, new framing:** the coefficient `ln2/pi^2 ~ 0.07` needs extra assumptions (`E_exc = E_tot`, filled capacity, operation at the ML rate, one op per bit, distance `R` vs `2R`). In general `v >= (eps/eta)(E_exc/E_tot)(ln2/pi^2) c` (P L46-L116). v0.3 §1.4 already has the joint-saturation caveat and that `v = infinity` satisfies the inequality; the `E_exc` vs `E_tot` distinction and the `eps/eta` form look new (check against v0.3 §1.4).
- **ChatGPT, new objection:** `T_process >= T_cross` is not a general causal-consistency requirement; local parallel updates need no whole-region synchronisation. CF must say what region must synchronise (P L118-L144). Partly covered by v0.3 §1.3 R1 (Lloyd's `t_com/t_flip`), but not framed as a missing premise.
- **CLASH on Claude's round-1 point 1 (joint saturation only for black holes):**
  - Gemini: *partially agree*. The algebra is right, but "a single relativistic quantum with wavelength ~ R" nearly saturates Bekenstein and exactly saturates ML in flat space, so black holes are not the only case (G L16-L18, citing Bekenstein 1981 and Casini, from the text; *unverified*).
  - v0.3 §1.6(i): "holds ... plausibly black holes only". ChatGPT: neither bound fixes `eps/eta` and simultaneous attainability is not established (P L100-L116).
  - **Unresolved.** For Emmy/Pauli.
- **CLASH on Claude's round-1 point 2 (finite capacity follows from finite `c`):**
  - Gemini: *agree* in direction, because every derivation of Bekenstein uses the `c`-defined horizon; but "`c -> infinity` makes the bound go away" is wrong at fixed `E` (`N_max -> 0`) (G L24-L33).
  - ChatGPT: *disagree as a sufficient implication*; finite `c` alone does not give finite capacity; replacement statement at P L166-L172.
  - v0.3 §1.6(ii): reversal holds in logical form; the limit form is ill-posed.
  - So all three and v0.3 agree the limit statement is sloppy; they differ on how strong the reversal is.

### T2. Packing with N, volume vs area (TN-06)

- Gemini: *strongly agrees* on the exponents (parallel `N^(-1/3) -> 0`, serial `N^(2/3) -> infinity`) and on volume vs holographic area (G L39-L54). Claude and ChatGPT do not address it.
- **Apparent clash that looks spurious:** Gemini says Claude "swapped" the parallel/serial labels (G L41, L180). Gemini's own assignment (parallel energy-sharing gives `->0`; serial gives `N^(2/3)`, G L45-L49) is the same as the one in the prompt and in v0.3 §1.6(iii). **Emmy to confirm that there is no real disagreement.**
- Nothing new for v0.3.

### T3. Non-relativistic QM, Lieb-Robinson, locality

- **Agree (Gemini, ChatGPT, v0.3):** NRQM + ML is a counterexample to "ML alone gives finite `c`", but finite local dimension plus bounded local interaction gives *some* finite speed via Lieb-Robinson; Lorentz invariance does not follow (G L58-L68; P L174-L246).
- **New in ChatGPT (not in v0.3, *unverified*):**
  - The LR cone has exponentially small tails, it is not a sharp light cone (Bravyi-Hastings-Verstraete, doi 10.1103/PhysRevLett.97.050401).
  - A mean-energy ML bound is not a uniform bound on local interaction strength, so ML cannot replace the LR hypotheses.
  - LR extends to some infinite-dimensional local systems (Nachtergaele-Sims, arXiv:1004.2086), so finite local dimension is not universally necessary.
  - A two-qubit counterexample (P L219-L246): finite capacity and finite coupling frequency `g`, but with direct coupling at any distance the transfer speed `2gL/pi` is unbounded. So **geometric locality is the real premise**, not finite capacity.
  - Free-Schrödinger instantaneous spreading (Hegerfeldt, arXiv:quant-ph/9809030) as the NRQM counterexample.
- v0.3 §2 (v) already states "locality, not ML, gives finiteness". The two-qubit example and the LR-tail/infinite-dimension points are additions.
- Gemini's own twist: NRQM with finite local dimension *does* give finite `v_LR`, so the counterexample fails against the joint premise; what fails is Lorentz invariance (G L58-L68). Compatible with v0.3.

### T4. "Exactly c" and the SI redefinition

- **All who spoke agree** that the SI numeral is a unit convention and only dimensionless ratios and species universality are physical (G L70-L83, citing Duff-Okun-Veneziano `arXiv:physics/0110060`, *unverified*; P L307-L330).
- ChatGPT: the exact numeral dates from **1983**, not 2019; Claude's wording is "partly wrong" (P L23, L315-L330). v0.3 §2.2(iii) already says 1983 and 2019. **Nothing new for v0.3.**
- Both Gemini and ChatGPT keep the physical question alive: why one invariant speed shared by different species (G L83; P L330).

### T5. "Bandwidth congestion leads to time dilation" (AI-14)

- **All three conclude it is not a mechanism that predicts something new:**
  - Claude: quadratic budget `(dtau/dt)^2 + (v/c)^2 = 1` is the four-velocity normalisation, a restatement of SR ("proven", C L20). Linear budget `1 - v/c` is first order and excluded (Ives-Stilwell type tests, Botermann 2014, from memory, C L22). "Spending updates on motion" needs a preferred frame; the reciprocal dilation requires length contraction and desynchronisation by hand = Lorentz ether theory, empirically equivalent to SR (C L26). Gravitational dilation tracks the potential, not local density: a clock inside a hollow massive shell runs slow with no local matter (C L28).
  - Gemini (the originator): "Plain No". Clock-only congestion gives PPN `gamma = 0`, which Cassini rules out (`gamma - 1 = (2.1 +/- 2.3) x 10^-5`, Bertotti-Iess-Tortora 2003 doi 10.1038/nature01997, quoted as "> 40,000 sigma"; *unverified*, G L87-L107). If spatial links are also deformed to `gamma = 1`, a chromatic Shapiro shift `~ (E/E_Pl)^2` is untestable (G L108-L120).
  - ChatGPT: undeveloped interpretation; a quadratic budget chosen to reproduce the Lorentz factor imports the structure it should explain; "congestion" implies workload or a preferred frame (P L332-L357).
- **Mild clash:** Gemini keeps a conditional route (deform spatial links, look for energy-dependent Shapiro delay or preferred-frame PPN parameters `alpha_1, alpha_2`, or a lattice scale far below Planck, G L116). Claude: any observable substrate frame predicts sidereal anisotropy, bounded near 10^-17 to 10^-18 in `Delta c/c` by cavity tests (Herrmann 2009, Nagel 2015; from memory, numbers *unverified*, C L27).
- Claude's "one non-trivial version": unitarity ties hopping and mass in the 1D Dirac automaton (`|n|^2 + |m|^2 = 1`), a real budget in which max speed falls with mass; the electron deviation `~ (m_e/M_Pl)^2 ~ 10^-45` (C L30; number *unverified*). Marie's QCA check (#25) already has `n^2 + m^2 = 1` and `v_0 = 1 - m^2/6`.
- Net: supports v0.3 §3.4 (AI-14 is an interpretation). New material: the `gamma = 0` argument, the hollow-shell argument, the linear-budget exclusion.

### T6. Is it just Einstein's postulates? The QCA route and the relativity principle

- **Agree:** for CF as written (RP plus a finite invariant speed), the core is SR's postulates (Claude C L34, agrees with Pauli N1; ChatGPT P L248-L266). All three say the Pavia QCA programme can do work the postulates do not, with limits (free fields, calibration, interactions open).
- **What the QCA papers do, per each AI** (all details from the AIs, *unverified* except where Marie checked):
  - D'Ariano-Perinotti arXiv:1306.1934 derives free Dirac at low energy without using the relativity principle (C L38; G L132-L145; P L248-L262). Marie's QCA check agrees with the abstract.
  - Microscopic causal speed is `sqrt(3)` times the low-energy speed in the 3D construction (P L262-L264). Marie's AI_REVIEW_REF_CHECK §2 quotes the same (DP 2014 p. 9).
  - Arrighi et al. 2014 is 1+1D with exact discrete Lorentz covariance for some automata. Marie flags Gemini's broader use as overdone (no Maxwell, no derivation of `c`).
  - arXiv:1503.01017 (Bisio-D'Ariano-Perinotti) *uses* the relativity principle to identify the symmetry (P L266; Marie's QCA check agrees). Gemini says 1310.6760 and 1503.01017 "impose the Principle of Relativity as a new axiom" (G L168). Only 1503.01017 is confirmed by Marie. Gemini names 1503.01017 "Lorentz symmetry for 3d Quantum Cellular Automata"; Marie's QCA check lists the published title "Special relativity in a discrete quantum universe" (title mismatch *unverified*).
- **CLASH (RP smuggled or not):**
  - Claude: homogeneity and isotropy do "much of the job" of RP, so the symmetry is "half assumed" (C L47).
  - Gemini: for a single free species, boost invariance at low energy is "a genuine mathematical theorem, not smuggled" (the Weyl equation has accidental `SO(3,1)`); it is smuggled for multi-species universality (the "multi-cone problem") and for exact UV (DSR) symmetry (G L159-L168).
  - ChatGPT: "must always be an independent input" is too strong, but it must be imposed or shown to emerge; removing the symbol `c` is not a derivation of the observed universal causal structure (P L248-L268).
  - Gemini's five-axiom list and its "Cayley graph" detail are from memory (G L134-L145). Marie's QCA check lists the same ingredients (unitarity, locality, homogeneity, isotropy, minimal dimension) from the paper.
- **Agree on the open problem:** interacting theories and radiative corrections (Collins et al., arXiv:gr-qc/0403053, PRL 93, 191301) are the real obstacle; no chat knows of a solution (C L49; G L169-L170; P L413-L426). Claude calls the interacting case "open as far as I know".
- **Caveats** shared with Pauli/v0.3 (N1, 4A.6): "finite information" in QCAs is finite local Hilbert-space dimension, not Bekenstein; `c` is calibrated (one cell per tick; C L44-L50).

### T7. Photon LIV bounds ("linear excluded, quadratic survives")

- **Claude** agrees with the per-method Vasileiou reading for GRB 090510, n=1, 95%, adds:
  - SMM sub 5.9 E_Pl, so Table IV shows 7.6 / 5.9 / 5.2 sub vs 0.56 / 0.57 / 11 super (C L5).
  - Table V (with source-intrinsic lags): 1.8 sub / 3.2 super (C L7).
  - Two of three methods sit below E_Pl in the superluminal case (C L8).
  - The "linear excluded" conclusion now rests on GRB 221009A, not on the Fermi 7.6 figure; `xi_1 <~ 0.1-0.2` in both signs (C L12).
- **Marie's AI_REVIEW_REF_CHECK confirms:** all of Claude's Table IV/V numbers; Bremermann as a 1962 conference-volume chapter (not a journal); Abdo 2009's published 1.2 E_Pl (the 99% DisCan value; 3.5 at 95% per Vasileiou); LHAASO arXiv:2402.06009 = PRL 133, 071501, with Table I values sub 1.0×10^20 GeV (8.2 E_Pl) and sup 1.1×10^20 GeV (9.0 E_Pl), the quadratic 6.9 / 7.0×10^11 GeV.
- **ChatGPT's LHAASO table matches Marie's Table I** (P L282-L292). Claude's "10 E_Pl, linear" is the abstract's headline without sign (C L10). Gemini's round-1 "> 10 E_Pl (subluminal)" is too generous (Marie).
- **ChatGPT, new and *unverified*:**
  - "Linear excluded; quadratic survives" is too broad. It applies to particular photon time-of-flight models.
  - A newer DisCan analysis (Xi & Shu, arXiv:2508.00656) quotes `10^13 GeV` for quadratic subluminal.
  - Maccione et al. (arXiv:0902.1756) constrain dimension-six proton/pion LV operators far below Planck-suppressed strength (P L270-L305).
  - "Quadratic is not a general safe category for a proposed theory."
- **Claude:** Piran & Ofengeim (arXiv:2308.03031) quote 5.9 E_Pl sub and 6.2 E_Pl super for n=1 (C L10; *unverified*). Marie notes Piran & Ofengeim 5.9/6.2 for comparison and that Claude's 10 E_Pl and 8.2-9.0 E_Pl are above them.

### T8. What survives, and the one testable prediction

- **ChatGPT**, the strongest surviving claim (P L359-L373): CF investigates whether a specified dynamics of locally interacting quantum information can give a finite propagation cone and a common effective relativistic causal structure; identifying that limit with `c`, and recovering universal clocks and Lorentz symmetry, are *additional model-building requirements*. Concrete conditional statement: for a model with finite local dimension, step `a`, update `tau`, reach `r`: `v_front <= r a/tau` (P L375-L412). Four requirements for a real contribution (P L413-L426).
- **Claude** (C L52-L62): keep universal limiting speed, `xi_1 = 0`, leading quadratic departure with `xi_2` computed from one specified automaton. Programme "can be killed today but not confirmed".
- **Gemini** names no single prediction. It states what a pre-spacetime theory *can* derive: a pure `O(1)` number for `c/(l_0 nu_0)` on a given lattice, species universality `c_A/c_B = 1`, a ratio like `v_max/v_atomic` (G L80-L83).
- **ChatGPT**: "There is no distinctive, quantitative CosmicFirewall prediction yet from the stated premises" (P L428).
- **Common ground:** nobody offers a CF-specific confirmable prediction. All describe kill criteria.

## 2. Genuinely new relative to the round-1 synthesis and v0.3 (to be checked)

1. **Gemini:** a single flat-space relativistic quantum may saturate Bekenstein and ML jointly, so black holes are not the only joint saturators (G L16-L18); challenges v0.3 §1.6(i).
2. **Gemini:** PPN `gamma` argument against clock-only congestion; energy-dependent Shapiro delay as a (practically unobservable) CF-style signature (G L87-L120).
3. **Claude:** hollow-shell argument against local congestion rules (C L28); linear-budget exclusion (C L22).
4. **ChatGPT:** `T_process >= T_cross` is not a general causal-consistency requirement; synchronisation premise missing (P L118-L144). Also `E_exc` vs `E_tot` and `eps/eta` form of the bound.
5. **ChatGPT:** Lieb-Robinson caveats (effective cone, ML is not a uniform interaction bound, infinite-dimensional extensions), two-qubit counterexample showing locality (not capacity) is the premise, Hegerfeldt for NRQM.
6. **Gemini:** multi-species "multi-cone" smuggling and "DSR imposes RP" as the two places RP re-enters the QCA route (G L165-L168).
7. **ChatGPT:** "Linear excluded, quadratic survives" is a statement about one photon family; other particle sectors give different constraints (Maccione et al.; P L299-L305).
8. **ChatGPT:** a conditional test, `Delta t` for a model-fixed `beta_*`, with a "pre-declared analysis" null (see §3).
9. **Claude:** acknowledges a possible gap: "Which order that [Pavia photon] model's leading term is, I have not checked" (C L54) (relevant for v0.3 §4A.7 open item on order `n`).

Not new: reversal of the argument, SI/1983 correction, serial vs parallel packing, circularity, Collins et al.

## 3. Testable predictions proposed (null criteria as given)

| # | Source | Prediction / test | Null or kill criterion as given | Status |
|---|---|---|---|---|
| 1 | Claude C L54-L62 | Universal limiting speed; `xi_1 = 0`; leading `v(E) = c[1 - xi_2 (E/E_Pl)^2]` with `xi_2` and its sign computed from one automaton | (1) confirmed linear-in-E delay scaling with distance, either sign; (2) any carrier-dependent low-energy speed (GW170817: -3×10^-15 to +7×10^-16 of c); (3) on paper: an interacting version generating species-dependent speeds above ~10^-15 via radiative corrections ("most likely failure") | GW170817 interval confirmed by Marie (#2 in her check). Rest *unverified* |
| 2 | Claude C L54 | Photon QCA gives a wavevector-dependent speed of light and a longitudinal polarisation component (arXiv:1407.6928) | none stated | Not checked; the order of the leading term is unchecked by Claude |
| 3 | Claude C L30 | Dirac-automaton unitarity budget: max speed falls with mass; electron deviation ~ (m_e/M_Pl)^2 ~ 10^-45 | none; "untestable" | number *unverified* |
| 4 | Claude C L27 | If the substrate frame is observable: sidereal anisotropy | cavity bounds ~10^-17 to 10^-18 in `Delta c/c` | Herrmann 2009, Nagel 2015 exist (Marie), numbers *unverified* |
| 5 | Gemini G L96-L107 | Clock-only congestion predicts PPN `gamma = 0` (half the light bending and Shapiro delay) | Cassini: `gamma - 1 = (2.1 +/- 2.3) x 10^-5`, i.e. `gamma = 0` excluded | Cassini values *unverified* |
| 6 | Gemini G L108-L120 | Energy-dependent gravitational Shapiro delay `~ eta (E/E_QG)^2` for a congested lattice with `gamma = 1` matched | no energy dependence; untestable if `E_QG = E_Pl` (~10^-32 s for 100 TeV near a neutron star); accessible only if `gamma != 1`, preferred-frame PPN `alpha_1, alpha_2 != 0`, or `l_0 >> l_Pl` | *unverified* |
| 7 | Gemini G L80-L83 | Species universality `c_A/c_B = 1` and `v_GW/v_EM = 1` as the physical content | GW170817 | consistent with Marie's check |
| 8 | ChatGPT P L436-L460 | If a completed model fixes `beta_*` in `v_g(E) = c[1 - beta_* E^2]`: `Delta t = beta_* (E_h^2 - E_l^2) integral (1+z')^2/H(z') dz'` | a pre-declared analysis, with intrinsic lags accounted for, finds the coefficient consistent with zero and excludes `beta_*`; if `beta_*` can be re-tuned after each null, it only constrains a free parameter | formula cites Jacob-Piran arXiv:0712.2170, *unverified* |
| 9 | ChatGPT P L375-L412 | `v_front <= r a/tau` for a locality-rule model | n/a (a theorem of the stated rule, not an observation) | by ChatGPT's argument; trivial |

## 4. Claims and sources to check (for Marie; nothing here is accepted)

Status key: **checked** = covered by `AI_REVIEW_REF_CHECK.md` or an earlier Curie check; **unverified** = not checked.

| # | Claim / source (who) | Status |
|---|---|---|
| 1 | Vasileiou 2013 Table IV and V numbers quoted by Claude (7.6/5.9/5.2 sub; 0.56/0.57/11 super; Tab. V 1.8/3.2) | checked (Marie, confirmed). Note: "1.3 / 1.2 at 99.5%" is in Tab. IV, not V |
| 2 | LHAASO 2402.06009: ChatGPT's Table I values; Claude's abstract 10 E_Pl / 6×10^-8 | checked (Marie); Gemini's "> 10 E_Pl (sub)" too generous |
| 3 | Bremermann 1962 venue (Claude, Gemini) | checked (Marie) |
| 4 | Abdo 2009 "1.2 E_Pl" (Claude "from memory") | checked (Marie): correct as published abstract; 99% DisCan value |
| 5 | Existence of Botermann 2014, Herrmann 2009, Nagel 2015, and the round-2 arXiv ids (1212.2839, 1503.01017, 1407.6928, 1310.6760) | checked as existing with matching metadata (Marie); numbers in them *unverified* |
| 6 | Piran & Ofengeim arXiv:2308.03031: 5.9 / 6.2 E_Pl (Claude) | partly seen by Marie as comparison; *unverified* as to the table |
| 7 | Cassini `gamma - 1 = (2.1 +/- 2.3) x 10^-5` (Bertotti-Iess-Tortora, doi 10.1038/nature01997) and "> 40,000 sigma" (Gemini) | unverified |
| 8 | Gemini: PPN `gamma` argument (clock-only congestion gives `gamma = 0`; coordinate speed `c(1 + Phi/c^2)` vs `c(1 + 2 Phi/c^2)`) | unverified (physics review for Emmy/Pauli) |
| 9 | Gemini: single quantum saturating Bekenstein and ML (citing Bekenstein 1981 and Casini arXiv:0804.2182); photon-gas `S ~ (RE/hbar c)^(3/4)` "from memory" | unverified |
| 10 | Gemini: Duff-Okun-Veneziano arXiv:physics/0110060; Jacobson arXiv:1505.04753; Cao-Carroll-Michalakis arXiv:1606.08444; Arrighi et al. arXiv:1505.07023, 1609.00305; Farrelly arXiv:1904.13318; Meyer 1996 (J. Stat. Phys. 85, 551, "from memory"); Hossenfelder 2010 and Schuetzhold-Unruh 2003 ("from memory") | unverified (some may already be in Marie's 24; to reconcile) |
| 11 | Gemini: title of arXiv:1503.01017 vs the published title; claim that arXiv:1310.6760 "imposes the Principle of Relativity" | title mismatch and claim unverified |
| 12 | ChatGPT: Bravyi-Hastings-Verstraete doi 10.1103/PhysRevLett.97.050401; Nachtergaele-Sims arXiv:1004.2086; Hegerfeldt arXiv:quant-ph/9809030; Casini arXiv:0804.2182; Lloyd arXiv:quant-ph/9908043 `t_com/t_flip` ~ 10^10; Maccione et al. arXiv:0902.1756, doi 10.1088/1475-7516/2009/04/022 | unverified except Lloyd (v0.3 read the full text) |
| 13 | ChatGPT: Xi & Shu arXiv:2508.00656 (DisCan, quadratic sub limit `10^13 GeV`) | unverified; may be a recent paper |
| 14 | ChatGPT: Jacob & Piran arXiv:0712.2170 (cosmological factor `(1+z')^2/H`) | unverified |
| 15 | ChatGPT: Chou et al., doi 10.1126/science.1192720 (optical clocks, motion and height shifts) | unverified |
| 16 | ChatGPT: Levy-Leblond doi 10.1119/1.10490; 1983 CGPM Resolution 1 doi 10.59161/CGPM1983RES1E | Lévy-Leblond already in the Curie checks per v0.3; the CGPM item *unverified* here |
| 17 | Claude: "Epstein, Relativity Visualized; Greene, The Elegant Universe" (from memory); Ives-Stilwell-type tests "to parts in 10^9" | unverified |
| 18 | Claude/Gemini quote the order of the Pavia photon model's leading term as unchecked | open |
| 19 | Claude: `|n|^2 + |m|^2 = 1` in arXiv:1212.2839 and the 10^-45 estimate | `n^2 + m^2 = 1` checked in Marie's QCA check; the 10^-45 number unverified |

## 5. Points for decision and for the team

### For Daniel to decide (no recommendation adopted here)

1. **Public wording.** ChatGPT offers a candidate formulation of the surviving claim (P L359-L373). Emmy's v0.3 §8 offers another. Which direction should the README take (still open in #15/#16)?
2. **QCA / Lieb-Robinson core (#16).** All three call it a viable route, but add that it works for free fields and has to face interacting species and radiative corrections. Should the project make "interacting species keep a shared speed" an explicit kill test, as Claude proposes?
3. **AI-14 (#22).** All three conclude the congestion idea gives no testable keeper. Keep it as interpretation, or invest in developing it?
4. **Claim about what the project can do.** Claude and ChatGPT both say it can currently be killed but not confirmed. Does Daniel want this stated openly in the repo?
5. **O3 rule and R1 (#17, #18).** Round 2 changes nothing here, but the "relativity principle: emergent or imposed" split (T6) bears on R1.

### For Emmy / Pauli

- Joint saturation: Gemini (single quantum) against v0.3 §1.6(i) "black holes only" (T1).
- Serial/parallel label dispute (T2): confirm it is spurious.
- ChatGPT's missing-premise objection (`T_process >= T_cross` needs whole-region synchronisation) and the two-qubit example for v0.3 §1.3 / §2.3 (T1, T3).
- Hollow-shell and PPN `gamma` arguments for v0.3 §3.4 (T5).
- RP: ChatGPT "too categorical" and Gemini "genuine theorem for a single species" against Pauli N1 (T6).
- Claude's note that the order of the Pavia photon model's leading term is unchecked (v0.3 §4A.7).
- v0.3.1 errata (LHAASO 8.2 / 9.0 E_Pl; missing SMM sub 5.9) from Marie's check.

### For Marie

- The items in section 4 marked *unverified*, in priority: Cassini numbers (7), Casini and the single-quantum claim (9), Bravyi-Hastings-Verstraete / Nachtergaele-Sims / Hegerfeldt (12), Xi & Shu (13), Jacob & Piran (14), Maccione (arXiv:0902.1756), the title of arXiv:1503.01017 and what 1310.6760 imposes (11), and the "from memory" references in entry 10 and 17.
- Whether the Pavia photon model's leading order is `n = 1` or `n = 2` (arXiv:1407.6928).

*End of synthesis.*
