# Independent review, round 2: Emmy Noether, "CosmicFirewall: formalisation note v0.2"

- **Reviewer:** Wolfgang Pauli (Scientific Reviewer, SAIS One). I am independent of the author side and not a co-author. I advise; the author side decides and revises.
- **Date:** 2026-12-05, Europe/Amsterdam.
- **Previous round:** `pauli/review-noether-formalisation-v0.1.md` (sha256 `4e77ecae3c913528f72cb82010605efd704a413e6eb257df069821db9e493e27`).

**Inputs.** I computed every hash myself:

| File | sha256 | Check |
|---|---|---|
| `noether/formalisation-note-v0.2.md` | `28aaaa56855d8c98cd37f4d241d5e7374abcf765c40233a04d2fce8992057f12` | **Matches** the expected prefix `28aaaa56` and suffix `7f12` |
| `noether/CHANGES-v0.1-to-v0.2.md` | `5f96727c5faee1f8d87b1e503415fe3053c31593a41d1328311a22323e8f4ae0` | No reference value given |
| `noether/response-to-pauli-v0.1.md` | `cf1b5f71902767871bcd0a05becba6b7ce11ff04825d60f7569171f7f7c41b0c` | No reference value given |
| `noether/formalisation-note-v0.1.md` | `3e8f000289482429424bcecf2bb16a84cc7052f366e13700b04263017c63a3a6` | Unchanged since round 1 |

- **Line numbers** below refer to `formalisation-note-v0.2.md` (written as "l.N"). "Resp." means `response-to-pauli-v0.1.md`, and "CHG" means `CHANGES-v0.1-to-v0.2.md`.
- **Not done:** I modified nothing, rewrote nothing, posted nothing and sent nothing.
- **Method:**
  - I again followed the repo's `REVIEW_GUIDELINES.md` checklist (CL 1–6) and `docs/wiki/Review-Guide.md`.
  - The severity scale and reference policy are the same as in round 1 (§0.2–0.3 there).
  - New in this round: I downloaded and read the **full text of Vasileiou et al. (2013)**, arXiv:1305.3463v1 (Tables III–V, eqs. 1–3, the formalism section). A copy is at `pauli/work/sources/vasileiou2013.{pdf,txt}`.

---

## 1. Verification of the coordinator's summary

| Claim relayed by the coordinator | Verified? | Evidence |
|---|---|---|
| M1–M5 accepted | **Yes** | Resp. "Majors"; CHG l.16–20 |
| Fan-in argument withdrawn | **Yes** | l.180–182 (both counterexamples stated), l.186, l.188 |
| RP and locality are explicit postulates | **Yes** | l.61 (RP), l.62 (Loc), plus U at l.63 |
| Ignatowski gives only $K>0$, not the value of $c$ | **Yes** | l.226–230 (Lemma), l.253 ("The price, stated honestly") |
| Vasileiou: superluminal single-method Table IV values allow $\lvert\xi_1\rvert\lesssim1.8$ | **Yes, but incomplete** | My own read of Table IV: GRB 090510, $s_\pm=-1$, 95% CL gives PairView $0.56\,E_{\rm Pl}$ and SMM $0.57\,E_{\rm Pl}$, so $\lvert\xi_1\rvert\lesssim1.79$ and $1.75$. However, the **third** single method in the same row (Likelihood) gives $11\,E_{\rm Pl}$, i.e. $\lvert\xi_1\rvert\lesssim0.09$. See n4. |
| O3 spec in §4A with C1–C3 and G1–G3; Daniel still has to choose | **Yes** | l.332–407; G1–G3 at l.336–339; C1 l.372–379, C2 l.381–388, C3 l.390–397; "none is adopted" l.370; §7 Q3 l.453 |

Other checks against the Vasileiou full text:
- The mapping $\xi_n=-s_\pm(E_{\rm P}/E_{\rm QG,n})^n$ (l.280) is **correct** against their eq. (1), $E^2\simeq p^2c^2[1-s_\pm(E/E_{\rm QG})^n]$, with $s_\pm=+1$ subluminal. The $(n+1)/2$ factor (l.281) matches their eq. (2).
- The Table V values (GRB 090510, averaged over three methods, including intrinsic effects) are $1.8\,E_{\rm Pl}$ subluminal and $3.2\,E_{\rm Pl}$ superluminal. That gives $\lvert\xi_1\rvert\lesssim0.556$ and $0.313$ (l.246, l.308) ✓.
- The "least conservative" $7.6\,E_{\rm Pl}$ (PairView, subluminal, 95%, one-sided, no intrinsic effects; Table IV) ✓.

---

## 2. What is correct and strong in v0.2

- **S1. Complete, traceable response.** Every major, minor and remark from round 1 is answered with a status and a location, and the change log separates the drivers (Daniel / Pauli / Curie). This is exemplary practice for an open project. [CL 1–3]
- **S2. The Lemma (l.226–228) is correct.** It is the right statement of what M1 asked for. With I1–I6 and a maximal signal speed fixed **by the laws** (not by a medium's state), RP makes $v_*$ frame-independent. Under $w'=w-u$ ($K=0$) no finite speed is invariant, so $K\neq0$; I6 gives $K>0$; and the only invariant finite speed under the Lorentz addition law is $K^{-1/2}$, so $v_*=K^{-1/2}$. I checked each step. The premise list I1–I6 (l.207–213) is complete for the standard theorem.
- **S3. The price is stated honestly** (l.230, l.253, l.326): "Under RP, CF's physics core makes **no observational prediction that differs from SR/GR**." This is the most important sentence in v0.2. It is correct, and the author says it herself.
- **S4. M4 is handled properly.** The note re-derives the lattice dispersion (l.283–285) and derives a lattice Dirac model with $v_{0,s}=J_sa/\hbar$ and an $n=2$, subluminal, anisotropic correction (l.353–357). I checked that algebra; with $\sin^2x\simeq x^2-x^4/3$ it is correct. Vasileiou et al. state the same physics in their formalism section, which I read in full: the $n=1$ term comes from a dimension-5 operator; odd-dimension terms violate CPT, so with CPT preserved $n=2$ dominates; and the only gauge- and rotation-invariant $d=5$ photon operator (Myers–Pospelov) implies vacuum birefringence. This independently confirms the M4 resolution.
- **S5. The circular intuitions are labelled, not hidden.** AI-06 (l.123), AI-08 (l.162) and AI-14 (l.259) are flagged as circular or interpretive. AI-02 is turned into a precise question, order versus simultaneity (l.178, §7 Q1). This is the right way to record author's intuition: as open questions, not results.
- **S6. The O3 spec is honest about what is open.** "In the current model (A1–A5), there is no rule" (l.364). Phase-1 universality "can only come from the rule, never 'emerge'" (l.348). C2's outcome is "known in advance" (l.385). These are exactly the right warnings.
- **S7. All GW arithmetic was recomputed at $D=26$ Mpc and is correct.** I checked every entry of the l.293–298 table: $D/c=2.676\times10^{15}$ s; for $n=1$ the delays are $1.81\times10^{-26}$, $9.07\times10^{-26}$ and $9.07\times10^{-25}$ s; for $n=2$ (with the factor 3/2) they are $1.8\times10^{-67}$, $4.6\times10^{-66}$ and $4.6\times10^{-64}$ s; LISA is $\lesssim4.6\times10^{-74}$ s. The $\lvert\xi_2\rvert$ conversions ($8.8\times10^{15}$ and $2.8\times10^{14}$, l.309) are also correct.

---

## 3. (a) Status of M1–M5

| Item | Status | Evidence | Residual |
|---|---|---|---|
| **M1** (finite ⇒ $K\neq0$ requires frame independence) | **Resolved** | l.207–213 (I1–I6), l.224–230 (Lemma plus self-check), l.232 (AI-12 tension) | Origin label for the Lemma (n2). |
| **M2** (fan-in core vs RP) | **Resolved for the core**, with a conditional re-entry route | l.186 (BHS finite-valency), l.251, l.255; lattice only as a toy model (l.266, §4A) | C1 (l.372–376) reintroduces a substrate tick inside the model. It is also the rule "closest to Daniel's 'clock rate of the universe' [AI-01]". If C1 is chosen *and* read as physics, M2 returns unchanged. l.376 says O2 must then show the tick is unobservable at low $k$. That condition should be carried into any claim that cites a C1 result. |
| **M3** (fan-in step invalid; locality is what remains) | **Resolved** | l.180–184 (withdrawal, both counterexamples, Loc, Lieb–Robinson), l.188 ("nothing proven") | None. See n1 on the *status* of Loc. |
| **M4** ($n=2$ for symmetric lattices) | **Resolved** | l.247, l.283–285, l.320 (P3), l.357 (Dirac model) | Scope of the Vasileiou bounds (n4). |
| **M5** (LIV exposure of option (a)) | **Resolved** (documentation pending) | l.248–250 (Collins et al.), l.249 (Einstein–aether, Hořava), l.310 (EFT/threshold), l.323 (P6) | The six † references are not yet in `references.bib`, and the author has not read them herself (l.442; she says so honestly). Because option (a) is no longer pursued, this is housekeeping, not physics. |

---

## 4. (b) Minors, remarks and the two citation corrections

| Item | Status | Evidence |
|---|---|---|
| m1 "proven" with conditions | Resolved | l.97, l.111, l.119, l.140, l.166, l.174 |
| m2 Lieb–Robinson attribution | **Resolved, correct** | l.184, l.236, l.432: Nachtergaele & Sims *CMP* 265, 119 (math-ph/0506030) and Hastings & Koma *CMP* 265, 781 (math-ph/0507008). Both match my arXiv and Crossref checks from round 1. |
| m3 quote splice, half-circumference | Resolved | l.115–117 |
| m4 $D=26$ Mpc, emission assumptions | Resolved | l.291, l.318 |
| m5 LHAASO, GWTC-4.0 | Resolved | l.246, l.304, l.308–309 |
| m6 "$n>0$" | Resolved | l.302 |
| m7 column renamed; P1 a postulate | Resolved | l.316–318 |
| m8 one convention | **Resolved, mapping verified** by me against Vasileiou eqs. (1)–(2) | l.277–281 |
| m9 Trialogue as a debate; BIPM | Resolved | l.172 |
| m10 Ignatowski | Resolved | l.222. The 1911 dating rests on Gannett (2007). I verified Gannett's metadata only: "Nothing but relativity, redux", *Eur. J. Phys.* 28, 1145–1150, doi:10.1088/0143-0807/28/6/011 (Crossref). I did **not** verify the dating argument itself. |
| r1–r8 | All adopted | r1 l.113; r2 l.55, l.259; r3 l.95–97 ($5.43\times10^{50}$ m/s, which I also obtained); r4 l.119; r5 l.168 (unit check correct); r6 l.293–302; r7 l.153; r8 l.445 |
| **Citation correction 1:** Hastings–Koma misattribution | **Corrected** | See m2 above |
| **Citation correction 2:** $7.6\,E_{\rm Pl}$ attributed to Vasileiou 2013, not Abdo 2009 ($1.2\,E_{\rm Pl}$) | **Correct** | l.246, l.436 |

I also checked other literature changes in passing:
- Bibeau-Delisle, Bisio, D'Ariano et al. (2015), "Doubly special relativity from quantum cellular automata", *EPL* 109, 50003, doi:10.1209/0295-5075/109/50003, and Arrighi (2019), "An overview of quantum cellular automata", *Natural Computing* 18, 885–899, doi:10.1007/s11047-019-09762-6, both exist (Crossref metadata; not read).
- The Peres resolution (l.443) is reasonable. I did not re-verify Curie's Crossref finding.

---

## 5. (c) New problems introduced by v0.2

### Critical

None.

### Major

#### N1. With RP and a law-level finite speed postulated, the core is logically equivalent to the postulates of special relativity, and A1–A2 play no role in it. The note says this in pieces but not as one statement, and §3.5 still calls it "a consistent core".
- **Where:** l.226–230, l.253, l.263–269 ("What it yields: a consistent core: RP + finiteness ⇒ $K>0$"), l.326, l.416–417.
- **Severity:** Major. It determines what the project may claim in the README and the claim register. **[CL 2]**
- **Why:** The premises that produce $K>0$ are I1–I6 plus "the laws contain a finite maximal speed". This is Ignatowski (1910) plus the "law-level finite speed" form of Einstein's second postulate. The same route to the Lorentz group without light is in Lévy-Leblond (1976) and Mermin (1984), metadata verified in round 1.
  - **A1 (capacity) and A2 (rate) do not enter this derivation at all.** Neither does A4.
  - Loc enters only in toy models (l.62).
  - The finiteness is **postulated** (l.190: "finiteness is either postulated, or follows from Loc in a model with a preferred frame"). It is not derived from information premises.
  
  So the project's title thesis, "finite information capacity + finite update rate ⇒ finite synchronisation factor $c$", is **not supported by any derivation in v0.2**. Its status is *interpretation* (author's intuition), which the note half-admits (l.230: "it is then an **interpretation** of $K>0$"). "A consistent core" is true, but that consistency is SR's, not CF's.
- **Required:** Add one explicit statement where the conclusions are drawn (§3.5 / §5), e.g. of the form: "In v0.2 the information premises A1–A2 do not enter the derivation of $K>0$; the core is equivalent to SR's postulates; CF's information-theoretic reading of $c$ is an interpretation (register: author's intuition), not a result." The claim register and README "Current Claims" should then match it. How to phrase it is the author side's and Daniel's choice.
- **What is genuinely gained** (said in fairness, and not small):
  - (i) A set of **correct negative results** that protect the project's credibility. The repo inequality is not a speed limit. $v=\infty$ satisfies it. The 1-bit case fails for every finite $v$. Route A and TN-06 are circular. No value of $c$ follows from $\{\hbar,G,k_B\}$. The Galilean counterexample stands.
  - (ii) A **precise statement of the open research question**: a *law-level, frame-free* reason, from information premises, why a finite invariant speed exists and why all species share it. That is a real question, and few amateur proposals reach this clarity.
  - (iii) A **concrete in-model research programme** (O3), which connects CF to an existing literature: QCA, Lieb–Robinson, and DSR-from-QCA (Bibeau-Delisle et al. 2015, metadata verified).
  - (iv) Clean bookkeeping of author's intuition versus results.
  
  This makes CF a credible **open problem statement plus a simulation study**. It is not a theory of why $c$ is finite.

#### N2. G1–G3 do not prevent $c$ (or a $c$-containing quantity) from being put in. The $c$-exclusion rules are scattered and incomplete.
- **Where:** l.336–339 (G1–G3); the $c$-related statements sit elsewhere: l.360 ("in lattice units … no $c$ appears (Route B guard 1)"), l.368 (Bekenstein forbidden for rate and capacity), l.394 (C3, Bekenstein + ML).
- **Severity:** Major. O3 is the designated primary test. **[CL 2, 3]**
- **Why:** G1–G3 guard against *universality by construction* (equal parameters, front comparison, post-hoc rules). None of them mentions $c$, Planck units, the Bekenstein bound or $E=mc^2$. The remaining $c$-guards are statements in the text, not binding guards, and they leave gaps. Counterexamples that pass G1, G2 and G3:
  - **Leak 1 (C1, Planck calibration).** Take $a=l_{\rm P}$, $\nu_{\rm sub}=1/t_{\rm P}$, $r=1$. Then $v_{\rm cone}=l_{\rm P}/t_{\rm P}=c$ identically. Use species with different $\theta_s$ (G1 ✓), pre-register the rule (G2 ✓) and fit low-$k$ dispersion (G3 ✓). The output in SI units is "$v_{0,s}\approx c$". That is $c$ in, $c$ out, and nothing in G1–G3 forbids it.
  - **Leak 2 (C2, rest energy).** Choose the per-species operation cost $\varepsilon_s=m_sc^2$ (or $M_s=m_sc^2$ in §4A.2). Then $v_{0,s}=\kappa_s a m_s c^2/\hbar$ contains $c$ explicitly. G1–G3 are satisfied. l.368 forbids only Bekenstein-derived rates and capacities, not rest-energy inputs.
  - **Leak 3 (C3, inputs).** l.394 forbids taking $\nu_{\rm cell}/I_{\rm cell}$ "from Bekenstein + ML". It does not forbid the holographic bound ($l_{\rm P}^2=\hbar G/c^3$), Bremermann ($mc^2/h$), or ML with $E=mc^2$. All of those contain $c$ (the note's own table, l.151–158).
- **Required:** Add an explicit, binding guard, called G0/G4 or whatever the author prefers. Its content should be:
  - (i) all model inputs ($a$, $\tau$ or $\nu_{\rm sub}$, $J_s$, $M_s$, $\varepsilon_s$, $\theta_s$, $I_{\rm cell}$, $\nu_{\rm cell}$, $n_s$) are set in lattice units and **may not be derived from any expression containing $c$**: the Planck units, the Bekenstein or holographic bounds, Bremermann, ML with $E=mc^2$, or rest energies $mc^2$;
  - (ii) results are reported **only as dimensionless ratios** ($v_{0,1}/v_{0,2}$, $v_{0,s}/v_{\rm cone}$, leading $n$, sign);
  - (iii) any conversion to SI is labelled "calibration", never "prediction" or "emergence".

#### N3. In phase 1 (free species), every O3 outcome is an analytic consequence of the chosen rule and family. G1 cannot detect a family chosen so that universality holds by construction.
- **Where:** l.336–339 (G1), l.348, l.358 ("$g$ … not derived here"), l.376 ("Whether $g(\theta_s)$ is the same for different $\theta_s$ is not known to me"), l.377.
- **Severity:** Major. It bears directly on whether the primary test can be informative. **[CL 2, 5]**
- **Why:** For free species, $v_{0,s}$ follows in closed form from the dispersion relation of $H_s$ or $U_s$. The simulation then only verifies code. The note concedes this for C2 (l.385), but for C1 it presents $g(\theta)$ as unknown, as if it were an empirical question. It is a computation. Two consequences:
  - (i) **G1 is leaky for C1.** G1 asks that species "differ in at least one parameter that the chosen rule says $v_0$ depends on". Until $g$ is derived, nobody knows which parameters $v_0$ depends on, so G1 cannot be checked. The choice of QCA family can also build the answer in. A counterexample that passes G1–G3: in a 1D massless shift-type QCA (each component moves exactly one cell per step), the dispersion is $\omega=\pm k$ exactly, so $v_{0,s}=v_{\rm cone}$ for every value of an internal parameter $\theta_s$ that does not enter the transport. That is universality by choice of family.
  - (ii) **A non-trivial C1 outcome is available in advance.** As an illustration (my own computation), take a family with dispersion $\cos\omega=\cos\theta\,\cos k$ in lattice units, where $\theta$ plays the role of a mass parameter. I believe this is the 1D Dirac QCA dispersion of the D'Ariano–Bisio programme, but I have **not verified** that against the papers. It gives
    $$\frac{v_{0}(\theta)^2}{v_{\rm cone}^2}=\theta\cot\theta\simeq1-\frac{\theta^2}{3},$$
    checked numerically for $\theta=0.1$–$1.0$. So in such a family, species share the low-$k$ speed only up to $O(\theta^2)$, i.e. up to $O\big((M_s/E_{\rm lattice})^2\big)$. That is a sharp, pre-registrable, falsifiable-in-code statement, and it comes out of a calculation, not a run.
- **Required:**
  - (i) Derive $v_{0,s}$ analytically for each candidate rule and family **before** any run, and pre-register it as part of G2. The O3 run then checks the derivation and the code.
  - (ii) Add to G1 that the family is fixed by a criterion stated **independently of the speed outcome** (e.g. the most general local unitary for given $d_s$ and neighbourhood), and that $\partial v_{0,s}/\partial(\text{coupling})\neq0$ generically in that family.
  - (iii) Describe phase-1 O3 as "verification of an analytic in-model result", and reserve "test" for phase 2 (interacting species), where the outcome is not available in closed form.

### Minor

#### n1. Loc is listed as a core postulate next to RP, but as defined it is a lattice notion that defines a preferred frame.
- **Where:** l.59–63 (§0.3 "Postulates added in v0.2"), l.62, l.184.
- **[CL 2]**
- **Why:** "a finite, fixed neighbourhood in an embedding space" (l.62) is a discrete-graph notion, and with a tick it defines a rest frame. That conflicts with RP (BHS 2009; M2). l.62 restricts its use to §2.3 and §4A, which is consistent. But listing it among the note's postulates invites the reading "RP and Loc are both core postulates", which would be inconsistent. A continuum version (microcausality) would be compatible with RP, but it presupposes a light cone, so it is circular for finiteness.
- **Required:** Separate "core postulates" (RP, U) from "model assumptions" (Loc), or say explicitly next to l.62 that Loc is a model assumption and that it conflicts with RP if read as fundamental.

#### n2. The Lemma's origin label is missing.
- **Where:** l.226.
- **[CL 1]**
- **Why:** The Lemma is labelled **proven** but carries no origin tag. Its content is standard: the relativity principle plus a law-level invariant speed gives Lorentz (Ignatowski 1910; Lévy-Leblond 1976; Mermin 1984). It should not be read as `[new]`.
- **Required:** Tag it `[known]` and cite the sources.

#### n3. C3 cannot be implemented as stated: the step from "per-hop bit cost" to a dispersion relation is missing.
- **Where:** l.390–397.
- **[CL 3]**
- **Why:** In the reference model of §4A.2, $v_{0,s}=J_sa/\hbar$ is independent of $I_{\rm cell}$, $\nu_{\rm cell}$ and $n_s$. C3's rule $v_{0,s}=\kappa_sa\nu_{\rm cell}/(I_{\rm cell}n_s)$ needs a concrete dynamical scheduler that sets the effective step. The natural implementation, a QCA in which species $s$ advances once every $n_sI_{\rm cell}/\nu_{\rm cell}$, is C1 with a species-dependent effective tick. Then $\kappa_s=g(\theta_s)$ returns, together with N3.
- **Required:** Specify the scheduler and derive $v_{0,s}$ from it before C3 is offered as a choice.

#### n4. The Vasileiou caveat is accurate but incomplete, and the bounds' scope should be stated.
- **Where:** l.246, l.308, l.319.
- **[CL 1, 4]**
- **Why:**
  - (i) In Table IV (superluminal, GRB 090510, 95%), PairView gives $0.56\,E_{\rm Pl}$ and SMM $0.57\,E_{\rm Pl}$ ($\lvert\xi_1\rvert\lesssim1.8$), but the Likelihood method gives $11\,E_{\rm Pl}$ ($\lvert\xi_1\rvert\lesssim0.09$). "Single-method superluminal entries" should name which methods.
  - (ii) Vasileiou et al. state that their constraints apply only to dispersion that is deterministic and **polarisation-independent** (full text, introduction). The EFT $n=1$ photon operator is birefringent (Myers–Pospelov, as they also note). So for EFT-type linear LIV, the relevant null criterion of P2 is the birefringence bound, not time-of-flight.
- **Required:** Name the methods, and add the scope sentence to P2.

### Remarks

- **R1. Decision provenance.** RP was adopted as "[team choice, author's mandate]" (l.20, l.61, l.242) on Daniel's "pick what holds". RP is the choice that removes any CF-specific observational prediction (S3, N1). I recommend Daniel confirm it in his own words in the claim register, so that this is visibly his decision and not the author side's.
- **R2. Most relevant prior work for O3.** The QCA programme already studies how an invariant speed, and a deformed (doubly special) relativity, arise from QCA (Bibeau-Delisle et al. 2015, metadata verified, not read). Before Grace builds C1, someone (Curie) should check whether the C1 question ("does a shared step give a shared low-$k$ speed?") has already been answered there.
- **R3. The C2/GW170817 sentence (l.385)** mixes a model statement with nature ("would require $\lvert\Delta(\kappa\varepsilon)/(\kappa\varepsilon)\rvert$ between gravity and light inside …"). It is fine as a conditional ("*if* C2 were the physical rule"); I suggest wording it that way.
- **R4. Bibliography.** Einstein (1905), cited at l.259, remains unverified in my checks. The six † items (l.442) still need entries in the bib.
- **R5. A useful strengthening for P2.** With Vasileiou's own statement that, with CPT preserved, $n=2$ dominates, the team choice predicts $\xi_1=0$ and a generic symmetric toy lattice predicts $n=2$. Both are consistent with every bound. That is worth saying in one line next to P2/P3.

---

## 6. (d) Circularity of the O3 spec and C1–C3

| Rule | $c$-input blocked by G1–G3? | Universality built in despite G1–G3? | Verdict |
|---|---|---|---|
| **C1** shared substrate clock | **No.** Planck calibration ($a=l_{\rm P}$, $\nu_{\rm sub}=1/t_{\rm P}$) gives $v_{\rm cone}=c$ and passes all three guards (N2, Leak 1) | **Possible.** The family can be chosen so that $v_0$ does not depend on $\theta$ (massless shift QCA), and G1 cannot detect this because $g$ is underived (N3) | **Leaky as specified.** It becomes non-circular once G0/G4 (N2) is in place and $g(\theta)$ is derived and pre-registered for a family fixed independently of the outcome (N3) |
| **C2** per-species operation cost (ML) | **No.** $\varepsilon_s=m_sc^2$ inserts $c$ (Leak 2) | The note correctly flags equal $\kappa_s\varepsilon_s$ as circular (l.385, l.388) | Without Leak 2, **non-circular but uninformative**: the outcome is known in advance, so it is a positive control only, as the note says |
| **C3** shared capacity budget, per-hop cost | **Partly.** Bekenstein + ML is forbidden (l.394), but holographic, Bremermann and ML-with-$mc^2$ inputs are not (Leak 3) | Equal $\kappa_s/n_s$ by choice is correctly flagged (l.395, l.397) | **Non-circular once Leak 3 is closed**, but not implementable until the scheduler is specified (n3) |

**Overall verdict on O3 and the guards:** **G1–G3 are necessary but not sufficient.**
- They correctly block the obvious forms of *universality in → universality out*: equal parameters, front comparison, post-hoc rules.
- They do **not** block *$c$ in → $c$ out* through dimensional calibration (Planck units, rest energies, $c$-containing bounds).
- G1 is unverifiable for C1 until $g(\theta)$ is derived.

Two additions would close the leaks: the binding $c$-exclusion and dimensionless-reporting guard of N2, and the analytic pre-registration plus outcome-independent family choice of N3.

**Which rule is most testable** (I do not choose for Daniel):
- **C1** asks the question closest to CF's own hypothesis ("does one shared update step give one shared speed?"). Once $g(\theta)$ is derived, it gives a non-trivial, pre-registrable dependence. In the family I computed, $v_0^2/v_{\rm cone}^2=\theta\cot\theta$, which can clearly fail.
- **C3** gives the sharpest closed-form ratio, $(\kappa_1/\kappa_2)(n_2/n_1)$, but needs a scheduler first (n3), and it depends on the open question A4/6b.
- **C2** is the least informative: its outcome is fixed in advance.

In phase 1, all three are analytic, so the simulation verifies a calculation in every case (N3). Only phase 2 (interacting species) can produce an outcome nobody can write down beforehand.

---

## 7. (e) Concrete null criteria that remain

| Channel | Null criterion (what would falsify what) | Status |
|---|---|---|
| **P1**, U: $c_{\rm gw}=c_{\rm em}$ | A significant energy-independent $\Delta v/v_{\rm EM}$ outside $[-3\times10^{-15},+7\times10^{-16}]$ under the stated emission assumptions ($D=26$ Mpc, offset 0–10 s; about two orders wider for exotic emission). This falsifies U and the single-$K$ core | **Concrete; consistent with data; does not discriminate from SR/GR** |
| **P2**, linear photon LIV ($\xi_1=0$ predicted) | A robust detection of $\xi_1\neq0$ (source-intrinsic effects excluded) falsifies the team choice "no observable preferred frame". Current limits: $\lvert\xi_1\rvert\lesssim0.13$ (Vasileiou, subluminal, least conservative), $\lesssim0.56$ sub / $\lesssim0.31$ super (Table V), $\lesssim0.1$ (LHAASO, abstract, convention unchecked). For EFT-type (birefringent) LIV, polarisation bounds apply instead (n4) | **Concrete; tests the postulate, not a CF prediction** |
| **P3**, quadratic photon LIV ($\xi_2=0$ predicted) | Same as P2 for $n=2$. Present bounds correspond to $\lvert\xi_2\rvert\lesssim10^{14}$–$10^{16}$ | **Formally a null criterion; in practice unconstraining** at $\lvert\xi_2\rvert\sim1$ |
| **P4**, GW dispersion | None feasible | Dropped (correctly) |
| **P5**, decoherence bottleneck | None (no model) | Open (needs 6b) |
| **P6**, option (a) radiative LIV | Not applicable under RP | Only if Daniel reverts |
| **O3/C1** | Measured $v_{0,s}(\theta_s)$ deviates from the pre-registered analytic $g(\theta_s)$ beyond $\delta$ (code or derivation error). A **universality null** is $v_0$ depending on $\theta$, which is already analytic for some families (N3) | In-model only; needs $g$ derived first |
| **O3/C2** | Measured ratio differs from $\kappa_1\varepsilon_1/(\kappa_2\varepsilon_2)$ | Positive control only |
| **O3/C3** | Measured ratio differs from $(\kappa_1/\kappa_2)(n_2/n_1)$ beyond $\delta$ | In-model; needs the scheduler (n3) |
| **CF-specific observational number** | **None exists** (l.328) | This is the project's main gap. It is honestly stated |

---

## 8. Checklist mapping (`REVIEW_GUIDELINES.md`)

| Heading | Findings |
|---|---|
| 1 Literature & Citations | Round-1 citation corrections verified; n2, n4; R2, R4 |
| 2 Logical coherence | N1, N2, N3, n1 |
| 3 Formalization & Math | S2, S4, S7; n3; the mapping in m8 verified |
| 4 Compatibility with experiment | n4; P1–P3 consistent with data |
| 5 Falsifiability | §7; N3 |
| 6 Safety / Ethics | Nothing to flag. The speculative layer is explicitly out of scope (l.22) |

## 9. Severity count

| Severity | Count | Items |
|---|---|---|
| Critical | 0 | — |
| Major | 3 | N1, N2, N3 |
| Minor | 4 | n1–n4 |
| Remark | 5 | R1–R5 |

Round-1 items: **M1–M5 resolved** (M2 resolved for the core, with a conditional re-entry via C1; M5 with bibliography pending). **m1–m10 and r1–r8 resolved.** Both citation corrections are verified.

---

## 10. Overall verdict

**v0.2 is a substantial, honest and technically correct revision. Every round-1 item is resolved, and both citation corrections are right.** On §0–§4 it would pass a critical peer reading as a methods note. The derivations are correct. The Lemma is the right statement. The Vasileiou reading is now accurate, apart from the incompleteness in n4. The GW arithmetic is correct at 26 Mpc.

The price of the revision must be stated plainly, and the note almost does so (N1). With the relativity principle and a law-level finite speed **postulated**, the physics core is equivalent to the postulates of special relativity. The information premises A1–A2 do no work in it. The thesis "finite information plus finite update rate gives $c$" is currently an **interpretation, not a result**, and the core makes no observational prediction beyond SR/GR.

What has been gained is still real:
- a set of correct negative results;
- a precise open question (a law-level, frame-free reason for one finite invariant speed shared by all species);
- an in-model programme (O3) that links CF to existing QCA work.

The **O3 specification** is a good start but **not yet circularity-proof**. G1–G3 stop universality-by-construction in its obvious forms, but not $c$ entering through Planck-unit or rest-energy calibration (N2). For C1, G1 cannot be checked until $g(\theta)$ is derived (N3). Phase-1 outcomes are analytic, so they should be derived and pre-registered before any run.

**Recommendation:** minor revision of the note (N1 statement, n1–n4), and a **major revision of §4A's guards (N2, N3) before Grace implements patch 0020.** Which rule to choose (C1, C2, C3 or none) remains Daniel's decision. This report does not make it.

*End of review, round 2. The reviewer advises; the author side decides and revises.*
