# Review of Noether, *CosmicFirewall: formalisation note v0.3.1* (round 4)

**Reviewer:** Wolfgang Pauli (independent scientific reviewer, SAIS One team; not a co-author)
**Date:** 2026-12-05, 23:30 CET (Europe/Amsterdam)
**Guidelines followed:** `REVIEW_GUIDELINES.md` (CL1–CL6) and `docs/wiki/Review-Guide.md` (Q1–Q6).
**Status:** local working file. Nothing posted, pushed, mailed or opened.

## 0. Inputs (final versions, per the coordinator's correction of 23:08)

| File | sha256 | Expected |
|---|---|---|
| `noether/formalisation-note-v0.3.1.md` (709 lines) | `63ed69ea7b963b71b6b116f8bedf339a720b5a199e56c8c7a25d3086b17a90a2` | `63ed69ea…90a2` ✓ |
| `noether/CHANGES-v0.3-to-v0.3.1.md` (168 lines) | `a5a3ba49f9ad5fb28f968123fecb2604afe5790f3c14cf811b22ded2a18272ca` | `a5a3ba49…72ca` ✓ |
| `noether/response-to-pauli-v0.3.md` (32 lines) | `ebf3dd542fb6d6a5974f8fd983d5cebfefae0feac953d0f7921e48e28a22052e` | `ebf3dd54…52e` ✓ |

**Provenance notes:**
- The first brief's hashes (`9bc99fbd…039b0a`, `0ec729a6…e76fe6`) were earlier states of the same files. This review covers the final state only, which I snapshotted to `pauli/work/snap-v0.3.1/`.
- Context read: Curie's `GRB_LIV_SOURCES.{csv,md}`, `verification/p1-annals/REPORT.md` (sections), `QCA_C1_CHECK.md` (unchanged) and `references.bib`.
- The GRB-to-QCA conversion is reviewed separately in `pauli/review-grb-to-qca-conversion.md`.

**Primary sources I read myself this round:**
- arXiv:1407.6928v1, eqs. (7), (9), (42)–(44) and §VI.
- The *Ann. Phys.* 368, 177 (2016) layout copy from the authors' group site, `https://wordpress.qubit.it/wp-content/uploads/publications-dariano/1407.6928.pdf`, sha256 `8baa9b2e…97a6` (the same file Curie used). Its eqs. (44)–(45) and the text around them. This is **not** the publisher's version of record (VOR).
- arXiv:1306.1934v2, eqs. (27), (29), (A82)–(A83).
- LHAASO, arXiv:2402.06009v3 (= *PRL* 133, 071501): eqs. (2), (4), Tab. I and §IV.
- MAGIC, arXiv:2001.09728 (= *PRL* 125, 021301): eq. (4), Tab. I and summary.
- Vasileiou et al., arXiv:1305.3463v1: eqs. (1)–(2), Tab. IV and Tab. V (re-read).
- Margolus & Levitin, arXiv:quant-ph/9710043v2: abstract and introduction.
- Collins et al., arXiv:gr-qc/0403053: abstract.

**Public repository.** I checked it read-only:
- `git ls-remote`: `main` = `research-live` = `f2f73f3`, which confirms Mario's report.
- Raw `README.md` at `main` and at `16eddd1` is byte-identical (sha256 `a8d31d1e…28be`).
- I also read `docs/wiki/Home.md` at `main`.

## 1. Summary

v0.3.1 handles the round-3 review well.
- **P1:** the correction is now right in substance. I re-derived the coefficient from the paper's own definitions, and it is $n=1$, polarisation-independent and anisotropic. I confirmed the printed-prefactor discrepancy ($3\sqrt3$) in both the arXiv text and the Annals-layout copy, and I re-derived the sign.
- **P2:** resolved. The public README now says the relativity principle alone does not give a finite invariant speed, and it carries the "no prediction beyond SR" non-claim.
- **Certified lower bound:** the Lipschitz argument is mathematically valid, and $L=1/\sqrt3$ is a true upper bound (the sharp value is $1/2$, numerically). Two things need fixing before the certificate is used: sign-dependent bounds, and stating precisely what is still pending.
- **Main new issue (major):** the GRB "test" can no longer be pre-registered blind. The data are public, and the conversion now tabulates which cells bite. Each remaining free choice (orientation option, calibration $a/\ell_P$, Tab. V vs Tab. IV, which bursts, $A^\pm$) can change the verdict.

**Counts:** critical 0 · major 1 · minor 6 · remarks 5.

## 2. Status of previous points (check a)

| Point | Status | Evidence (v0.3.1 line) | Comment |
|---|---|---|---|
| **P2** RP alone vs RP+F (public wording) | **resolved** | §8 l.682–707; README `main` l.31 | Public README l.31 (last sentence): "The relativity principle, or coherent causal order, alone does not yield a finite invariant speed." l.72: "In its current form, the core makes no prediction beyond special relativity…". Home.md l.7 uses the same research-question sentence. The §8 constraints 1–4 are retained in the note. |
| **P1** QCA linear term | **resolved in substance**; see §3 | l.339, l.387, §4.5 l.431–480, §4A.7 | Helicity reading withdrawn everywhere I checked. Residuals: minors n1 (overclaim at l.339) and n5 (printed-sign reading). |
| **N1** core ≡ SR postulates | resolved | l.111, §P l.41–45, §5 | §P's "falsifiable, not confirmable" is consistent with N1. |
| **N2** c-leaks | resolved in spec; enforcement partly | G0 l.501–502 (m5 residual stated) | Unchanged in substance. Code enforcement is still Grace/Edsger's. |
| **N3** analytic outcomes / pre-registration | **resolved for O3; reopened in observational form** for P2-ToF | §4A.8, §4.5 | O3: closed form registered (m2), D1/D2 adopted, controls stated. P2-ToF: see major **M1**. |
| **R1** RP in Daniel's words | open (Daniel) | §7 item 1 | |
| m1 Vasileiou omissions | resolved | l.332–335 | Values match Tab. IV as I read it (incl. SMM 5.9, Likelihood 4.2). |
| m2 exact C1 ratio | resolved (note); record side is Grace's | l.534, §4A.5, D1 l.611 | D1 arithmetic correct: $0.523\%>2\delta\Rightarrow\delta<0.26\%$. |
| m3 "share one low-$k$ speed" | resolved | l.535 | |
| m4 §1.6(iv) label | resolved | l.207–209 | |
| m5 runtime-input provenance | partly (text only, by design) | l.502 | Correctly routed to Grace/Edsger. |
| m6 G1 symmetry loophole | resolved | G1 | The added "Pavia-programme results that assume isotropy/parity are family choices" sentence is fair and does not overreach. |
| m7 meaning of $v_0$ | resolved | l.534 | My numbers reproduced correctly. |
| m8 public consistency | resolved | README `main` l.53–72 (bullets l.57–58) | The old bullet 3 is gone; replacement bullets 3–4 are consistent with §2.3. Residual on bullets 1–2: minor n4. |
| r1 label collision | resolved | Rd-1/Rd-2 | |
| r2 C1 attribution | resolved | l.499–502 | |
| r3 units | resolved | l.497 | |
| r4 calibration number | resolved | l.534 | $2.93\times10^{-46}$ ✓ |
| r5 tag | resolved | l.197 | |
| r6 repo provenance | resolved | header l.31, §8 | I verified `main` = `f2f73f3` and README identical to `16eddd1`. The "not re-verified" flag can be lifted. |
| r7 "yet" | open (Daniel) | §8 constraint 4 | The current README does not use "not yet enter", so the point is moot for now. |

## 3. P1: is the correction now right? (check b)

**Derivation, redone.**
- From 1407.6928v1 eq. (7): $d^\pm_{\mathbf k}=c_xc_yc_z\pm s_xs_ys_z$, with $c_\alpha=\cos(k_\alpha/\sqrt3)$ and $s_\alpha=\sin(k_\alpha/\sqrt3)$. The Weyl quasi-energy is $\lambda^\pm_{\mathbf k}=\arccos d^\pm_{\mathbf k}$.
- From eq. (43): the photon has $\omega(\mathbf k)=2|n_{\mathbf k/2}|=2\lambda_{\mathbf k/2}$. It is the same function for both polarisation operators $\gamma_\pm$ (eq. 42).
- Small-$k$ expansion, with $\mathbf u=\mathbf k/\sqrt3$:
$$d^\pm\simeq1-\tfrac{|\mathbf u|^2}{2}\pm u_xu_yu_z,\qquad \lambda^\pm\simeq|\mathbf u|\bigl(1\mp|\mathbf u|\,\zeta\bigr),\qquad \zeta=\hat n_x\hat n_y\hat n_z .$$
- Hence $\omega\simeq\frac{|\mathbf k|}{\sqrt3}\bigl(1\mp\frac{\zeta|\mathbf k|}{2\sqrt3}\bigr)$, and the group speed is $|\nabla\omega|/v_0=1\mp\zeta|\mathbf k|/\sqrt3$.
- Numerical check (full gradient of the exact $\omega$; script `pauli/work/qca111_pauli.py`):

| Direction | $A^+$ | $A^-$ | Prediction |
|---|---|---|---|
| (111) | $(v_g/v_0-1)/|\mathbf k|=-0.1113$ | $+0.1109$ | $\mp1/9=\mp0.1111$ |
| $(1,2,3)/\sqrt{14}$ | $-0.0661$ | $+0.0661$ | $\mp0.06613$ |

  The agreement is at $|\mathbf k|=10^{-2}$ and $3\times10^{-3}$.
- **Sign:** $A^+$ (1407 labelling, $d^+$) is subluminal for $\zeta>0$. ✓ This agrees with the note.
- **Physical units:** with $\tau=a/(\sqrt3c)$ and $E=\hbar c|\mathbf k|/a$ we get $|\mathbf k|=(a/\ell_P)(E/E_P)$, hence
$$v_g/c=1\mp(a/\ell_P)\,\zeta\,(E/E_P)/\sqrt3 .$$
  This is the note's l.444 ✓. $|\zeta|\le1/(3\sqrt3)$ (AM–GM), so along (111) the coefficient is $1/9$ for $a=\ell_P$ and $1/(3\sqrt3)$ for $a=\sqrt3\ell_P$ ✓.
- **Polarisation independence:** ✓. Eq. (43) gives one $\omega(\mathbf k)$ for both $\gamma_\pm$.
- **Printed prefactor:** eq. (44) of arXiv v1 and eq. (45) of the Annals-layout copy are identical. Both print $c^\mp(k)\approx1\pm3k_xk_yk_z/|k|^2\approx1\pm k/\sqrt3$. Along (111) that is $|\mathbf k|/\sqrt3$, against the derived $|\mathbf k|/9$: a ratio of $3\sqrt3=5.196$ in the paper's $k$ ✓. I confirm the discrepancy in both versions I could read. The publisher's VOR is not checked.

**Tension with GRB 090510 / LHAASO for a Planck-calibrated tick.** This is my own comparison. It is **not** a registration and **not** an exclusion, and the orientation is unknown.
- The experimental convention is $v/c=1-sE/E_{\text{QG},1}$ (Vasileiou eq. 2; LHAASO eq. 2, $\eta_1=sE_{\text{Pl}}/E_{\text{QG},1}$; both read).
- So the model's $|\xi_1|=(a/\ell_P)|\zeta|/\sqrt3$ is to be compared with $E_{\text{Pl}}/E^{\lim}_{\text{QG},1}$ of the matching sign.
- The model maximum over all orientations is $|\xi_1|_{\max}=0.111$ for $a=\ell_P$ and $0.192$ for $a=\sqrt3\ell_P$.

| Cell (95%, one-sided) | bound on $|\xi_1|$ | exceeded at $a=\ell_P$? | exceeded at $a=\sqrt3\ell_P$? |
|---|---|---|---|
| 090510 Tab. V sub / sup | 0.556 / 0.313 | no, for any orientation | no |
| 090510 Tab. IV PV / SMM / Lik, sub | 0.132 / 0.169 / 0.192 | no | PV only if $|\zeta|>0.132$; SMM only if $>0.169$; Lik: never |
| 090510 Tab. IV Lik, sup | 0.091 | only if $|\zeta|>0.158$ (and superluminal sign) | only if $|\zeta|>0.091$ |
| LHAASO Tab. I ML (MINOS), sub / sup ($|\eta_1|$ = 0.12 / 0.11) | 0.12 / 0.11 | sub: no; sup: only at $|\zeta|\gtrsim0.19$, i.e. on the body diagonal, equal at two significant figures | if $|\zeta|>0.12$ / $>0.11$ |

**Verdict.**
- A Planck-calibrated tick ($a=\ell_P$) is **not** in tension with any conservative (Tab. V) cell for any orientation.
- It touches only single-method cells, and only for a narrow set of near-diagonal orientations with the superluminal sign.
- With the papers' identification $a=\sqrt3\ell_P$ it would be "disfavoured" (in the note's vocabulary) by single-method 090510 and LHAASO cells for orientations with $|\zeta|\gtrsim0.1$–$0.17$. It would still not be refuted by Tab. V.
- Any wording stronger than "in tension with single-method cells for some orientations" would overclaim.

## 4. Findings

### Major

**M1. The P2-ToF test cannot be pre-registered blind; the remaining free choices are now outcome-informed.**
- *Where:* §4.5 l.455–478 (options (a)/(b), decision rule, controls); §P D-2; and the separate conversion doc, which already tabulates per-cell outcomes.
- *What:* The GRB data and bounds are published. The coefficient is now computed, and the convention match is done (in the conversion doc and in §3 above). Anyone can therefore read off the verdict for every combination of the remaining choices before they are locked. Each choice can flip it:
  - option (a) or (b);
  - $a=\ell_P$, $\sqrt3\ell_P$ or free;
  - "refuted" by Tab. V only, or Tab. IV / LHAASO counted;
  - which bursts are included;
  - $A^+$ vs $A^-$ as families.
  - For example, at $a=\sqrt3\ell_P$ the Tab. V-only rule never refutes with 090510, while a rule counting LHAASO or Tab. IV single-method cells can "disfavour" (§3).
- *Why:* This is N3 in observational form. "Commit before the first run" (D2) cannot make a choice outcome-independent when the outcome is already computable. A later "not refuted" or "refuted" could be read as tuned.
- *What to show/change:*
  1. State in the pre-registration that the data, the coefficient and the convention match were known when the choices were made.
  2. Fix each choice by a criterion stated without reference to the verdict. For example: "the authors' own conservative cell"; "the calibration used in the cited QCA papers"; "all bursts with matched conventions".
  3. Report the verdict for **all** branches (a full table), not only the registered one.
  4. Keep "refuted" reserved for the conservative cells, as l.476 already proposes.

  These choices remain Daniel's.

### Minor

**n1. l.339 overclaims what time-of-flight excludes.**
- *What:* "Time-of-flight excludes a real tick whose linear term is polarisation-independent."
- *Why:* That holds only if its coefficient exceeds the bounds in the relevant direction. For this QCA at $a=\ell_P$ the maximal $|\xi_1|=0.111$ is below every 090510 Tab. V cell and every subluminal Tab. IV cell (§3).
- *Change:* "time-of-flight **constrains**", with the coefficient condition stated. l.338 ("an $O(1)$ term is excluded in most cells") is fine as it stands.

**n2. The note and the conversion doc now contradict each other, and two opposite $\xi$ conventions coexist.**
- *Where:* l.13, l.339, l.387, l.422, l.453, l.480 and l.608 say "no comparison with Vasileiou/LHAASO until the $\xi$ convention is matched". The conversion doc §3 does that match, correctly (verified, §3).
- *Second issue:* §4.1 uses $\xi_n<0$ = subluminal, while the conversion uses $\xi_1>0$ = subluminal (LHAASO/MAGIC $\eta_1$, Vasileiou $s$).
- *Change:* Update the note to point to the conversion as the matched form. Rename one of the two symbols (e.g. use $\eta_1$ for the experimental convention, as LHAASO and MAGIC do) before either document goes public.

**n3. The certified lower bound needs sign-dependent bounds, and its pending items are mislabelled.** See §5.

**n4. Margolus–Levitin conditions: wording, and they are attached to the wrong README bullet.**
- *Where:* l.98, l.699.
- *What the source says:* ML bound the time to reach an **orthogonal** state given the **average** energy above the ground state, $E-E_0$ (ML 1998, abstract and introduction: "depends only on $E-E_0$, the system's average energy minus its ground state energy"; "rate of orthogonal evolution"). "Fixed finite energy" should read "finite average energy above the ground state". "Evolution rate" should read "rate of orthogonal (distinguishable) evolution".
- *Placement:* The ML condition belongs to README bullet 2 ("quantum systems cannot perform distinguishable state transitions at infinite speed"), which is true only at finite average energy. §8 attaches it to bullet 1 only.
- *Bekenstein:* the conditions (finite energy, a capacity definition, applicability) are stated correctly in direction. A possible addition: in QFT formulations of the bound the relevant quantities are vacuum-subtracted, so "capacity" there is not a raw state count. I have not read a source for this round (**not verified**). Ask Curie for the reference (e.g. Casini 2008) before using it.

**n5. "The printed $c^\mp\approx1\pm$ gives the opposite sign" is a reading, not a fact; the label swap is confirmed.**
- *Where:* l.449; response l.32 item (3).
- *Printed sign:* The paper does not define which of $c^\mp$ belongs to which of $A^\pm$.
  - Read "top-to-top" ($c^-\leftrightarrow A^+$), it disagrees with the derivation.
  - Read by matching label ($c^+\leftrightarrow A^+$, so $c^+\approx1-\dots$), it **agrees**.
  - State it as ambiguous. The decision to take the sign from the derivation is right either way.
- *Label swap:* I checked the 1306/1407 swap myself. 1306.1934v2 eqs. (27) and (29) print $d^{A^\pm}=c_xc_yc_z\mp s_xs_ys_z$, opposite to 1407 eq. (7). Its appendix eqs. (A82)–(A83) print $\pm$; I did not establish whether the appendix $A^\pm$ are the same automata. Labelling by $d$ (as the note does) is the safe convention.

**n6. ChatGPT's harness point (ii) is correct as algebra.**
- *Where:* l.512 (recorded as "under review").
- *What:* The 0022a guard compares an **absolute** ratio difference ($|r-r_{\text{alt}}|>2\delta$). The verdict uses a **relative** statistic ($|v_a-rv_b|/\tfrac12(v_a+rv_b)\le\delta$).
- *Check:* At $r=10$, $r_{\text{alt}}=10.05$, $\delta=0.01$ the guard passes ($0.05>0.02$). But $r_{\text{alt}}$ sits at a relative distance $0.005<\delta$, so the verdict cannot separate the two. I checked the algebra, not the code.
- *Change:* This should be fixed (both on the same scale) before any O3 run. It belongs to Grace and Edsger, but it bears on N3 (separating power).

### Remarks

- **q1. Collins 2004 as an open risk** (§4A.8 l.606): handled correctly. I verified the abstract quote verbatim (arXiv:gr-qc/0403053; *PRL* 93, 191301). The dimension-4 argument is in the body, which I have not read. Its applicability to an exact-cutoff QCA is rightly left open.
- **q2. The $\mathbf k/2$ caveat may be stronger than "same order".** For linear Weyl dispersion, $|\mathbf k/2+\mathbf q|+|\mathbf k/2-\mathbf q|\ge|\mathbf k|$. A constituent spread transverse to $\mathbf k$ therefore raises $\omega$ at $O(q_\perp^2/k)$, which is a property of the composite state. Keep it **open, potentially important**, as l.451 does.
- **q3. "Falsifiable, not confirmable"** (§P; README l.17, l.23). The core is falsifiable only jointly with SR (P1–P3). The CF-specific falsifiability lies in model instances. README l.72 makes this clear enough; §P l.43–44 is accurate.
- **q4. "Real-tick QCA" vs the team choice RP.** Testing a real-tick QCA instance is legitimate, and l.476 correctly says a pass or fail does not touch RP or N1. Keep that sentence next to any public mention of P2-ToF.
- **q5. Option (a), four sources.** The numerical evidence (rotations onto nodal planes for $N\le3$, none for $N=4,5$) is plausible from the degree-of-freedom count, and it is correctly labelled not a proof.

## 5. Certified lower bound (check c)

**Mathematics.** Let $f(\mathbf n)=n_xn_yn_z$.
- $|\nabla f|^2=y^2z^2+x^2z^2+x^2y^2$.
- $\sum x^2y^2\le(\sum x^2)^2/3\iff\sum x^2y^2\le\sum x^4$, which is true. So $|\nabla f|\le1/\sqrt3$ on the unit sphere ✓.
- $f$ is homogeneous of degree 3, so $\nabla f\cdot\mathbf n=3f$ and $|\nabla_Tf|^2=|\nabla f|^2-9f^2$ ✓. This is zero on (111) ✓.
- Numerically, $\max|\nabla_Tf|=0.5000$, attained at the face diagonals $(0,1,1)/\sqrt2$, which lie on nodal planes. I checked this with $2\times10^6$ random points plus local refinement. A random-rotation test gave $\max|\Delta f|/\theta=0.499$. So $L=1/\sqrt3$ is a valid, about 15% loose, constant.
- A rotation by angle $\theta$ moves a unit vector by geodesic distance $\le\theta$. The rotation-angle metric is bi-invariant, so for a grid with covering radius $\rho$: $\min_R h\ge\min_{\text{grid}}h-\Lambda\rho$, where $\Lambda$ is the Lipschitz constant of $h(R)=\max_i h_i(R)$ ✓.
- **Is it a lower bound on what is claimed?** Yes. A certified lower bound $>1$ implies that for **every** orientation some source exceeds its bound. That is exactly "refuted for all orientations" (for that automaton, that $a/\ell_P$, those cells, and the leading-order model).

**Required fix (minor n3, part 1).**
- The bound per source depends on the sign of the predicted term (sub vs sup cells differ), and that sign flips across nodal planes.
- Then $h_i(R)=\dfrac{(a/\ell_P)\,|f(R^{\mathsf T}\hat{\mathbf k}_i)|}{\sqrt3\,b_i(\operatorname{sign})}$ is continuous (it is zero on the planes), but its Lipschitz constant is $\dfrac{(a/\ell_P)\,L}{\sqrt3\,\min(b_i^{\text{sub}},b_i^{\text{sup}})}$.
- The note's $\max_i(\text{scale}_i/\text{bound}_i)$ must use $\text{bound}_i=\min$ over the two signs, or the statistic must be defined accordingly. Otherwise the margin can be too small and the "certificate" invalid.

**Label (coordinator's question).** "Bound checked analytically by Dijkstra; numerical check pending" is accurate as attribution; I cannot verify what Dijkstra did, only the mathematics, which I now confirm independently. It is **not sufficient** for a certified-bound claim, and it locates "pending" in the wrong place (minor n3, part 2):
- The numerical check of $\max|\nabla_Tf|$ is **not** needed for validity, because $L=1/\sqrt3$ is proven. It only measures looseness; the value is $1/2$, numerically.
- What validity actually still depends on is:
  - (i) a **proof** of the covering radius $\rho$ of the actual $\mathrm{SO}(3)$ grid;
  - (ii) the sign-dependent bound handling above;
  - (iii) correct evaluation at grid points (code: Edsger);
  - (iv) the controls (i)–(v) of l.468 passing.
- l.466 ("use as certificate **plausible** until code verification") is the right status. The label should list (i)–(iv).

**Binding / outcome-independent?**
- Not binding yet, explicitly so: nothing is locked, and (a) has not been chosen. That is correct.
- Outcome independence: see M1. Once (a) is chosen, the grid, starts, tolerance and $\rho$ are technical and outcome-independent. The physics choices are not.

## 6. ML and Bekenstein conditions (check d)

The direction is correct: spatial boundedness alone does not give finite capacity, and ML supplies no universal tick. The wording needs the corrections in n4 (average energy above the ground state; orthogonal evolution; attach the ML condition to README bullet 2).

## 7. New overclaims or contradictions (check e)

1. l.339: "ToF excludes a real tick whose linear term is polarisation-independent" (n1).
2. The note's "no comparison until convention matched" versus the conversion doc, plus two opposite $\xi$ conventions (n2).
3. "Printed formula gives the opposite sign" (n5).
4. "Numerical check pending" presented as the open item of the certificate (n3).

No overclaim was found in §P, §8, §4A.8 or the public README.

## 8. Blockers for putting v0.3.1 in the public repo (check f)

Publishing is Daniel's decision. Fix first:
- **n2** (the internal contradiction with the conversion doc, and the $\xi$ symbol clash), if both documents go in.
- **n1** (one sentence).
- **M1:** add an explicit statement that P2-ToF is not yet a registered test and that its choices will be made with knowledge of the public data. A one-paragraph status line suffices for publication; the full M1 fix is needed before any "refuted/not refuted" claim.

Recommended but not blocking: n3, n4, n5. The public-facing README is already consistent with P2/N1; only n4 (README bullet 2 condition) touches it. The note should keep its "local working draft" header replaced by a clear "working note, not peer-reviewed" status line; that wording is Daniel's.

## 9. Overall verdict

v0.3.1 resolves P2, P1 (in substance), m1–m8 and r1–r6. The QCA ToF coefficient, its sign and the printed-prefactor discrepancy are now right, and I verified each independently. The certificate mathematics is valid.
- **Recommendation:** minor revision of the note.
- **P2-ToF:** major revision of the test design (M1) before it is presented as a test.
- **Publication:** no blocker for the public repo, provided n1, n2 and the M1 status line are fixed.

## 10. Decisions for Daniel

1. RP in his own words (R1).
2. For P2-ToF:
   - orientation option (a) or (b);
   - calibration ($a=\ell_P$, $\sqrt3\ell_P$ or free);
   - decision rule ("refuted" by Tab. V only?);
   - which bursts are included;
   - $A^\pm$ as alternative families.

   Each with the M1 disclosure.
3. C1 vs C2 or none; F1, F3; 6a, 6b, AI-12, TN-06, AI-08.
4. Whether v0.3.1 and the conversion doc go public, and with what status line.
5. "yet" (r7), if it reappears in public wording.
