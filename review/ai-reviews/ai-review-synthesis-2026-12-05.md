# AI review synthesis, 2026-12-05

English synthesis of two blind independent reviews (Gemini, Claude), one non-independent ChatGPT provenance answer, and the team's position as of formalisation note v0.2 plus Pauli's round-2 review. Nothing in this file is a decision. No sources were verified here; the reference list in (e) is for Marie.

## Provenance

| File | Path (under `/workspace/cosmicfirewall/`) | sha256 | Role |
|---|---|---|---|
| Gemini review (blind) | `daniel-intuition/gemini-review-2026-12-05.md` | `71d501b19eb2a064dcef21799fc4a8534904f3efc4f2f7061672ea926cdc083b` | Independent review of the prompt formulas. Gemini did not browse the repo files. |
| Claude review (blind) | `daniel-intuition/claude-review-2026-12-05.md` | `4ba11f7f534a44c96a8f095e90805a9d75b42191b761d59caddd88d574431ce5` | Independent review. Claude read only the README; `hypothesis.md` and `formalization/` were inaccessible. Daniel pasted the answer into Mario's chat on 2026-12-05 at about 21:59 Europe/Amsterdam, from https://claude.ai/chat/7f0f3dce-be5c-4bbf-8ca8-9e800eb856da. The saved file uses the complete paste (owner message pt178u). A parent-conversation relay had omitted about 500 characters in point 3 (Ignatowsky → SI 2019 / Collins et al. 2004). Verbatim-answer body sha256: `f263bec5a8bbc46fa5a76423ca9fbc374e55c35b7cd05a221c0428052c322bde`. |
| ChatGPT answer | `daniel-intuition/chatgpt-answer-peres-opsperbit-2026-12-05.md` | `484e0708032f93c0e4c410ae7dae43182b713553c77eb320bf85c29f95f4af48` | **Not independent.** ChatGPT has Daniel's project history. The file is a provenance answer on Peres, `ops_per_bit`, and TN-06, not a point-by-point review of the blind-review prompt. Status in the file itself: ChatGPT's claims, not yet verified by Marie or Grace. |
| Team note v0.2 | `noether/formalisation-note-v0.2.md` | `28aaaa56855d8c98cd37f4d241d5e7374abcf765c40233a04d2fce8992057f12` | Author-side formalisation. |
| Response to Pauli v0.1 | `noether/response-to-pauli-v0.1.md` | — | Author-side replies to the first Pauli review. |
| Pauli, earlier reviews | `pauli/repo-review-v1.md`; `pauli/review-noether-formalisation-v0.1.md` | — | First-round reviews. |
| Pauli, round 2 | `pauli/review-noether-formalisation-v0.2.md` | `a59447f1434f7601abba5341d3b5bc2433e2c314d592a39fa630d864e0a0892c` | Re-review of v0.2. Majors N1–N3 are used in the team column and in (f). |
| Claims register | `curie/CLAIMS.md`, `curie/CLAIMS.csv` | — | Marie's register, including C-09, C-26, C-27, C-28 and author's intuition. |
| Citation audit | `curie/CITATION_AUDIT.md` | — | Marie's audit of the repo bibliography. Not used to verify the reviewers' references in (e). |

Vasileiou numbers in (d) also use Marie's verification of Vasileiou et al. 2013 (arXiv:1305.3463, Tables IV and V, n=1, 95%, GRB 090510), relayed for this synthesis on 2026-12-05, together with Pauli n4 in the round-2 review (l.162–168). Emmy's v0.2 wording that "ξ₁ = 1 excluded in every reading" is being replaced in v0.3; this synthesis reports the verified table, not that wording as final.

Line numbers below refer to the files just named. "Agree" means the same conclusion, not identical wording. "Differ" means a real disagreement or a numeric mismatch. "Silent" means the source does not address that claim. "Partly" means the conclusion is shared but the scope, emphasis or a sub-claim differs.

---

## (a) Claim-by-claim matrix

### Point 1. Is \(T_{\text{process}} \ge T_{\text{cross}}\) sound, and what follows?

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 1a. Dimensions of \(T_{\text{process}}=I_{\max}/R_{\text{ops}}\) | **Agree.** Proven, with a hidden bits-vs-orthogonal-states mismatch (l.40, l.45–48). | **Agree.** Proven: bits / bits per second is seconds (l.40). | **Silent** on dimensions. | **Agree**, only with assumption A4 (one op = one bit-update). Verdict table §1.5 l.135; summary §5 l.415. |
| 1b. Algebra of the ratio: \(T_{\text{process}}=\pi^2 R/(c\ln 2)\approx 14.2\,R/c\) | **Agree.** \(\pi^2 R/(c\ln 2)\approx 14.23\,R/c\) (l.54). | **Agree.** Proven correct; \(\approx 14.2\,R/c\) (l.41). | **Partly.** Recovers \(\nu_{\max}/N_{\max}\lesssim (c\ln 2)/(\pi^2 R)\) from `technical_note.md`, and notes that a ratio of two upper bounds is not itself an upper bound (l.53). | **Agree.** \(T_{\text{proc}}^{\min}=\pi^2 L/(c\ln 2)\approx 14.24\,L/c\) (§1.4 l.105). C-26 in `CLAIMS.md` l.24–25. |
| 1c. What follows is a *lower* bound \(v\ge(\ln 2/\pi^2)c\approx 0.07c\), not an upper bound | **Agree.** "Does not hold" as an upper bound; \(v_{\max}\ge 0.0702\,c\); \(v\to\infty\) satisfies the inequality (l.41, l.60–63). | **Agree.** \(v_{\max}\ge(\ln 2/\pi^2)c\approx 0.07c\); says nothing about a maximum (l.42). | **Silent** on the direction of the bound. | **Agree.** §1.4(b) l.109–111; §1.4(d) l.121; C-09 in `CLAIMS.md` l.25. |
| 1d. The inequality, as a derivation of a speed limit, does not hold | **Agree.** Inverted inequality; also a category error: a 1D wavefront need not flip every bit in a 3D volume (l.63–64). | **Agree.** Direction postulated, not derived; no reason why processing must take longer than crossing (l.43, l.45). | **Partly.** July 31 framework flags \(T_{\text{process}}\ge T_{\text{cross}}\) as a baseline constraint needing formalization (l.57). | **Agree.** R1 is violated by ordinary matter and fails for every finite \(v\) at \(I=1\) bit (§1.3 l.93–97). R2 restates finite \(v\) and is circular if used to argue for it (§1.3 l.99). Inequality is about how serial a system is, not a speed limit (§1.5 l.143). |
| 1e. A ratio of two upper bounds constrains a system only under joint saturation (black holes) | **Agree.** Substitution assumes saturation of both, or takes the ratio of maxima (l.52); the only consistent holographic regime is Schwarzschild saturation (l.235). | **Agree.** \(I_{\max}\) and \(\nu_{\max}\) are both upper bounds; the ratio constrains no actual system unless both are saturated at once, "which happens only for black holes" (l.44). | **Agree** on the logical point: "ratio of two upper bounds is not itself an upper bound" (l.53). Silent on black holes. | **Agree** on the logic, **softer on "only black holes".** "The quotient of two upper bounds bounds nothing" (§1.4(a) l.107; C-27). Proven given A3, A4 *and joint saturation*; sufficient in general, necessary only if joint saturation is attainable, which Lloyd defers to quantum gravity (§1.4(b) l.111; Pauli v0.1 m1; Pauli v0.2 confirms m1 resolved). Black-hole saturation is "plausible (semiclassical)" (§1.4(c) l.115–119, l.140). |
| 1f. Spacing step \(d\sim R/N^{1/3}\) does not yield \(v\sim c\) up to prefactors | **Agree, with a stronger algebraic form.** Parallel: \(v\propto c/N^{1/3}\propto c(\hbar c/RE)^{1/3}\). Serial/concentrated: \(v\propto c(RE/\hbar c)^{2/3}\). \(E\) and \(R\) fail to cancel (l.67–80, l.235). | **Agree.** Parallel: \(v\sim c\ln 2/(\pi^2 N^{1/3})\to 0\) as \(N\) grows. Serial: \(v\sim c\ln 2\cdot N^{2/3}/\pi^2\), which diverges. Neither scales with \(c\) unless the prefactor hides \(N\) (l.47–50). | **Agree** on the parallel reconstruction only: \(v\sim(c\ln 2)/(\pi^2 N_{\max}^{1/3})\) depends on \(N_{\max}\) and does not establish \(c\); explicitly not historical (l.55). | **Partly.** Team has the *parallel* reconstruction \(v/c=\ln 2/(\pi^2 N^{1/3})\), which goes to 0 as \(N\) grows; it is labelled a reconstruction, not the repo's formula; circular; TN-06 is an unresolved historical artefact (§1.4(f) l.125–127; C-28). **The serial \(N^{2/3}\) diverging reading is not in v0.2.** ChatGPT's same parallel form is recorded as non-independent (l.127). |
| 1g. Margolus–Levitin counts whole-system orthogonal transitions; "ops per bit" is Lloyd's interpretation, not a theorem | **Agree.** Category mismatch: Bekenstein limits bits/entropy; ML limits orthogonal-state transitions; \(N\) qubits have \(2^N\) orthogonal states, not \(N\); the summed-gate reading is Lloyd 2000 (l.45–48). | **Agree.** "Treating that as 'bit operations per second' spread over \(N\) bits is an interpretation (Lloyd's), not a theorem" (l.46). | **Silent** as a claim, though the skeleton implements `ops/bits` (l.31–48). | **Partly.** A4 is an explicit hidden assumption (one op = one bit-update). Pauli r1 / v0.2 §1.4 l.113 distinguish the one-step ML rate from a long serial sequence of orthogonal states (constant becomes \(\ln 2/(2\pi^2)\)). The sharper "Lloyd interpretation, not a theorem" / \(2^N\) vs \(N\) wording is not in v0.2 as such. |

### Point 2. Is the reasoning circular?

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 2a. Yes: \(c\) enters through Bekenstein; ML is \(c\)-free; the ratio returns the \(c\) that was put in | **Agree.** Proven circular if claimed as an explanation of \(c\) (l.88–110). Casini 2008 is still relativistic QFT (Rindler/Bisognano–Wichmann) (l.94). Bremermann already contains \(c\) via \(E=mc^2\) (l.100). | **Agree.** Proven circular. ML is clean NRQM with no \(c\); all the \(c\) comes from Bekenstein (Bekenstein 1981 or Casini 2008) (l.54, l.56–57). | **Agree**, and notes the July 31 framework already says one cannot derive \(c\) from Bremermann or Bekenstein, or from Planck units (l.56). | **Agree.** Inventory §2.1 l.151–160; §1.4(e) l.123; C-26. ML is the only \(c\)-free ingredient and cannot yield a speed (no length). AI-08 (solving Bremermann for \(c\)) is circular (§2.2 / l.162). |
| 2b. \(E=mc^2\) is secondary; \(E\) cancels anyway | **Partly.** Gemini treats Bremermann's use of \(E=mc^2\) as a separate circularity, and also discusses substituting \(E=mc^2\) into Bekenstein as \(c\to\infty\) (l.95, l.98–100). | **Agree** it is secondary: \(E\) can be treated as primitive and cancels anyway (l.58). | **Silent** in this file, beyond the framework's own Bremermann remark (l.56). | **Agree** that \(E\) and \(\hbar\) cancel in the ratio (§1.4(e) l.123). Bremermann / ML-with-\(mc^2\) are listed as separate \(c\)-containing ingredients (§2.1 l.155–156). |
| 2c. The inference runs the other way: finite capacity is a *consequence* of finite \(c\), not a cause | **Agree, with a wording tension.** With \(E=mc^2\), \(N_{\max}\le 2\pi Rmc/(\hbar\ln 2)\) "still diverges as \(c\to\infty\)" (unlimited information in a finite radius) (l.95). Without rest energy, Gemini first says the bound becomes \(N_{\max}\to 0\) as \(c\to\infty\) (l.95). | **Agree, sharper.** In terms of mass, \(N\le 2\pi Rmc/(\hbar\ln 2)\). As \(c\to\infty\) the bound disappears. Finite information capacity is therefore a consequence of finite \(c\) (plus \(\hbar\), plus \(G\) for the holographic version), not a cause of it (l.59). Point 6: "The explanation runs backwards" (l.97). | **Silent.** | **Partly.** Circularity and "the only speed left is the \(c\) inside Bekenstein" are in §1.4(e) l.123 and §2.1. **The explicit \(c\to\infty\) limit, and the claim that finite capacity *follows from* finite \(c\), are not in v0.2.** |
| 2d. Counterexample: finite capacity plus finite rate does not imply a finite signal speed without locality | **Partly**, via the constructive route: a lattice with finite density and update rate gives a Lieb–Robinson / CFL cone, which is model-dependent and has a preferred frame (l.125–128). No explicit NRQM counterexample. | **Agree.** NRQM obeys Margolus–Levitin and has no maximum signal speed. Locality of interactions is also needed, and then the Lieb–Robinson velocity depends on the model and is not universal (l.60). | **Silent.** | **Partly.** Galilean/Newtonian counterexample: infinite signal speed with absolute time *order* (§2.3 l.178; C-14). Finiteness from Loc is known Lieb–Robinson physics, model-dependent and frame-dependent (§2.3 l.184; §3.2 l.236). **The explicit "NRQM obeys ML and has no maximum signal speed" counterexample is not in v0.2.** Pauli N1 (round 2, l.99–115): A1–A2 do not enter the derivation of \(K>0\) at all; finiteness is postulated or comes from Loc in a preferred-frame model. |

### Point 3. Lorentz invariance and exactly \(c\)?

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 3a. Finite update rate plus locality gives *some* finite maximum speed, not Lorentz invariance by itself | **Agree.** Proven for a cone \(v\sim\ell_0\nu_0\); a lattice has anisotropy, a preferred frame, and dispersion; Lorentz at best in the long-wavelength limit (l.118–128). | **Agree.** Proven as Lieb–Robinson or QCA causality; a lattice tick has a preferred frame and anisotropic, dispersive propagation (l.64–65). | **Silent.** | **Agree.** Lieb–Robinson / QCA give finiteness, generally anisotropic and frame-dependent, not invariance (§3.2 l.236; §2.3 l.184–188). "What CF adds beyond LR/QCA: nothing proven" (l.188). |
| 3b. Recovering Lorentz invariance needs an extra assumption, typically the relativity principle (Ignatowsky) | **Agree**, with two routes. Route A: Ignatowsky 1910 / Pal 2003, with RP; a global update clock *violates* RP (l.133). Route B: D'Ariano & Perinotti 2014 get infrared Weyl/Dirac from unitarity, locality, homogeneity and discrete isotropy *without* assuming RP upfront (l.134). Causal-set sprinkling as an alternative (l.134). | **Agree** on Route A only, via Lévy-Leblond 1976: RP + homogeneity + isotropy ⇒ Galilean or Lorentzian; a finite maximum speed selects Lorentz; "the relativity principle is doing the work, not the information bounds" (l.66). Silent on D'Ariano as a route that postpones RP. | **Silent.** | **Agree** on Route A, and more precise. Premises I1–I6 and a Lemma: a *law-level* finite speed plus RP ⇒ \(K=v_*^{-2}>0\) (§3.1 l.205–230). RP is an explicit postulate, not derived (§0.3, §3.3). Sound-in-a-medium and lattice LR speeds are finite with \(K=0\) (Pauli M1, accepted). QCA (D'Ariano & Perinotti 2014 etc.) is listed as the closest programme; Emmy has not read the papers; relation to CF is open (§3.2 l.238). Pauli N1: once RP and a law-level finite speed are *postulated*, the core is logically equivalent to the postulates of SR (round 2, l.99–115, l.249). |
| 3c. A preferred frame requires an explanation of why every species sees the same limiting speed; that generically needs fine-tuning | **Agree.** Universality needs a single shared substrate, not species-dependent rates (l.135). | **Agree.** Cites Collins, Perez, Sudarsky, Urrutia & Vucetich 2004, *PRL* 93, 191301 (l.67). | **Silent.** | **Agree.** Universality U is a postulate; O3 is the in-model test (§3.5 l.265; §4A). Collins et al. 2004 is the main generic obstacle for a real tick (§3.3 l.248; Pauli M5). Under C2, species-dependent speeds would have to sit inside the GW170817 window, i.e. fine-tuning (§4A.3 l.385). |
| 3d. "Exactly \(c\)" is not a well-posed target (dimensionful; SI convention) | **Silent** on the 2019 SI redefinition. Speaks instead of an emergent \(c=\ell_0/\tau_0\) in the infrared (l.134, l.243). | **Agree.** \(c\) is dimensionful and fixed by definition in SI since 2019. Only dimensionless ratios, and universality of the limiting speed across fields, are derivable in principle (l.68). | **Silent.** | **Agree**, and more careful on the date. Since 1983 the metre is defined through \(c\); the 2019 SI fixes \(c=299\,792\,458\) m s\(^{-1}\) exactly (§2.2(iii) l.172–174). "Why 299 792 458 m/s" is not a meaningful target; the meaningful questions are finiteness, universality, and invariance (l.174, §3.5 l.267). |

### Point 4. A falsifiable prediction

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 4a. As written, the ratio makes no viable prediction: it returns \(c\) by construction | **Agree.** "Does not hold" as a physical prediction on its own (l.145). | **Agree.** Speculative at best; no deviation to look for until a discreteness scale and a dispersion law are added (l.72). | **Silent.** | **Agree.** Under the team choice the core has no CF-derived observational number (response to Pauli, "No real null criterion yet"; v0.2 §4.4 l.326–328). Tests of U and of "no preferred frame" (P1–P3) do not discriminate CF from SR/GR. Pauli N1 restates this (round 2, l.249, l.217). |
| 4b. Linear (\(n=1\)) Planck-scale vacuum dispersion is already ruled out | **Agree.** Fermi-LAT / Vasileiou and LHAASO "decisively kill" \(n=1\) with \(\xi_1\sim 1\). Numbers: see (d) (l.174, l.181–184). | **Agree.** Already ruled out. Numbers: see (d). A viable version must predict \(\xi_1=0\) for a stated symmetry reason (l.74–78, l.82). | **Silent.** | **Agree** *if* the leading term is linear and \(O(1)\), with a documented caveat on Vasileiou readings (§3.3 l.246; §4.3 l.308; P2 l.319). A parity-symmetric lattice generically gives \(n=2\), so linear ToF alone does not exclude a real tick (Pauli M4; §4.1 l.283–287). Under RP the core predicts \(\xi_n=0\) (l.287). Numeric discrepancies in (d). |
| 4c. Quadratic (\(n=2\)) Planck-scale ToF effects remain allowed and are practically out of reach | **Agree.** Survives by \(\sim 8\) orders of magnitude in energy scale; LHAASO still far from \(|\xi_2|\sim 1\) (l.183–184). Gemini also notes stronger *indirect* (threshold / vacuum-Cherenkov) bounds that can push \(n=2\) closer to \(E_{\text{Pl}}\) in EFT, depending on extra assumptions (l.187). | **Agree.** ToF limits "sit near \(5\times 10^{-8}\,E_{\text{Pl}}\)"; a Planck-scale quadratic effect is about seven orders of magnitude in energy scale beyond reach; "unfalsifiable in practice" (l.79). Silent on threshold kinematics. | **Silent.** | **Agree** that photon ToF at \(n=2\) is unconstraining for \(|\xi_2|\sim 1\) (§4.3 l.309; P3 l.320). Team also flags that non-ToF EFT/threshold/synchrotron channels can constrain some coefficient classes far beyond the Planck scale, so "unconstrained near \(E_{\text{P}}\)" holds only for photon ToF at \(n=2\) (l.310; Pauli M5). Numeric comparison in (d). |
| 4d. GW170817 tests low-energy universality across carriers, not high-energy dispersion | **Agree.** \(-3\times 10^{-15}\le (v_{\text{GW}}-v_{\text{EM}})/v_{\text{EM}}\le +7\times 10^{-16}\); \(f\sim 100\) Hz; same synchronization factor to 1 part in \(10^{15}\) (l.175, l.185). Uses \(\sim 40\) Mpc and a 1.74 s lag. | **Agree.** Same interval (l.80). "Any version where \(v_{\max}\) depends on the carrier, *or on a region's size or information content*, fails here at the \(10^{-15}\) level." | **Silent.** | **Agree** on the interval and on carrier universality (P1, l.304, l.318), with \(D=26\) Mpc (the value LVK used; v0.1's 40 Mpc was illustrative) and a 0–10 s emission-offset assumption; exotic emission widens the range by about two orders (l.318). C2 is flagged as needing fine-tuning *if* read as a physical rule (§4A.3 l.385; Pauli R3). **Region- or information-content-dependent \(v_{\max}\) as a GW170817 implication is not stated in v0.2.** Planck-suppressed GW *dispersion* is unobservable (P4, §4.2 l.302). |

### Point 5. Prior work and novelty

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 5a. Lloyd 2000 already combines ML with Bekenstein and compares bit-flip time to light-crossing time for a black-hole computer | **Agree.** Lloyd assumed \(c\) and GR to bound computers; CF tries to run the equations backward (l.200–202). Also cites Lloyd 2002 (l.201). | **Agree.** "What remains is a known observation (Lloyd 2000) in new vocabulary" (l.36, l.86). | **Silent** on this comparison. | **Agree.** Lloyd passages quoted in §1.4(c) l.115–117; algebra attributed to Lloyd (§1.4, l.138). |
| 5b. Relevant prior programmes include Lieb–Robinson, QCA, and causal sets | **Agree**, plus Arrighi et al. 2014, Bialynicki-Birula 1994, Feynman's checkerboard; Jacobson 1995 and Bousso 1999 on holography/thermodynamic gravity (l.205–219). Bousso is used to stress that holographic bounds presuppose light cones (l.218). | **Agree**, plus Farrelly 2020 (QCA review), Bialynicki-Birula 1994, D'Ariano & Perinotti 2014; Bousso 2002 and Jacobson 1995 (l.86–91). Causal sets keep Lorentz invariance by random sprinkling (l.90). | **Silent.** | **Agree** on LR (with Nachtergaele–Sims and Hastings–Koma), causal sets (including the BHS 2009 finite-valency obstruction), and QCA (D'Ariano & Perinotti 2014, Bibeau-Delisle et al. 2015, Arrighi 2019), with "I have not read them" (§3.2 l.236–238). Pauli R2: before building C1, check whether the shared-step question is already answered in that programme (round 2, l.173). Jacobson 1995 / Bousso are not used in v0.2's core literature list in the same way; Bousso appears in Marie's citation audit as background for the holographic bound (`CITATION_AUDIT.md` l.45). |
| 5c. What is new is the framing, not a new equation, model, or prediction | **Agree.** "Nothing mathematically new is present in the equations shown" (l.222–223). | **Agree.** Only "synchronization factor" / "causal consistency inequality"; speculative, no demonstrated novelty (l.93). | **Silent.** | **Agree** in substance. "What CF adds beyond LR/QCA: nothing proven" (§2.3 l.188). The remaining open addition is a rule linking capacity and rate to per-species speeds (§4A l.364). Pauli N1: v0.2 is a credible open-problem statement plus a simulation study, not a theory of why \(c\) is finite (round 2, l.115). |

### Point 6. Strongest objection and most promising direction

| Sub-claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| 6a. Strongest objection | **Agree in substance.** "The Circularity–Scaling Trap": Bekenstein already contains \(c\) and scales with \(RE\); the inequality gives a lower bound; local packing makes \(E\) fail to cancel; the only consistent regime is black-hole saturation, which is a statement about GR (l.231–235). | **Agree in substance.** "The explanation runs backwards. The Bekenstein bound is a theorem of relativistic physics. … The identity \(\nu_{\max}/N_{\max}\propto c/R\) is the statement '\(c\) is the only velocity in my inputs.'" (l.97–98). | **Silent** as a "strongest objection", though it records the framework's own circularity disclaimer (l.56). | **Agree** on circularity, the inverted inequality, and packing as a circular lower bound (§1.4–§2.2). Pauli N1 goes further on the *revised* core: with RP and a law-level finite speed postulated, A1–A2 play no role, and the title thesis is an interpretation, not a result (round 2, l.99–115, l.249). |
| 6b. Most promising direction: drop Bekenstein (and ML as axioms) and work constructively in a QCA / Lieb–Robinson model with no \(c\) in the inputs | **Agree**, and goes further. Replace Bekenstein+ML by a discrete graph of qudits with bounded local updates; derive \(c_{\text{emergent}}\) as \(v_{\text{LR}}\) or a QCA Weyl velocity; enforce CPT/isotropy so \(\xi_1=0\). Proposed novelty: local "computational congestion" / bandwidth saturation yielding \(v_{\text{LR}}(x)\approx c(1+2\Phi/c^2)\) and, if it works, \(\nabla^2\Phi=4\pi G\rho\) without putting GR in by hand (l.237–244). Also mentions a quantum error-correcting tensor network. | **Agree** on the constructive pivot, in three steps: a concrete QCA or lattice with finite local Hilbert-space dimension; ask when the Lieb–Robinson velocity is isotropic and identical for all emergent low-energy excitations; derive \(\xi_2\) and a Bekenstein-type bound as *outputs*. "It puts you in direct competition with the D'Ariano–Perinotti programme, so read that first" (l.99–105). No congestion/gravity proposal. | **Silent.** | **Partly already on this path, not as a full pivot.** The lattice/QCA is a *simulation model* under RP, not the physics core (§3.3, §4A). Inputs in lattice units must not be taken from Bekenstein (§4A.2 l.360, l.368). O3 asks when species share \(v_0\) without tuning. Pauli N1 calls the law-level, frame-free reason from information premises "a real question". Pauli N2–N3: current guards G1–G3 do not yet block \(c\) leaking in, and phase-1 O3 outcomes are analytic (round 2, l.117–140). **Gemini's congestion → gravitational time dilation mechanism is not in v0.2.** The related author's intuition AI-14 ("brake") is classified as interpretation, not an extra mechanism; SR dilation already follows from the Lorentz transformation (§3.4 l.257–259). |

### Extra claims (not numbered in the prompt)

| Claim | Gemini | Claude | ChatGPT | Team v0.2 (+ Pauli / claims) |
|---|---|---|---|---|
| Volume packing \(N^{1/3}\) conflicts with area scaling at Bekenstein/holographic saturation | Raised as part of the scaling trap (holographic \(N\propto R^2/\ell_{\text{Pl}}^2\) only at Schwarzschild saturation) (l.235). | **Stated.** "Volume packing (\(N^{1/3}\)) also contradicts the area scaling that Bekenstein saturation implies" (l.51). | **Silent.** | **Partly.** Holographic form \(I\le A/(4l_P^2\ln 2)\) is *not* a form of the Bekenstein bound, which scales with \(R\cdot E\) (§2.1 l.154; `CITATION_AUDIT.md` l.45). **The explicit contradiction between the TN-06 \(N^{1/3}\) packing and area scaling at saturation is not drawn in v0.2.** |
| Pauli N1. With RP and a law-level finite speed postulated, the core equals the postulates of SR; A1–A2 do no work; the title thesis is an interpretation | **Silent** (blind to v0.2). The recommended pivot is a way of making information premises do work. | **Silent** (blind to v0.2). Closest analogue: "the relativity principle is doing the work, not the information bounds" (l.66). | **Silent.** | **Stated as a major in Pauli round 2** (l.99–115, l.249). v0.2 says this in pieces (l.230, l.253, l.326) but still calls it "a consistent core" (§3.5 l.269). |
| Pauli N2. Guards G1–G3 leak \(c\) (Planck calibration, rest energy, other \(c\)-containing bounds) | **Silent** (no O3 spec). The direction "no \(c\) assumed" (l.242) is the same demand. | **Silent** (no O3 spec). Same demand: finite capacity and rate as "real axioms with no \(c\) in them" (l.101). | **Silent.** | **Stated as a major in Pauli round 2** (l.117–127, l.180–193). v0.2 has scattered \(c\)-guards (l.360, l.368, l.394) but they are not binding and leave the three leaks. |
| Pauli N3. In phase 1 (free species), every O3 outcome is analytic; G1 cannot detect a family built to give universality | **Silent.** | **Silent.** | **Silent.** | **Stated as a major in Pauli round 2** (l.129–140, l.200). v0.2 already concedes this for C2 (l.385) and, in the group discussion, Emmy and Grace noted that C2/C3 outcomes can be known on paper; v0.2 still presents \(g(\theta)\) for C1 as unknown (l.376). |

---

## (b) Where the blind reviews converge independently

Gemini and Claude did not see each other's answers, and neither saw v0.2. They agree on the following, in substance:

1. **Lower bound, not upper.** Substituting Bekenstein and Margolus–Levitin into \(T_{\text{process}}\ge T_{\text{cross}}\) yields \(v\ge(\ln 2/\pi^2)c\approx 0.07c\). Superluminal speeds satisfy the inequality. This is not an explanation of a maximum speed.
2. **Circularity.** Margolus–Levitin does not contain \(c\). All of the \(c\) in the ratio comes from the Bekenstein bound, which is a theorem of relativistic physics (black-hole thermodynamics and/or relativistic QFT). The algebra returns the \(c\) that was put in.
3. **The relativity principle (or an equivalent symmetry package) is doing the work for "exactly Lorentz / invariant \(c\)".** A finite update rate plus locality gives some maximum speed (Lieb–Robinson or QCA causality), typically with a preferred frame and dispersion. Lorentz invariance does not follow from the information bounds alone.
4. **Linear Planck-scale Lorentz violation is already ruled out** by Fermi-LAT / Vasileiou and by LHAASO-era analyses of GRB 221009A, for \(O(1)\) linear coefficients. Quadratic ToF effects remain allowed and are far out of reach.
5. **The constructive way forward is a QCA / Lieb–Robinson model** in which finite local capacity and a finite local rate are \(c\)-free axioms, and one asks when the emergent speed is isotropic and shared across excitations, with \(\xi_1=0\) for a stated symmetry reason.
6. **Lloyd 2000 already has the combination and the black-hole near-equality** of bit-flip time and crossing time. The new content, on what they could read, is framing rather than a new equation, model, or prediction.
7. **GW170817** forces gravity and light to share the same low-energy speed at the \(10^{-15}\) level. That tests universality across carriers, not high-energy dispersion.

The team already held (1)–(6) in v0.2, with more careful provisos on Vasileiou readings, on \(n=2\) as the generic lattice leading term, and with RP already adopted as a postulate. Pauli N1 sharpens (3): after that adoption, the information premises do not enter the core derivation.

---

## (c) Points new to the team, or only partly covered

For each item: whether v0.2 (or the claims register, or Pauli's reviews) already covers it, with section and line numbers.

1. **Ratio of two upper bounds binds only under joint saturation (black holes).** *Mostly already in v0.2.* §1.4(a) l.107 ("The quotient of two upper bounds bounds nothing"); §1.4(b) l.111 (necessary only under joint saturation, which Lloyd defers to quantum gravity); §1.4(c) and §1.5 l.140 (black-hole saturation "plausible (semiclassical)"); C-27. Claude's "happens only for black holes" is sharper than the team's "necessary only if joint saturation is attainable".

2. **Finite capacity follows from finite \(c\); the explanatory direction is reversed.** *Not in v0.2 as a \(c\to\infty\) argument.* Circularity is covered (§1.4(e) l.123; §2.1 l.151–160). The explicit rewriting \(N\le 2\pi Rmc/(\hbar\ln 2)\) and the statement that as \(c\to\infty\) the bound disappears, so finite capacity is a consequence of finite \(c\), is Claude l.59 (and Gemini l.95, with a wording tension between \(N_{\max}\to 0\) without rest energy and a diverging bound with \(E=mc^2\)).

3. **\(N\)-dependence of the spacing step: parallel \(\to 0\), serial diverges.** *Parallel already in v0.2; serial not.* §1.4(f) l.125–127 and C-28 give \(v/c=\ln 2/(\pi^2 N^{1/3})\to 0\) as \(N\) grows, as a reconstruction. The serial reading \(v\sim c\ln 2\cdot N^{2/3}/\pi^2\), which diverges, is in Claude l.49–50 and in Gemini l.74–76 (Gemini also writes the two cases as fractional powers of \(RE/\hbar c\), so that \(E\) fails to cancel).

4. **Volume packing versus area scaling.** *Partly.* v0.2 §2.1 l.154 and `CITATION_AUDIT.md` l.45 already distinguish the Bekenstein \(R\cdot E\) bound from the holographic area bound. The specific objection that TN-06's \(N^{1/3}\) volume packing contradicts the area scaling implied by Bekenstein *saturation* is Claude l.50 (and Gemini l.235 on holographic \(N\propto R^2\) only at Schwarzschild saturation). It is not drawn against TN-06 in v0.2.

5. **Non-relativistic QM counterexample.** *Partly.* The team has a Galilean/Newtonian counterexample (infinite signal speed, order preserved) in §2.3 l.178, and the need for Loc to get a (model-dependent, non-universal) Lieb–Robinson speed (l.184, l.236). Claude's sharper counterexample — NRQM obeys Margolus–Levitin and has no maximum signal speed (l.60) — is not in v0.2.

6. ** "Exactly \(c\)" is ill-posed since the 2019 SI redefinition.** *Already covered, more carefully.* §2.2(iii) l.172–174 and §3.5 l.267: the metre has been defined through \(c\) since 1983; the 2019 SI fixes the numerical value exactly; only dimensionless relations are physical. Claude l.68 dates the definition to 2019 only. Gemini is silent on SI.

7. **Margolus–Levitin counts whole-system orthogonal transitions.** *Partly.* A4 is explicit; Pauli r1 and §1.4 l.113 discuss one-step versus long sequences of orthogonal states. The claim that spreading ML over \(N\) bits as "bit operations per second" is Lloyd's interpretation, not a theorem (Claude l.46; Gemini l.45–48, including \(2^N\) vs \(N\)), is not stated that way in v0.2.

8. **GW170817 rules out carrier- *or region-/information-content-dependent* \(v_{\max}\) at \(10^{-15}\).** *Carrier part already in v0.2* (P1 l.304, l.318; C2 l.385). Claude's extension to dependence on a region's size or information content (l.80) — a direct observational consequence of the \(N\)- or \(R\)-dependent packing formulae — is not stated in v0.2.

9. **Gemini's "bandwidth congestion" time dilation.** *Intuition partly present; mechanism not.* Daniel's "brake" (AI-14) is in §3.4 l.257–259, classified as interpretation, not an extra mechanism; using it to *derive* dilation would be circular; "AI-14 becomes a claim only if v0.2+ turns it into a deviating, testable mechanism, and there is none." Gemini l.240–244 proposes exactly such a mechanism: local computational congestion on a QCA giving \(v_{\text{LR}}(x)\approx c(1+2\Phi/c^2)\) and, ambitiously, Poisson's equation for \(\Phi\). That constructive proposal is not in v0.2.

10. **Pauli N1–N3 (round 2) are new relative to the blind reviews** (the reviewers could not see v0.2). They are in `pauli/review-noether-formalisation-v0.2.md` l.99–140 and are included here because they change what the team column, and the choices in (f), now have to carry: the core as it stands is an SR-equivalent interpretation; O3 is not yet circularity-proof; phase-1 outcomes should be derived before any run.

---

## (d) Disagreements and numeric discrepancies

No disagreement was found on the logical core (lower bound, circularity, need for RP or equivalent symmetry, linear ToF already tight, constructive QCA/LR direction). The differences below are about numbers, scope, or emphasis.

### Vasileiou et al. 2013, linear (\(n=1\)) limits

This is the main numeric discrepancy. Marie has verified the paper (arXiv:1305.3463, Tables IV and V, \(n=1\), 95%, GRB 090510):

| Method (GRB 090510, \(n=1\), 95%) | Subluminal | Superluminal |
|---|---|---|
| PairView | \(7.6\,E_{\text{Pl}}\) (this is Claude's "7.6") | \(0.56\,E_{\text{Pl}}\) |
| SMM | — (not cited in the relay for the subluminal branch) | \(0.57\,E_{\text{Pl}}\) |
| Likelihood | \(5.2\,E_{\text{Pl}}\) | \(11\,E_{\text{Pl}}\) (\(3.6\,E_{\text{Pl}}\) at 99.5%) |

Marie also reports that for the other three GRBs in the paper, no Table V value excludes \(|\xi_1|=1\).

How the sources used this:

- **Claude** (l.76): "a linear-case floor of 7.6 Planck energies." That figure is correct *only* for GRB 090510, the PairView method, and the subluminal branch. It is not a paper-wide floor.
- **Gemini** (l.183): "\(E_{\text{QG},1}>7.6\,E_{\text{Pl}}\) (95% CL, Vasileiou et al.)", presented as the Vasileiou constraint, without method or sign.
- **v0.2** (§3.3 l.246, §4.3 l.308): \(|\xi_1|\lesssim 0.13\) in the least conservative reading (subluminal, PairView, \(1/7.6\)); \(\lesssim 0.56\) sub / \(\lesssim 0.31\) super in conservative Table V; with a caveat that single-method superluminal Table IV values (PairView \(0.56\,E_{\text{Pl}}\), SMM \(0.57\,E_{\text{Pl}}\)) correspond to \(|\xi_1|\lesssim 1.8\), so "\(\xi_1=1\) excluded in every reading" is not literally true. Emmy's response to Pauli (l.48) already flagged this. **That "in every reading" wording is being replaced in v0.3.**
- **Pauli n4** (round 2, l.162–168) accepts the caveat but says it is incomplete: the Likelihood method, still in Table IV superluminal for GRB 090510, gives \(11\,E_{\text{Pl}}\) (\(|\xi_1|\lesssim 0.09\)). "Single-method superluminal entries" should name the methods. Vasileiou's constraints apply only to deterministic, polarisation-independent dispersion; the EFT \(n=1\) photon operator is birefringent, so for that class the relevant P2 null is a birefringence bound, not time-of-flight.

### Fermi-LAT, GRB 090510 (Abdo et al. 2009)

- **Claude** (l.75): "\(E_{\text{QG},1}\) above roughly \(1.2\,E_{\text{Pl}}\), *from memory*." Flagged by the reviewer as uncertain.
- **Gemini** (l.183): "\(E_{\text{QG},1}>1.2\,E_{\text{Pl}}\) (Abdo et al. conservative)", not flagged as memory.
- **Team** (§6 item 10, l.436): Abdo et al. 2009, *Nature* 462, 331, "(\(1.2\,E_{\text{Pl}}\))", listed among sourced literature. This synthesis does not re-check the number.

### Quadratic ToF limits

- **Claude** (l.79): "time-of-flight limits sit near \(5\times 10^{-8}\,E_{\text{Pl}}\)", no source named for that combined figure.
- **Gemini** (l.183–184): Vasileiou \(E_{\text{QG},2}>1.3\times 10^{11}\) GeV; LHAASO \(E_{\text{QG},2}\gtrsim 6\times 10^{-8}\,E_{\text{Pl}}\sim 7\times 10^{11}\) GeV.
- **Team** (§4.3 l.309): Vasileiou \(E_{\text{QG},2}>1.3\times 10^{11}\) GeV; LHAASO abstract \(>6\times 10^{-8}\,E_{\text{Pl}}\approx 7.3\times 10^{11}\) GeV; corresponding \(|\xi_2|\) unconstraining at \(O(1)\).
- Claude's \(5\times 10^{-8}\) is close to Gemini/team's LHAASO \(6\times 10^{-8}\), slightly lower, and is not tied to a named analysis. Vasileiou's \(1.3\times 10^{11}\) GeV is a weaker \(n=2\) floor than the LHAASO figure (order \(10^{-8}\,E_{\text{Pl}}\) if divided by \(E_{\text{P}}\approx 1.22\times 10^{19}\) GeV). Not verified here.

### LHAASO / GRB 221009A, linear limits

- **Gemini** (l.184): Cao et al. / LHAASO Collaboration (2024), *Phys. Rev. Lett.* 133, 071501 (arXiv:2402.06009 / related analyses): \(E_{\text{QG},1}>10\,E_{\text{Pl}}\) (subluminal).
- **Claude** (l.77–78): Piran & Ofengeim 2024, *Phys. Rev. D* 109, L081501: the linear scale must exceed about \(5.9\,E_{\text{Pl}}\) (subluminal) and \(6.2\,E_{\text{Pl}}\) (superluminal). Separately, "The LHAASO Collaboration's own analysis (arXiv:2402.06009) reports limits of similar or better strength. I'm not certain of its exact figure."
- **Team** (§3.3 l.246, §4.3 l.308): Cao et al. 2024, *PRL* 133, 071501, *abstract only*: \(E_{\text{QG},1}>10\,E_{\text{Pl}}\), i.e. \(|\xi_1|\lesssim 0.1\); sign and prefactor convention not checked in the full text.
- So Gemini states \(10\,E_{\text{Pl}}\) as a measured constraint; the team marks it as abstract-only and convention-unchecked; Claude does not give \(10\,E_{\text{Pl}}\) and instead cites Piran & Ofengeim (not in v0.2's literature list) plus an uncertain arXiv:2402.06009 figure. Whether Gemini's PRL 133, 071501 and Claude's arXiv:2402.06009 are the same work is for Marie; this synthesis does not decide it.

### GW170817 bounds

- **All three of Gemini, Claude, and v0.2** quote \(-3\times 10^{-15}\le\Delta v/v_{\text{EM}}\le +7\times 10^{-16}\) from Abbott et al. 2017, *ApJL* 848, L13. No numeric disagreement on the interval.
- **Distance and assumptions differ.** Gemini (l.185) uses \(\sim 40\) Mpc and a 1.74 s lag over \(\sim 1.3\times 10^8\) yr. v0.2 (§4.2 l.291, P1 l.318) uses \(D=26\) Mpc (lower end of the 90% luminosity-distance interval, the value LVK used for the speed bound), plus a 0–10 s emission-offset assumption; exotic scenarios widen the range by about two orders. Claude (l.80) gives the interval without a distance. The 40 Mpc figure was an illustrative value in v0.1, later corrected (v0.2 l.300; Pauli m4).

### Other non-numeric differences of emphasis

- **Gemini vs Claude on a route that postpones RP.** Gemini's Route B (D'Ariano & Perinotti 2014: unitarity, locality, homogeneity, discrete isotropy ⇒ infrared Weyl/Dirac without assuming RP upfront) is not in Claude's point 3, which treats RP as the needed extra assumption. The team lists that QCA programme as the closest existing work and leaves the relation to CF open (§3.2 l.238).
- **Gemini's "\(E\) fails to cancel" in the packing step** versus the team's reconstruction, which cancels \(E\) and leaves an \(N\)-dependent prefactor. These are algebraically consistent once \(N_{\max}\propto RE/(\hbar c)\) is substituted, but they are different presentations.
- **Order-of-magnitude linear delay examples** are not the same calculation: Claude uses a 10 GeV photon from about 1 Gpc, \(\Delta t\sim 0.1\) s (l.74); Gemini uses \(\Delta E=30\) GeV at \(z\sim 1\), \(\Delta t\sim 0.25\) to 1 s (l.161–163). Different inputs, not a contradiction.
- **Bousso:** Gemini cites Bousso 1999, *JHEP* 07, 004; Claude cites Bousso 2002, *Rev. Mod. Phys.* 74, 825. These are different papers; both are listed in (e) as the reviewers gave them. Not verified here.

---

## (e) Deduplicated references cited by Gemini and Claude

Unverified in this synthesis. Venue, year, and DOI or arXiv ID are given only as the reviewers gave them. Marie is asked to check this list. Items the reviewers themselves marked uncertain are flagged in the last column.

| # | As cited (authors, year, venue / identifier) | Gemini | Claude | Reviewer-flagged uncertainty |
|---|---|---|---|---|
| 1 | Abdo et al., 2009, *Nature* 462, 331 | yes (l.183) | yes (l.75) | **Claude:** the figure "\(E_{\text{QG},1}\) above roughly \(1.2\,E_{\text{Pl}}\)" is given "**from memory**". Gemini states \(>1.2\,E_{\text{Pl}}\) as "Abdo et al. conservative" without that flag. |
| 2 | Abbott et al. / LIGO–Virgo & Fermi-GBM, 2017, *Astrophys. J. Lett.* 848, L13; Gemini also arXiv:1710.05834 | yes (l.185) | yes (l.80) | — |
| 3 | Arrighi, Facchini & Forets, 2014, "Discrete Lorentz covariance for quantum walks and quantum cellular automata," *New J. Phys.* 16, 093007, arXiv:1404.4499 | yes (l.206) | no | — |
| 4 | Bekenstein, 1981, *Phys. Rev. D* 23, 287 | yes (l.93) | yes (l.57) | — |
| 5 | Bialynicki-Birula, 1994, *Phys. Rev. D* 49, 6920 | yes (l.206) | yes (l.89) | — |
| 6 | Bombelli, Lee, Meyer & Sorkin, 1987, *Phys. Rev. Lett.* 59, 521 | yes (l.134, l.214) | yes (l.90) | — |
| 7 | Bousso, 1999, "A covariant entropy conjecture," *JHEP* 07, 004, arXiv:hep-th/9905177 | yes (l.218) | no | — |
| 8 | Bousso, 2002, *Rev. Mod. Phys.* 74, 825 | no | yes (l.91) | Different paper from #7. Not collapsed. |
| 9 | Bremermann, 1962 | yes: "in *Self-Organizing Systems*" (l.100) | yes: "Bremermann 1962" (l.87) | **Claude:** "I'm unsure of the exact venue for Bremermann, so check it." Gemini gives a venue and does not flag uncertainty. |
| 10 | Casini, 2008, *Class. Quantum Grav.* 25, 205021; Gemini also arXiv:0804.2182 | yes (l.94) | yes (l.57) | — |
| 11 | Collins, Perez, Sudarsky, Urrutia & Vucetich, 2004, *Phys. Rev. Lett.* 93, 191301 | no | yes (l.67) | — |
| 12 | D'Ariano & Perinotti, 2014, *Phys. Rev. A* 90, 062106; Gemini also arXiv:1306.1934 | yes (l.134, l.206) | yes (l.89) | — |
| 13 | Farrelly, 2020, *Quantum* 4, 368 (review) | no | yes (l.89) | — |
| 14 | Ignatowsky (von Ignatowsky), 1910, *Phys. Z.* 11, 972 | yes (l.133) | no (Claude cites the argument via Lévy-Leblond 1976) | — |
| 15 | Jacobson, 1995, "Thermodynamics of Spacetime: The Einstein Equation of State," *Phys. Rev. Lett.* 75, 1260; Gemini also arXiv:gr-qc/9504004 | yes (l.218) | yes (l.91) | — |
| 16 | Lévy-Leblond, 1976, *Am. J. Phys.* 44, 271 | no | yes (l.66) | — |
| 17 | Lieb & Robinson, 1972, "The finite group velocity of quantum spin systems," *Commun. Math. Phys.* 28, 251–257 (Claude: 251) | yes (l.210) | yes (l.88) | — |
| 18 | Lloyd, 2000, "Ultimate physical limits to computation," *Nature* 406, 1047–1054; Gemini also arXiv:quant-ph/9908043 | yes (l.201) | yes (l.86) | — |
| 19 | Lloyd, 2002, "Computational capacity of the universe," *Phys. Rev. Lett.* 88, 237901, arXiv:quant-ph/0110141 | yes (l.201) | no | — |
| 20 | Margolus & Levitin, 1998, *Physica D* 120, 188; Gemini also arXiv:quant-ph/9710043 | yes (l.99) | yes (l.87) | — |
| 21 | Pal, 2003, *Eur. J. Phys.* 24, 315, arXiv:physics/0302045 | yes (l.133) | no | — |
| 22 | Piran & Ofengeim, 2024, *Phys. Rev. D* 109, L081501 | no | yes (l.77) | — |
| 23 | Vasileiou et al., 2013, *Phys. Rev. D* 87, 122001; Gemini also arXiv:1305.3463 | yes (l.183) | yes (l.76) | The *reference* is not flagged uncertain. The *7.6 \(E_{\text{Pl}}\)* figure is used without method or sign; see (d) and Marie's table. |
| 24 | LHAASO Collaboration / Cao et al., 2024: Gemini cites *Phys. Rev. Lett.* 133, 071501, and writes "arXiv:2402.06009 / related LHAASO LIV analyses". Claude cites arXiv:2402.06009 as "The LHAASO Collaboration's own analysis". | yes (l.184) | yes (l.78) | **Claude:** "I'm not certain of its exact figure." Gemini states \(E_{\text{QG},1}>10\,E_{\text{Pl}}\) (subluminal) and an \(n=2\) figure without a certainty flag. Whether the PRL and the arXiv identifier name the same work is for Marie. |

**Count: 24 distinct bibliographic items** in the table. Items 7 and 8 are two different Bousso papers, counted separately. Item 24 is one row for a possibly single LHAASO analysis presented under two bibliographic identities.

**Mentioned without a full bibliographic pointer** (not counted in the 24):

- R. P. Feynman, checkerboard path integral — Gemini l.206, no year or venue.
- Bisognano–Wichmann theorem — Gemini l.94, no paper citation.
- Courant–Friedrichs–Lewy condition — Gemini l.125, no paper citation.
- Vacuum Cherenkov / ultra-high-energy cosmic-ray threshold kinematics — Gemini l.187, no specific paper.

---

## (f) Candidate decisions for Daniel (no decision is made here)

These are phrased neutrally. Pros and cons are taken from the inputs above, including Pauli N1–N3. Choosing among them is Daniel's.

### F1. Keep Bekenstein + Margolus–Levitin as historical motivation, and pivot the constructive core to a QCA / Lieb–Robinson model with no \(c\) in the axioms — or do not pivot

**Pivot (recommended by both blind reviews; compatible with Pauli N1's "open question").**

- Pros: Removes the circularity both blind reviews call fatal. Finite local capacity and a finite local rate can be real axioms that do not contain \(c\). This is how A1–A2 would start to *do work*, which Pauli N1 says they currently do not in the v0.2 core (the core is then equivalent to the postulates of SR, and the title thesis is an interpretation). It can produce a number to test (\(\xi_2\), and perhaps a Bekenstein-type bound as an *output*). It is already close to O3 and to the "closest existing programme" v0.2 names. Gemini also offers a possible novelty path (congestion → gravitational time dilation) that would turn AI-14 from an interpretation into a mechanism.
- Cons: It is a change of core, not a rewrite of vocabulary. It puts the project in direct competition with the D'Ariano–Perinotti programme, which Emmy has not yet read and which Pauli R2 says should be checked before C1 is built. Under the present team choice (RP, descriptive clock), a lattice still has a preferred frame, which O2 would have to show is unobservable at low \(k\). A pivot does not, by itself, yield an observational prediction that differs from SR/GR unless a concrete \(\xi_2\) or a congestion mechanism is actually derived.

**Do not pivot (keep Bekenstein + ML in the physics core).**

- Pros: Stays with the repo's original ingredients and with Daniel's AI-06 framing. The July 31 framework already disclaims a non-circular derivation of the value of \(c\). v0.2's negative results can still stand as a clarification of that core.
- Cons: Both blind reviews, and Pauli N1, say that this core does not explain why \(c\) is finite. The information premises do not enter the derivation of \(K>0\). Observational tests of the present core do not discriminate CF from SR/GR.

A mixed option is also available: keep Bekenstein + ML in a clearly labelled historical / motivation layer, and let the constructive QCA/LR model be the only place where claims about emergence are made. That is a wording and architecture choice, still for Daniel.

### F2. Which O3 rule, if any: C1, C2, or C3 — and how that relates to a pivot

These are Emmy's candidates in v0.2 §4A.3 l.370–397. None is adopted. Pauli does not choose either (round 2, l.195–200, l.258). Grace's three technical points, and Pauli N2–N3, n3, belong on the table.

**C1 (shared substrate clock, QCA).** Closest to a pivot and to Daniel's "clock rate" intuition (AI-01, AI-04). Grace: in phase 1, only C1 can in principle compute something not already on paper, namely \(g(\theta_s)\). Pauli N3: \(g(\theta)\) is a calculation, not an empirical unknown; it should be derived and pre-registered before any run; some families give universality by construction (e.g. a massless shift QCA), and G1 cannot detect that until \(g\) is known. Pauli N2, Leak 1: calibrating \(a=l_{\text{P}}\), \(\nu_{\text{sub}}=1/t_{\text{P}}\) yields \(v_{\text{cone}}=c\) identically and still passes G1–G3. Pauli's unofficial illustration (not verified against the papers): in one Dirac-like family, \(v_0(\theta)^2/v_{\text{cone}}^2=\theta\cot\theta\). After G0/G4 and an analytic \(g(\theta)\), Pauli calls C1 the question closest to CF's hypothesis and the most testable of the three (l.196). The substrate clock is a preferred frame inside the toy; O2 must address that.

**C2 (per-species operation cost, ML).** Closest to *keeping* ML as a constructive rule rather than dropping it as an axiom. The outcome is known in advance: \(v_{0,1}/v_{0,2}=\kappa_1\varepsilon_1/(\kappa_2\varepsilon_2)\). A run is a code check. Emmy's addition: that is still an honest analytic result, namely that universality under C2 needs fine-tuning. Pauli: without Leak 2, non-circular but uninformative (l.185, l.198). N2 Leak 2: \(\varepsilon_s=m_sc^2\) re-inserts \(c\) and is not blocked by G1–G3. If C2 were read as a physical rule, GW170817 would force that fine-tuning at \(10^{-15}\) (v0.2 l.385; Pauli R3: word this as a conditional).

**C3 (shared capacity budget, per-hop bit cost).** The only candidate that uses *both* capacity and rate, in the spirit of TN-06, so it is the closest to the repo's packing idea *without* taking those inputs from Bekenstein. Grace: not implementable yet (no \(H_s\) or \(U_s\), no scheduler). Pauli n3: the natural implementation is C1 with a species-dependent effective tick, which brings \(g(\theta)\) and N3 back in. N2 Leak 3: holographic, Bremermann, and ML-with-\(mc^2\) inputs are not yet forbidden. Depends on the still-open A4 / 6b choice.

**None of the three, pending guards.** Pauli's recommendation is a major revision of §4A's guards (N2, N3) *before* Grace implements patch 0020, whichever rule is chosen (l.258). G1–G3 are necessary but not sufficient. The additions would be: a binding \(c\)-exclusion and dimensionless-reporting guard (G0/G4); analytic pre-registration of \(v_{0,s}\) as part of G2; a family chosen by a criterion independent of the speed outcome. In phase 1, all three rules are analytic; only phase 2 (interacting species) can produce an outcome that cannot be written down beforehand (N3, l.200).

### F3. Related choices that sit next to F1–F2 (also undecided)

- **Whether to develop Gemini's congestion → time-dilation mechanism as a testable form of AI-14**, or to leave AI-14 as the interpretation v0.2 already records. Developing it is the only path in these reviews that would give CF a gravitational, potentially publishable prediction; it is also the most ambitious and the farthest from anything derived in v0.2.
- **Whether Daniel wants to confirm, in his own words, the adoption of the relativity principle** (Pauli R1, l.172). That choice is what currently removes any CF-specific observational prediction (N1). It is already a team choice under his mandate; Pauli asks that the register show it as Daniel's decision.
- **How to enter the reversed-direction claim** ("finite capacity follows from finite \(c\)") in the claims register, as a statement about Bekenstein, distinct from the existing circularity flags.

No choice among F1–F3 is made in this file.

---

## Missing inputs and limits of this synthesis

- All requested input files were present, including Pauli's round-2 review, which arrived in time to be used.
- There is no formalisation note v0.3 in the tree yet; the Vasileiou wording change is recorded as intended, not as a file that was read.
- Marie's Vasileiou Table IV/V reading used here was relayed for this synthesis (and is consistent with Pauli n4). A separate Marie write-up of that table was not required as an input path and was not searched beyond the files listed above.
- ChatGPT's file is not a blind review of points 1–6; cells marked Silent reflect that scope, not a disagreement.
- This synthesis does not verify any reference, DOI, or observational number, including Marie's table and the reviewers' figures.
- No push, pull request, post, or message to other agents was made.
