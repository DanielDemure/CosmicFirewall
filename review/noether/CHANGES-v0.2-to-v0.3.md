# Changes: formalisation note v0.2 → v0.3

v0.2: `formalisation-note-v0.2.md` (sha256 `28aaaa56855d8c98cd37f4d241d5e7374abcf765c40233a04d2fce8992057f12`), unchanged on disk. **v0.2 is going public on GitHub (Daniel's decision).** This file lists every v0.2 statement that v0.3 corrects, so that readers of the public v0.2 can find them.
v0.3: `formalisation-note-v0.3.md`. Author: Emmy Noether. Date: 2026-12-05 (Europe/Amsterdam). Local only; nothing pushed, posted or opened.

## A. v0.2 statements corrected or withdrawn (for readers of the public v0.2)

| # | v0.2 statement (location) | Correction in v0.3 (location) |
|---|---|---|
| A1 | "$\xi_1=1$ excluded … in every reading" and "single-method superluminal entries" (v0.2 §3.3 reason 2, §4.3, response l.48) | **Withdrawn.** Vasileiou bounds stated per GRB and method. GRB 090510 Tab. IV: PairView/SMM superluminal ($0.56/0.57\,E_{\rm Pl}$) do not exclude $|\xi_1|=1$; Likelihood ($11$, $3.6\,E_{\rm Pl}$) does. The other three GRBs: no Tab. V value excludes it. At 99.5% sub, only 090510, narrowly. Bounds cover only polarisation-independent dispersion (§3.3, §4.3, P2). |
| A2 | "a generic symmetric toy lattice gives $n=2$" / "plausible as generic for parity-symmetric lattices" (v0.2 §4.1; R5 context) | **Narrowed.** $n=2$ holds for the naive inversion-symmetric Dirac/wave toy, and there its quartic term is direction-dependent ($-J^2/3,-J^2/6,-J^2/9$ along (100),(110),(111)). It is **not** general: the 3D Weyl QCA has a linear, helicity-dependent term $\pm k/\sqrt3$ (arXiv:1407.6928 eq. 44, per Curie). P2/P3 toy-model $n$ is now "family-dependent, open" (§4.1, §3.3, P2/P3). |
| A3 | "What it yields: a consistent core: RP + finiteness ⇒ $K>0$" (v0.2 §3.5) | **Replaced** by the N1 statement: the core is equivalent to SR's postulates; A1–A2 do no work; "finite info + rate ⇒ $c$" is an interpretation; no prediction beyond SR/GR (§0.4, §3.5, §5). |
| A4 | Loc listed among the note's postulates next to RP (v0.2 §0.3) | Loc moved to "model assumptions"; it conflicts with RP if read as fundamental (§0.3). |
| A5 | Lemma labelled "proven" without an origin tag (v0.2 §3.1) | Tagged `[known]`, with Ignatowsky 1910, Lévy-Leblond 1976 and Mermin 1984 (§3.1). |
| A6 | Guards G1–G3 presented as the O3 circularity guard (v0.2 §4A) | **Replaced** by the binding G0–G4: lattice units only; no $c$-containing input; dimensionless reporting; SI = "calibration" (§4A.0). |
| A7 | "$g(\theta_s)$ … not known to me" / "not derived here" (v0.2 §4A.2–4A.3, C1) | $g$ derived for the 1D Dirac QCA: $v_0^2/v_{\rm cone}^2=\theta\cot\theta$, $v_0\simeq1-m^2/6$ (team derivation, not independently checked in the literature). C1 is mass-dependent at $O(m^2)$ (§4A.3–4A.4). |
| A8 | C1 "Pass: different $\theta_s$ share $v_0$ ⇒ the clock fixes the low-energy speed" (v0.2 §4A.3) | For free minimal QCAs this is partly known work, and the sharing follows from the rule assumptions, not from the clock (counterexample: chiral walk, $v_0=\cos^2(\varphi/2)$). A pass with $\delta\gg\Delta(m^2)/6$ is a false pass (§4A.4–4A.5). |
| A9 | C3 offered as a separate choice (v0.2 §4A.3) | Not implementable as stated; its natural scheduler is C1 with a species-dependent tick. The real choice is C1 vs C2, or none (§4A.4). |
| A10 | Tolerance from "a control run with two identical species" (v0.2 §4A) | **Dropped** (it gives $\delta=0$ in a deterministic run). $\delta$ now comes from single-species calibration (fit window, lattice size, floating point), fixed and hashed before the first real run (§4A.5). |
| A11 | C2/GW170817 sentence stated as fact (v0.2 §4A, C2) | Made conditional: "if C2 were the physical rule" (§4A.4). |
| A12 | JLM 2003 listed as a non-time-of-flight photon-type channel (v0.2 §4.3) | Their bound is on the **electron** parameter ($\eta>-7\times10^{-8}$), not photon time-of-flight (§4.3). |
| A13 | "GWTC-4.0" for arXiv:2603.19020 (v0.2 §4.2) | Relabelled "GWTC-4.0: Tests of GR II. Parameterized Tests". The catalogue is arXiv:2508.18082. The recomputed GWTC-3 bound $2.23\times10^{-23}$ is noted (§4.2). |
| A14 | Einstein–aether $|c_{13}|$ attributed via J&M 2001 only (v0.2 §3.3) | J&M 2001 = dynamical preferred frame; the full $c_1\ldots c_4$ action is J&M 2004, *PRD* 70, 024003 (pointer only, not yet in bib). Hořava "known LIV problem" marked unchecked (§3.3). |
| A15 | † references "not in references.bib" (v0.2 §3.3, §4.1, §6) | Now in bib (Curie): Collins 2004, JLM 2003, J&M 2001, Hořava 2009, Oost 2018, Kostelecký–Mewes 2013, GWTC-4.0 TGR II (§6). |
| A16 | R2 / §3.2: Bibeau-Delisle 2015 as most relevant prior work for C1 | Per Curie (QCA_C1_CHECK), it is a single-Dirac-QCA DSR paper. The closest are D'Ariano & Perinotti 2014 and Bisio, D'Ariano & Tosini 2015; Bisio, D'Ariano & Perinotti 2016 takes RP as input (§3.2, §4A.6). |

## B. Driven by Pauli round 2
N1 (§0.4, §3.5, §5) · N2 (§4A.0 G0) · N3 (§4A.0 G1/G2, §4A.1) · n1 (§0.3) · n2 (§3.1) · n3 (§4A.4 C3) · n4 (§3.3, §4.3, P2) · R1 (§0.3, §7 item 1) · R2 (§3.2, §4A.6) · R3 (§4A.4 C2) · R4 (Einstein 1905 verified by Curie, §3.4; † items in bib) · R5 (§4.1, corrected scope). Details: `response-to-pauli-v0.2.md`.

## C. Driven by the AI-review synthesis (§(b)–(d))
- New §1.6 evaluates the synthesis §(c) points, each with a status:
  - (i) joint saturation: black holes only (plausible);
  - (ii) reversal objection: accepted as a serious circularity in its logical form; the $c\to\infty$ limit form is ill-posed;
  - (iii) serial $N^{2/3}$ vs parallel $N^{-1/3}$ readings (proven algebra; circular);
  - (iv) volume packing contradicts area scaling at saturation (proven given A-SCH);
  - (v) NRQM + ML counterexample (proven for rate alone; plausible for capacity + rate);
  - (vi) GW170817 excludes carrier-dependent but not carrier-independent region dependence;
  - (vii) ML is a whole-system bound;
  - (viii) both reviews' QCA/Lieb–Robinson proposal = C1 + G0.
- Section (e) references are not cited as verified; section (f) decisions are not filled in (§7 item 7).

## D. Driven by Curie
- Vasileiou per GRB and method; citation fixes (A12–A16); QCA_C1_CHECK (`de8443ae…`) for C1, the 1D Dirac QCA $g(\theta)$, the chiral-walk counterexample, the Thirring QCA (interacting case "largely unexplored"), Arrighi et al. 2014 ($c=1$ input), and the $\sqrt3$ cone vs low-$k$ speed factor in 3D.

## E. Added on request (Mario)
- **§8 "Proposed public wording (for Daniel's approval)"**: verbatim current README.md l.7 and docs/wiki/Home.md l.5 (from `git show 9cb0ca3:…` in the `verify-fresh` clone) with proposed replacements that reflect N1. **Proposal only; no file edited.**
- **§4A.7 open point on linear terms**: the 3D Weyl QCA $\pm k/\sqrt3$ term is helicity-dependent, so it is invisible in a single species' even-power fit (0021 fits $k^2$, $k^4$ only). A test needs both helicities as separate pre-registered species, after Daniel's family choice. Open, family-dependent. The 0022 separating-power guard (refuse if $|r_{\rm C1}-r_{\rm C2}|<2\delta$) is noted as the complement of the $m^2/6$ false-pass warning.

## Unchanged
§1.1–1.5 derivations, the §2 negative results, the Galilean counterexample, the Lemma's content, the GW arithmetic at 26 Mpc, and the scope boundary (Fulcrum/consciousness out of core).
