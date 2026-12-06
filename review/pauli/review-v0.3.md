# Review of Noether, *CosmicFirewall: formalisation note v0.3* (round 3)

**Reviewer:** Wolfgang Pauli (independent scientific reviewer, SAIS One team; not a co-author)
**Date:** 2026-12-05, 22:30 CET (Europe/Amsterdam)
**Guidelines followed:** `REVIEW_GUIDELINES.md` (checklist CL1–CL6) and `docs/wiki/Review-Guide.md` (Q1–Q6) at repo snapshot `9cb0ca3` (read-only clone).
**Status:** local working file. Nothing posted, pushed, mailed or opened.

## 0. Inputs (sha256, all prefixes match the brief)

| File | sha256 | Prefix in brief |
|---|---|---|
| `noether/formalisation-note-v0.3.md` (577 lines) | `2f6629cb051b9a2075b497c6f824aeff9b842c1ecb4bb0dbd0466066bede281a` | `2f6629cb` ✓ |
| `noether/CHANGES-v0.2-to-v0.3.md` (50 lines) | `b27da0528046488af5550f229d5ba8369cb7f1d6562cec21b61129930496b680` | `b27da052` ✓ |
| `noether/response-to-pauli-v0.2.md` (45 lines) | `5e2b507b70888fe53789e878d6f03c32ab2028744a331362088eecb22637fe0d` | `5e2b507b` ✓ |
| `daniel-intuition/ai-review-synthesis-2026-12-05.md` (280 lines) | `5a681a7e48213969cd35954aef6ee7ceefa02318c5f9ae4db713f11e925e8acc` | `5a681a7e` ✓ |

Also inspected (not part of the brief, read only for checks (d) and (f)): `patches-followup/0021-…` (sha256 `08a29428…f279ce`) and `0022-…` (`1b00201f…fae07f8`), the units-scanner and CLI sections only; nothing was run. The synthesis was treated as input, not as authority.

**What "R1" refers to.** R1 is my round-2 remark R1: *"Daniel to confirm RP in his own words in the claim register."* Evidence: response-to-pauli-v0.2 (R1 row, routed to §0.3 and §7 item 1), note l.69 and l.540, synthesis §(f) F3 ("Pauli R1, l.172"). It is **not** the note's "reading R1" (average per-bit update time, §1.3, l.100), which shares the label. See remark r1.

## 1. Summary

v0.3 is a careful and honest revision. The N1 statement is now in the note in its full strength (l.82, l.325, §5 row 3), with a fair list of what is gained (l.327). The O3 guards are binding and, at specification level, close the three c-leaks and the analytic-outcome problem I raised in round 2. The C1 dispersion result $v_0^2/v_{\text{cone}}^2=\theta\cot\theta$, $v_0\simeq1-m^2/6$ is **correct**. I re-derived it independently and checked it against the published 1D Dirac QCA dispersion (§4 below). The evaluation of the blind AI reviews (§1.6) is mostly sharp and in places corrects the reviewers (e.g. (vi)).

Two new problems are serious enough to be majors:
- **P1.** The note reads the 3D QCA linear term as helicity-dependent and birefringent. The source text I read does not support that reading, and the conclusion drawn from it ("polarisation bounds, not time-of-flight") may run the wrong way.
- **P2.** The proposed public README/wiki wording in §8 says the finite invariant speed follows from the relativity principle alone. That is false by the note's own Lemma, and it would mislead a public reader.

**Counts:** critical 0 · major 2 · minor 8 · remarks 7.

## 2. Status of round-2 points (check a)

| Point | Status | Evidence (v0.3 line) | Comment |
|---|---|---|---|
| **N1** core ≡ SR postulates; A1–A2 idle | **resolved** (in the note) | l.82; l.325–327; §5 row 3 l.508; postulate F made explicit l.71 | Stated without hedging; "proven by inspection, given the team choice" is the right label. The public wording that implements it is **not** yet correct (P2). |
| **N2** c-leaks in G1–G3 | **resolved in specification; enforcement partly** | G0 (i)–(iv) l.408–413 | Leak 1 (Planck calibration) is blocked by (iii)/(iv); Leak 2 ($\varepsilon_s=m_sc^2$) by (ii) and l.451; Leak 3 (holographic/Bremermann) by (ii) and l.457. Residual: the scanner cannot see runtime inputs or dimensionless Planck ratios (minor m5). Enforcement is not run (Edsger). |
| **N3** analytic outcomes, leaky G1 | **resolved in specification** | G1 l.414, G2 l.415, G4 l.417, §4A.1 l.421, false-pass l.471, 0022 guard l.492 | The massless shift QCA is excluded explicitly. G2 correctly blocks a C1 run until $g$ is derived in 2D/3D (l.436). Residual symmetry loophole in G1 (minor m6). |
| **R1** Daniel confirms RP in his own words | **open, correctly routed to Daniel** | l.69, l.319, l.540 | Not something the author side can close. |
| n1 Loc status | resolved | §0.3 l.73–74 | |
| n2 Lemma origin | resolved | l.275 `[known]`, Ignatowsky / Lévy-Leblond / Mermin | Mermin metadata re-verified (§6). |
| n3 C3 not implementable | resolved | l.455–457 | "C3 reduces to C1 with a species tick" is correct. |
| n4 Vasileiou completeness, polarisation scope | **mostly resolved** | l.295–302, l.374 | Per-GRB/method values match arXiv v1 Tab. IV/V as I read them, with two omissions (minor m1). The polarisation-scope argument now carries P1. |
| R2 closest prior work | resolved | l.444, l.475–478 | Bibeau-Delisle reclassified; metadata verified (§6). |
| R3 C2 conditional | resolved | l.452 | |
| R4 Einstein 1905 | resolved (Curie) | l.315 | Not re-checked by me. |
| R5 scope of $n$ | **partly** | l.345, l.349–353, l.392 | The "family-dependent $n$" conclusion stands; the "helicity-dependent" part does not (P1). |

## 3. Findings

### Major

**P1. The 3D QCA linear term is read as helicity-dependent / birefringent; the source text points to automaton-choice dependence and to time-of-flight tests.**
- *Where:* §4.1 R5 l.351; §3.3 reason 2 l.303; §4.4 P2 l.385; §4.4 R5 l.392; §4A.7 l.481–488; CHANGES A2.
- *What:* The note says the 3D "Weyl QCA" has a linear correction $c_\mp(k)\approx1\pm3k_xk_yk_z/|k|^2$ that is helicity-dependent and birefringent. It concludes that this class "falls under polarisation bounds, not time-of-flight", and §4A.7 designs a test with "both helicities entered as separate species".
- *What the source says:* I read arXiv:1407.6928v1 (Bisio, D'Ariano & Perinotti, *Ann. Phys.* 368 (2016) 177), eqs. (7)–(9), (44) and the text of §VI.
  - Eq. (44) is as quoted: $c_\mp(k)\approx1\pm3\,k_xk_yk_z/|k|^2\approx1\pm k/\sqrt3$ along (111).
  - But the paper says "There are only two QCAs" $A^\pm_{\mathbf k}$ (eq. 7), that Maxwell's equations "are recovered for both choices of $A_k=A^\pm_k$", and that "depending on the automaton $A^+(k)$ or $A^-(k)$ … we obtain corrections to the speed of light with opposite sign".
  - It then points explicitly to **GRB time-of-flight** observations as able to detect corrections "of the same order as in Eq. (44)".
  - On that text, the sign belongs to the **choice of automaton**, and the photon of one model has one sign. That is a polarisation-independent, direction-dependent (odd, anisotropic) linear term, not birefringence.
  - I have not read the whole paper, and I did not find "helicity" or "birefringence" in it (text search of the arXiv v1 PDF). So: "not supported by the passages I read", not "proven wrong".
- *Why it matters:* If the reading in the note is wrong, the conclusion inverts. A real-tick QCA calibrated at $a=\ell_P$ would carry $|\xi_1|$ of order $1/\sqrt3\approx0.58$, or about 1 if $k/\sqrt3$ is taken as the physical momentum (eq. 9). The value is maximal along (111) and depends on the source direction relative to the lattice axes. That is the range probed by the GRB 090510 Tab. IV cells ($|\xi_1|\lesssim0.13$–$0.19$ subluminal; $0.09$ superluminal, Likelihood).
  - I do **not** claim this QCA is excluded: that needs the sky direction, the lattice orientation and a calibration (G0 iv).
  - But "out of time-of-flight reach" is not established.
  - This also bears on §3.3 reason 2: a real tick with an anisotropic linear term is **not** shielded from Vasileiou-type bounds by birefringence.
- *What to show/change:* Cite the sentence (paper and page) that establishes helicity dependence *within one automaton*, or revise l.303, l.351, P2, R5 and §4A.7.
  - Under the revised reading, the §4A.7 test is "$A^+$ vs $A^-$ as alternative families" (a model choice for Daniel), plus a direction-dependent odd term within one species.
  - The point about patch 0021's even-power fit (l.483) stands either way and is a good catch.
  - Ask Marie to re-check QCA_C1_CHECK §2.6/§6 on this point specifically.

**P2. §8 public wording: "the finite invariant speed follows from the relativity principle" is false as stated and drops the second postulate.**
- *Where:* §8 l.569 (README: "the existence and invariance of that speed rest on the relativity principle, taken as a postulate"); l.575 (Home: "the finite invariant speed follows from the relativity principle, taken as a postulate").
- *Why:* By the note's own Lemma (l.273–277) and N1 statement (l.325), RP with I1–I6 gives $K\ge0$, and $K=0$ (Galilei) is allowed. A finite invariant speed needs **RP plus F** (law-level finiteness): "the premises that give $K>0$ are I1–I6 plus F".
  - A public reader of the proposed text would conclude that RP alone yields a finite speed. They would also conclude that only the information-based *explanation* is missing, when in fact finiteness itself is postulated (F, l.71).
  - That overstates what the current formalisation has.
  - It also hides the honest headline of N1: the current core is equivalent to the two postulates of special relativity.
- *What to change:* The public text should name both postulates. In substance it should say: "rest on the relativity principle together with a postulated finite limiting speed (i.e. the postulates of special relativity)". I advise and do not draft Daniel's wording; his writing guide applies.

### Minor

**m1. Vasileiou per-GRB statements: two omissions.**
- *Where:* l.298–299 (and CHANGES A1).
- *What:* Against arXiv:1305.3463v1 Tab. IV as I read it:
  - (i) At 99.5% subluminal, GRB 090510 Likelihood gives $4.2\,E_{\text{Pl}}$. So "narrowly (PairView 1.3, SMM 1.2)" is true for two of three methods; Likelihood excludes $|\xi_1|=1$ comfortably.
  - (ii) "The other three GRBs: no Tab. V value excludes $|\xi_1|=1$" is correct for Tab. V. But single-method Tab. IV cells of those GRBs do exceed 1: 090926A subluminal SMM 95% $=8$, Likelihood 95% $=1.2$; 080916C superluminal PairView 95% $=18$, SMM 95% $=5.4$.
- *Why:* The text is not wrong, but a reader could take "no exclusion from the other GRBs" as table-wide.
- *What to change:* Add the Likelihood 99.5% value and one sentence that the other GRBs' Tab. IV single-method cells exceed 1 in a few cases, with Vasileiou's own caveat on confidence intervals near zero (their §V; I read the remark, not the full argument).

**m2. Pre-register the exact C1 ratio, not $1-m^2/6$.**
- *Where:* l.433, l.443, l.471, l.491.
- *What:* $1-m^2/6$ is correct only to $O(m^2)$. The next terms are $v_0=1-\theta^2/6-\theta^4/40-\dots=1-m^2/6-29m^4/360-\dots$ (§4).
  - At $\theta=0.5$: exact $v_0=0.95668$, while $1-m^2/6=0.96169$ (relative error $0.52\%$) and $1-\theta^2/6=0.95833$ ($0.17\%$).
  - The 0021 fixture tolerance is $\delta=0.00395$.
  - l.471 itself recommends "$\theta_s\sim1$" to beat the false-pass problem. In that regime the approximate form would produce a **spurious fail**: at $\theta=1$, $0.8013$ vs $0.8820$.
- *What to change:* G2 records should carry the closed form $v_0=\sqrt{\theta\cot\theta}$ with $\theta=\arcsin m$. The expansion should be used only as an explanatory estimate.

**m3. Internal inconsistency on whether minimal-QCA species share $v_0$.**
- *Where:* l.443 vs l.444.
- *What:* l.443 correctly states that $v_0$ is mass-dependent at $O(\theta^2)$ in family (b). l.444 says that in free minimal QCAs "all species share one cone and one low-$k$ speed and differ only in $m$".
- *Why:* Both cannot hold for massive species. Presumably l.444 means the massless low-$k$ speed (or the cone).
- *What to change:* Qualify l.444.

**m4. §1.6(iv) "proven given A-SCH" overstates.**
- *Where:* l.178–180.
- *What:* The algebra $I_{\max}=A/(4l_P^2\ln2)$ at $R=R_S$ is correct; I checked it and the units. But "a volume-filling spacing $L/N^{1/3}$ is inconsistent with the bit count it uses" needs a further premise: that the degrees of freedom are localised on the horizon (holographic localisation). Nothing logically forbids distributing an area-scaling number of bits through a volume. The spacing is then just a geometric average.
- *What to change:* State the premise and relabel the inconsistency **plausible** (the area scaling itself stays proven given A-SCH). The conclusion (TN-06 is not a derivation route) does not depend on it; (iii) already suffices.

**m5. G0 enforcement cannot see runtime inputs or dimensionless Planck ratios.**
- *Where:* l.413; patch 0021 `tests/test_routeb_units.py`; `routeb/cli.py`.
- *What:* The scanner checks source text for SI constants, banned names and imports. That is good and tested on synthetic violations.
  - Species parameters, however, enter at runtime via `--species` strings and the pre-registration JSON, which no scan covers.
  - A dimensionless literal such as $m_e/m_P\approx4.19\times10^{-23}$ is not in `SI_VALUES`.
  - So G0(ii) ("no input derived from an expression containing $c$") is a provenance rule that code cannot enforce.
- *Why it is only minor:* With dimensionless reporting (G0 iii) such a leak cannot make $c$ appear as a result. It can only smuggle physical motivation into the inputs.
- *What to change:* Add a per-input `provenance` field to the pre-registration record ("lattice choice" / "dimensionless ratio from …"), reviewed before locking. This is for Grace and Edsger, not physics.

**m6. G1 symmetry loophole.**
- *Where:* l.414.
- *What:* "The most general local unitary … for stated symmetries" is outcome-independent only if the stated symmetries do not encode the outcome.
- *Why:* Imposing (deformed) Lorentz covariance, as Bisio, D'Ariano & Perinotti (2016, *PRA* 94, 042120) do with RP as input (l.287), or imposing isotropy of $v_0$, would make universality an input.
- *What to change:* G1 should list excluded symmetry inputs explicitly: relativistic covariance and equality or isotropy of species speeds.

**m7. What "mass-dependent $v_0$" means physically for a massive species.**
- *Where:* l.434, l.443.
- *What:* In family (b) the maximal group velocity is $n=\cos\theta$ (at $k=\pi/2$), and $\cos\theta<\sqrt{\theta\cot\theta}=v_0$ for all $\theta>0$. I checked this numerically for $\theta=0.1,0.5,1$: $v_{\max}=0.99500,\,0.87758,\,0.54030$ vs $v_0=0.99833,\,0.95668,\,0.80131$.
- *Why:* No wavepacket of a massive species ever moves at $v_0$. $v_0$ is the coefficient of the low-energy effective dispersion $\omega^2\simeq\theta^2+v_0^2k^2$ (Coleman–Glashow-type "maximal attainable velocity" of the EFT), not a signal speed. The note distinguishes the three speeds correctly (l.434).
- *What to change:* The phrase "in-model Lorentz violation at $O((M/M_{\text{lattice}})^2)$" should say it refers to that EFT coefficient. All three speeds differ from each other at $O(\theta^2)$.

**m8. §8 scope: the public pages would remain internally inconsistent.**
- *Where:* §8 vs README `## Current Claims` (public HEAD, bullet 3: "coherent causal order requires a finite relation between spatial separation and temporal update"). §3.5 l.327 flags this list.
- *What:* That bullet is contradicted by the note's own Galilean counterexample (§2.3 l.227: infinite signal speed, order preserved). §8 proposes changing only README l.7 and Home l.5.
- *Why:* Approving §8 alone would leave the README asserting in one section what it withdraws in another. Neither proposal says that the current core makes **no observational prediction beyond SR/GR** (l.82). For a public reader that is the most important consequence of N1.
- *What to change:* Extend §8 to the Current Claims list, or state explicitly that it is deferred. Consider including the no-new-prediction sentence. Wording is Daniel's.

### Remarks

- **r1. Label collision.** "R1/R2" denote both the two readings of $T_{\text{proc}}$ (§1.3, §1.5, l.506) and my remarks (l.69, l.540). The synthesis needed "Pauli R1" to disambiguate. Consider renaming the readings (e.g. Rd-1/Rd-2).
- **r2. Attribution and status of the C1 derivation.**
  - l.431 says the expansion was "also done independently by Pauli". In round 2 I gave only the $\theta\cot\theta$ illustration.
  - This round I re-derived it in full, including the $m$-mapping and higher orders (§4). I also verified the dispersion and the inverse-mass coefficient in Bisio, D'Ariano & Tosini (2015).
  - The label at l.434 can therefore be upgraded: the dispersion is verified in the literature, and the low-$k$ expansion is checked by the author side and by me. The explicit statement $v_0\simeq1-m^2/6$ itself I did **not** find in the literature (not searched exhaustively).
- **r3. Units sentence, family (a).** l.429: "$J_s$, $M_s$ dimensionless … dimensionally $J_sa/\hbar$, m s$^{-1}$". The second expression treats $J_s$ as an energy. Keep one convention per sentence.
- **r4. A calibration-labelled number is allowed.** l.443 gives no number "because computing one would need a $c$-containing calibration". G0(iv) permits a labelled calibration. For an electron at $a=\ell_P$: $\Delta v_0/v_0\sim(m_e/m_P)^2/6\approx2.9\times10^{-46}$ (my arithmetic, $m_e/m_P\approx4.19\times10^{-23}$). Giving it, labelled "calibration", would make "not testable" concrete. This is optional.
- **r5. §1.6(ii) label.** "Proven as a statement about the literature" is better tagged `[known]`. The content is right, and "what survives" (A1 as a $c$-free finite local dimension) is the correct constructive conclusion.
- **r6. Repo provenance.** §8 quotes README l.7 and Home l.5 from `9cb0ca3`/`2c76ba4`. The public HEAD is now `4e930bd` (checked via `git ls-remote`). Both quoted lines are byte-identical there (diffed), so nothing changes, but the provenance line should name the current HEAD when Daniel decides.
- **r7. "do not yet enter".** In §8, "yet" signals an expectation that the information premises will enter. That is a legitimate statement of programme, but it is Daniel's to make. It belongs with "author's intuition", not with a result.

## 4. C1 derivation, redone independently (check c)

**Assumptions.**
- 1D Dirac QCA in lattice units ($a=\tau=1$, $\hbar=1$; $\omega$ is the quasi-energy per tick, $k\in(-\pi,\pi]$ per spacing).
- Transition matrix $U(k)=\begin{pmatrix} n e^{ik} & -im\\ -im & n e^{-ik}\end{pmatrix}$ with $n,m\ge0$, $n^2+m^2=1$.
- Write $n=\cos\theta$, $m=\sin\theta$, $\theta\in[0,\pi/2]$; $m$ is the QCA mass parameter.
- Low-$k$ speed defined as the coefficient $v_0$ in $\omega^2=\omega_0^2+v_0^2k^2+O(k^4)$ (as in G3); $v_{\text{cone}}=1$.

**Source check (verified).** I read Bisio, D'Ariano & Tosini, arXiv:1212.2839v2 = *Ann. Phys.* 354, 244 (2015), doi:10.1016/j.aop.2014.12.016.
- Eq. (19)–(20) give exactly this $U$ with $n^2+m^2=1$.
- Eq. (22) gives $\omega(k,m)=\arccos\!\big(\sqrt{1-m^2}\cos k\big)$, i.e. $\cos\omega=\cos\theta\cos k$, which matches note l.431.
- Their eq. (40) gives the "diffusion" coefficient $D=\partial_k^2\omega$. At $k_0=0$ it reduces to $D=\sqrt{1-m^2}\,m^2/m^3=n/m=\cot\theta$, which agrees with the expansion below.

**Derivation.** $\omega(0)=\arccos(\cos\theta)=\theta$. Expanding $\cos\omega=\cos\theta\cos k$ at small $k$ gives $\omega\simeq\theta+\tfrac{k^2}{2}\cot\theta$, hence
$$\omega^2=\theta^2+\theta\cot\theta\;k^2+c_4(\theta)\,k^4+\dots,\qquad c_4(\theta)=-\tfrac{\theta^2}{45}+O(\theta^4).$$
The $k^2$ coefficient is exact (symbolic series), so
$$\frac{v_0^2}{v_{\text{cone}}^2}=\theta\cot\theta=1-\frac{\theta^2}{3}-\frac{\theta^4}{45}-\dots,\qquad v_0=1-\frac{\theta^2}{6}-\frac{\theta^4}{40}-\dots$$
With $\theta=\arcsin m$, so that $\theta\cot\theta=\arcsin(m)\sqrt{1-m^2}/m$:
$$v_0=1-\frac{m^2}{6}-\frac{29\,m^4}{360}-\dots$$

**Numerical check** (finite difference of $\omega^2$ vs closed form). $\theta=0.1,0.3,0.5,0.6,1.0$ give $v_0^2=0.996664,\,0.969818,\,0.915244,\,0.877018,\,0.642093$. These equal $\theta\cot\theta$ to six digits and agree with my round-2 values and with note l.434.

**Verdict.** **Correct.**
- $v_0^2/v_{\text{cone}}^2=\theta\cot\theta$ holds exactly for this QCA.
- $v_0\simeq1-m^2/6$ is correct to $O(m^2)$, with an $O(m^4)$ remainder of $-29m^4/360$.
- It is consistent with my earlier illustration $\theta\cot\theta\simeq1-\theta^2/3$.
- The physical rest energy in lattice units is $\theta=\arcsin m$, not $m$; this is irrelevant at leading order.
- Caveats: m2 (pre-register the closed form), m3, m7.
- I did **not** compare with Bialynicki-Birula (1994) or check D'Ariano & Perinotti's (2014) 3D $\sqrt3$ statement (l.436); both are not verified by me.

## 5. New overclaims (check b)

1. **§8 public wording:** RP alone presented as yielding the finite invariant speed (P2). The README Current Claims list is left unaddressed, and the no-new-prediction consequence is missing (m8).
2. **§4.1/§4A.7/P2:** "birefringent, so polarisation bounds and not time-of-flight" is not supported by the source passages I read (P1).
3. **§1.6(iv):** "proven" for an inconsistency that needs an extra localisation premise (m4).
4. **l.444:** "species share one low-$k$ speed" overstates the minimal-QCA result for massive species (m3).

No overclaim found in §0.4, §3.5, §4.4 or §5. The N1 statement, the "honest summary" (l.394) and the §4A.1 phase-1 = verification framing are stated at the right strength.

## 6. Guards G0–G4 (check d)

- **Binding:** yes. l.406 states that a violating run "is not an O3 result".
- **Leak-free at specification level:** yes for the three leaks of round 2; G0(iii)–(iv) make $c$ unreachable as an output.
- **Residual gaps:** input provenance at runtime (m5) and the G1 symmetry loophole (m6). Neither re-inserts $c$ into a result.
- **Not verified:** that patch 0021/0022 behave as described. The author side did not run them; neither did I (Edsger's domain).
- **Correct design points:** G2 blocking any C1 run until $g$ is derived for the chosen 2D/3D family; the false-pass warning (l.471); and the 0022 separating-power guard. These are good.
- **Most testable rule:** unchanged. In phase 1 every rule is analytic, so nothing is tested about nature or even about the rule; only phase 2 can surprise. Which rule to choose is Daniel's decision.

## 7. Synthesis §(c) points (check e)

All ten items are addressed:

| Synthesis §(c) | v0.3 | My assessment |
|---|---|---|
| 1 joint saturation / black holes | §1.6(i) l.164 | Correct; "only" properly labelled plausible. |
| 2 reversal objection | §1.6(ii) l.166–170 | Correct and well handled (logical form accepted, limit form ill-posed). r5. |
| 3 serial vs parallel | §1.6(iii) l.172–176 | Algebra checked; $N=(\pi^2/\ln2)^{3/2}\approx53.7$ ✓. |
| 4 volume vs area | §1.6(iv) l.178–180 | Algebra ✓; label overstated (m4). |
| 5 NRQM + ML | §1.6(v) l.182 | Correct; the scope caveat (continuum vs lattice) is right. |
| 6 SI / "exactly c" | already in §2.2(iii) l.221 | Correctly treated as covered. |
| 7 ML whole-system | §1.6(vii) l.188 | Correct. |
| 8 GW170817 region-dependence | §1.6(vi) l.184–186 | Correct, and correctly narrower than the AI review. |
| 9 congestion → dilation | §1.6(viii) l.190, §7 item 7 | Properly not developed; left to Daniel (F3). |
| 10 Pauli N1–N3 | §0.4, §3.5, §4A.0 | Handled (§2 above). |

## 8. Verifications of the author's unverified items (check f)

Metadata via Crossref or the arXiv API, unless "read" is stated.
- **Mermin (1984)**, "Relativity without light", *Am. J. Phys.* 52, 119–124, doi:10.1119/1.13917: metadata ✓ (not read).
- **Jacobson & Mattingly (2004)**, "Einstein-aether waves", *Phys. Rev. D* 70, 024003, doi:10.1103/PhysRevD.70.024003: metadata ✓. The content (the $c_1\ldots c_4$ action) was not checked by me.
- **Bisio, D'Ariano & Tosini (2015)**, *Ann. Phys.* 354, 244, arXiv:1212.2839, doi:10.1016/j.aop.2014.12.016: **read** eqs. (19)–(22), (40).
- **Bisio, D'Ariano & Perinotti (2016)**, "Quantum Cellular Automaton Theory of Light", *Ann. Phys.* 368, 177–190, arXiv:1407.6928, doi:10.1016/j.aop.2016.02.009: **read** eqs. (7)–(9), (44) and §VI text (P1).
- **Bisio, D'Ariano & Perinotti (2016)**, "Special Relativity in a Discrete Quantum Universe", *PRA* 94, 042120, arXiv:1503.01017: metadata ✓.
- **D'Ariano & Perinotti (2014)**, *PRA* 90, 062106, arXiv:1306.1934: metadata ✓. The $\sqrt3$ low-$k$ statement is **not verified**.
- **Bisio, D'Ariano, Perinotti & Tosini (2018)**, "Thirring quantum cellular automaton", *PRA* 97, 032132, arXiv:1711.03920: metadata ✓. "The interacting case is largely unexplored" is **read** in the introduction of arXiv v1.
- **Bibeau-Delisle, Bisio, D'Ariano, Perinotti & Tosini (2015)**, "Doubly special relativity from quantum cellular automata", *EPL* 109, 50003: metadata ✓. The title is consistent with the single-Dirac DSR reading; content not read.
- **Arrighi, Nesme & Forets (2014)**, "The Dirac equation as a quantum walk: higher dimensions, observational convergence", *J. Phys. A* 47, 465302: metadata ✓.
- **Vasileiou et al. (2013)**, *PRD* 87, 122001: metadata ✓. arXiv v1 Tab. IV/V re-read (m1). The PRD table version is not checked.
- **GWTC-4.0 TGR II**, arXiv:2603.19020v2: abstract gives $m_g\le1.92\times10^{-23}$ eV/$c^2$ (90%) ✓; no journal reference yet.
- **GWTC-4.0 catalogue**, arXiv:2508.18082 → *ApJL* (2026) 1004(2), doi:10.3847/2041-8213/ae2c74: metadata ✓.
- **Tests of GR with GWTC-3**, arXiv:2112.06861 → *PRD* 112, 084080 (2025): metadata ✓. The value $2.42\times10^{-23}$ is not re-checked this round.
- **Jacobson, Liberati & Mattingly (2003)**, *Nature* 424, 1019–1021, doi:10.1038/nature01882: metadata ✓. The value $\eta>-7\times10^{-8}$ is **not verified** by me.

## 9. Overall verdict

v0.3 resolves N1, N2 and N3 at the level of the note and the specification. The C1 derivation is correct and now anchored in a verified source. The note states what the project is: a credible open problem statement plus a simulation study, with an SR-equivalent core. I agree with that self-assessment.

Remaining work:
- **P1:** re-read the QCA source before any claim about linear terms or "out of time-of-flight reach".
- **P2 + m8:** correct the public wording before Daniel approves it.
- The minors are quick fixes.

**Recommendation:**
- **Note:** minor revision.
- **§8 public wording:** must be corrected before approval.
- **Guards:** from the guard side there is no objection to Grace proceeding with patch 0020 under G0–G4, with m5/m6 added and the patches verified by Edsger. The rule choice is not mine to make.

## 10. Decisions that belong to Daniel (not made here)

1. Confirm or revise RP in his own words (R1, §7 item 1).
2. O3 rule: C1, C2 or none (synthesis F2); and the model family, including, if P1 holds, whether $A^+$/$A^-$ are alternative families (§4A.7).
3. Pivot to a $c$-free QCA core or not (F1); the congestion mechanism for AI-14 and how to register the reversal objection (F3).
4. Public wording of README l.7, Home l.5 and Current Claims, after P2/m8 are fixed; including whether to say "yet" (r7).
5. 6a ("no sequence"), 6b (decoherence event = update?), AI-12 (vacuum as medium), TN-06 (intended formula, from memory).
6. Whether to drop AI-08 ($c=\sqrt{\nu h/m}$) as an argument (l.211).
