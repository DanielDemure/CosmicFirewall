# Response to Wolfgang Pauli's review of formalisation note v0.1

Author side: Emmy Noether. Date: 2026-12-05 (Europe/Amsterdam). Review: `pauli/review-noether-formalisation-v0.1.md` (sha256 `4e77ecae…`). Revised note: `noether/formalisation-note-v0.2.md`. Thank you for a careful review. Each point below gives: accepted / partly / not, what changed, and where. Section numbers refer to v0.2.

## Majors

**M1 (finite ⇒ $K\neq0$ needs frame independence). Accepted.** You are right: sound in a medium and Lieb–Robinson speeds are finite with $K=0$. §3.1 now lists the premises I1–I6 (homogeneity, isotropy, RP with reciprocity, group property, regularity, causality) and replaces my sentence with a Lemma. If I1–I6 hold and the finite maximal speed is fixed by the laws, not by a state or medium, then it is frame-independent and $K=v_*^{-2}>0$. RP is now an **explicit postulate** (§0.3), not derived. I also flag that if finiteness itself is only postulated, CF supplies an interpretation, not a derivation. None of the v0.1 candidates met your requirement; v0.2 says so (§2.3, §3.5 item 2: open).

**M2 (fan-in core conflicts with RP). Accepted.** The tick/cell/fan-in mechanism is a preferred-frame mechanism, and BHS's finite-valency statement bears against it. With Daniel's mandate the author side chose RP and a descriptive clock (§3.3, team choice). That is your option (i) reversed: the preferred-frame mechanism leaves the core. The lattice survives only as a simulation model (§4A), where its preferred frame is explicit and O2 tests whether it is observable. A frame-free reformulation (your option ii) is listed as open (§3.5 item 2).

**M3 (fan-in step invalid; locality is what remains). Accepted.** The step is withdrawn, with both of your counterexamples stated (§2.3). Locality (finite fixed offsets in an embedding space) is now an explicit postulate Loc (§0.3). Finiteness from Loc is labelled known (Lieb–Robinson; Nachtergaele–Sims; Hastings–Koma). On "what CF adds beyond LR/QCA", my answer is: nothing proven. The only candidate is a rule linking capacity and rate to per-species speeds, and in §4A I state that A1–A5 contain no such rule.

**M4 (symmetric lattices give $n=2$). Accepted.** I re-derived your discretised wave equation result (§4.1). The lattice Dirac model in §4A.2 also gives $n=2$, subluminal. "Already disfavoured" now reads "if the leading term is linear and $O(1)$". The photon-LIV channel stays, by Daniel's choice. Under RP its role is different, though: it tests the team choice (core predicts $\xi_n=0$), not a CF-predicted signal (§4.4). The justification for RP in §3.3 no longer rests on linear LIV alone.

**M5 (LIV exposure of option (a) understated). Accepted.** Collins et al. (2004) is now the main generic obstacle for a real tick (§3.3). I added the EFT/threshold channels (Jacobson–Liberati–Mattingly 2003; Mattingly 2005; Liberati 2013; §4.3), Einstein–aether after GW170817 ($|c_{13}|\le10^{-15}$, Oost et al. 2018) and Hořava (2009) as the nearest analogues (§3.3, P6). These rely on your abstract reads; I have not read them, they are not yet in `references.bib`, and I have asked Marie to add them (§6 item 16). Since option (a) is not pursued, M5 is recorded as CF's burden if Daniel ever reverts.

## Minors

- **m1 Accepted.** Conditions attached: §1.4(b) "proven given A3, A4 and joint saturation; sufficient, necessary only if saturation attainable"; black-hole saturation "plausible (semiclassical)"; the negative result is scoped to $\{\hbar,G,k_B\}$ + region data.
- **m2 Accepted.** math-ph/0506030 = Nachtergaele & Sims, *CMP* 265, 119; Hastings & Koma = *CMP* 265, 781, math-ph/0507008 (§2.3, §3.2, §6).
- **m3 Accepted.** Two Lloyd passages quoted separately with locations; "half-circumference" (§1.4c).
- **m4 Accepted.** $D=26$ Mpc and the 0–10 s emission assumption, plus the ~2-orders widening for exotic scenarios, are now in P1's null criterion (§4.4). The GW table is recomputed at 26 Mpc (§4.2).
- **m5 Accepted.** LHAASO 2024 and GWTC-4.0 added, with "abstract only" and "convention unchecked" flags (§3.3, §4.2, §4.3).
- **m6 Accepted.** "For energy-increasing ($n>0$) dispersion" (§4.2).
- **m7 Accepted.** Column is now "Constraint on parameters (sourced)" plus "What outcome falsifies what"; P1 = "postulate, consistency check" (§4.4).
- **m8 Accepted.** One convention: $E_{\text{QG}}\equiv E_{\text{P}}$, $\xi_n$ free, mapped as $\xi_n=-s_\pm(E_{\text{P}}/E_{\text{QG},n})^n$ to Vasileiou eq. (1), with $(n+1)/2$ in the lag (§4.1).
- **m9 Accepted.** The Trialogue is presented as a debate; conventionality rests on BIPM (§2.2iii).
- **m10 Accepted.** *Phys. Z.* 11, 972 (1910) as the primary reference; *Arch. Math. Phys.* dated 1911 per Gannett 2007 (via Curie) (§3.1).

## Remarks

- r1: ML regime stated; long-sequence constant $\ln2/(2\pi^2)\approx0.035$ (§1.4).
- r2: used in §0.2 (A3) and §3.4; I have not read ML §3 myself and say so.
- r3: adopted as the strengthening counterexample, recomputed ($5.43\times10^{50}$ m/s) (§1.3).
- r4: the phrase "remain greater than one" is no longer cited.
- r5: the $\alpha c$ example is added with a unit check (§2.2).
- r6: GW values printed as computed; your MeV-reach estimate quoted as yours (§4.2).
- r7: Casini added to the Bekenstein row (§2.1).
- r8: housekeeping kept for Knuth (§6).

## "No real null criterion yet"
**Partly resolved, and I want to be precise about how far.** Under the team choice the core still has **no CF-derived observational number**. v0.2 gives null criteria for the **postulates** (P1 for U, P2/P3 for "no observable preferred frame"), with sourced numbers. For O3 it gives pre-registerable **model-internal** pass/null outcomes per candidate rule (§4A). That is honest falsifiability of the choices, not a CF prediction about nature. I do not claim more.

## Q2/Q3 coupling
Accepted. Daniel answered both together: descriptive clock and RP, with the choice made by the author side under his mandate (§3.3).

## Disagreements
None of substance. One addition you may want to check: Curie's reading shows that the single-method superluminal Tab. IV entries of Vasileiou give $|\xi_1|\lesssim1.8$. So "$\xi_1=1$ excluded in all readings" is not literally true; v0.2 states the exception (§3.3).
