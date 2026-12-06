# Conversion of published GRB \(n=1\) ToF bounds into bounds on \((a/\ell_P)\,\zeta\) (v0.3.6)

**Author:** Emmy Noether (CosmicFirewall, formalisation side)
**Date:** 2026-12-05; v0.3.6 status update 2026-12-06 (Europe/Amsterdam)
**Version:** v0.3.5 of the conversion note, in `noether/grb-to-qca-conversion.md`, replacing the previous version (sha256 `142760586e2008dfa8b3860c838c9a13acada517f8622a71fc80b46e7a93543b`, as on `main` `8539385`, PR #32; recoverable from git history) with the N1 scope fix only. Used with formalisation note v0.3.5. Local only. Nothing here is pre-registered, locked, posted, pushed or committed. **P2-ToF is not a registered (pre-registered) test.** The primary LHAASO column and the remaining M1 choices stay open with the author (Daniel). **v0.3.6 (2026-12-06), status lines only, no numbers changed:** Daniel decided option (a), strict; LHAASO Tab. I, ML (MINOS) (R25) as the main 221009A cell and ML (Calibrated) (R26) as sensitivity; $A^+$/$A^-$ as separate families; $a/\ell_P$ left open with both $a=\ell_P$ and $a=\sqrt{3}\,\ell_P$ reported (formalisation note v0.3.6, §P.2, §4.5). These choices were made with the data known (M1); P2-ToF is still not pre-registered. Script and CSV unchanged.
**Script:** `noether/grb_to_qca.py` (stdlib only). **Output:** `noether/grb_to_qca_bounds.csv`.

Labels: **[proven]** = algebra from stated assumptions; **[computed]** = numerical evaluation of that algebra on Curie's numbers; **[open]**.

---

## 0. Summary

1. The Planck energy in our group-velocity formula is the **standard** (not reduced) Planck energy
   \(E_{\mathrm{P}}=\hbar c/\ell_P=\sqrt{\hbar c^5/G}\approx 1.22\times 10^{19}\,\mathrm{GeV}\),
   with \(\ell_P=\sqrt{\hbar G/c^3}\). This is the same convention as Vasileiou, LHAASO and MAGIC. It is **not** the reduced Planck energy \(\sqrt{\hbar c^5/(8\pi G)}\). See §2.
2. Matching the experimental \(n=1\) convention \(v/c=1-s\,E/E_{\mathrm{QG},1}\) (\(s=+1\) subluminal) to the derived QCA formula gives, per sign and per automaton, **[proven given the identifications in §3–§5]**
   \[
   \frac{a}{\ell_P}\,|\zeta|
   \;<\;
   \sqrt{3}\,\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}^{\lim}}\,,
   \]
   where \(\zeta=\hat n_x\hat n_y\hat n_z\) is the product of direction cosines of the **propagation** direction in **lattice** axes, and \(E_{\mathrm{QG},1}^{\lim}\) is the published lower limit for the matching phenomenological sign.
3. The sign is taken from **our derivation**, not from the printed \(c^{\mp}\approx 1\pm\cdots\) of arXiv:1407.6928v1: \(A^+\) (i.e. \(d^+=c_xc_yc_z+s_xs_ys_z\)) is subluminal for \(\zeta>0\) and superluminal for \(\zeta<0\); \(A^-\) is the mirror.
4. A single source does **not** bound \(a/\ell_P\). The lattice orientation \(R\in\mathrm{SO}(3)\) is unknown, and \(\zeta=0\) on the three nodal planes. An implied number \(a/\ell_P<9\,E_{\mathrm{P}}/E_{\mathrm{QG},1}^{\lim}\) holds **only if** \(|\zeta|=1/(3\sqrt{3})\) (body diagonal). That clause is a hypothesis about \(R\), not a result.
5. Primary recommended cells (Curie's conservative / stated tables; 95% CL unless noted): Vasileiou Tab. V for 080916C, 090510, 090902B, 090926A; MAGIC Tab. I theoretical light curve for 190114C; LHAASO Tab. I, ML (MINOS) for 221009A. **090510 uses Tab. V (1.8 sub, 3.2 sup), not Tab. IV.** **221009A uses LHAASO Tab. I, ML (MINOS) (8.20 sub, 9.02 sup in Curie's \(E_{\mathrm{P}}\) units), not the abstract's “\(>10\,E_{\mathrm{Pl}}\)”.** Abdo 2009 *Science* (080916C) was not read by Curie and is not used. The PairView subluminal cell of 090926A is missing in the source and is left blank.
6. **Open, unchanged:** effect of the differing \(H_0\) (and \(\Omega\)) values; the \(\mathbf k/2\)-constituent-spread caveat; the 1306/1407 label swap (unchecked by Curie); Collins' dimension-4 interaction threat. This document is not a registration.

**Terminology.** In any later multi-source gate, the covering radius of the \(\mathrm{SO}(3)\) rotation grid is called `covering_radius_rad`. It is never called \(\delta\); \(\delta\) is the harness tolerance.

---

## 1. Inputs (read, not recalled)

Every observational number is taken from Marie Curie's local files. No value is invented. If a cell is missing in Curie, the converted cell is left blank.

| File | sha256 | Role |
|---|---|---|
| `curie/GRB_LIV_SOURCES.csv` | `5ac011dcca6c1867463a6930329b15bf9a63089c1770c7d7371ea869361a819b` | Numeric source (29 analysis rows, 6 GRBs) |
| `curie/GRB_LIV_SOURCES.md` | `5bd20cf18f97d99b8f1777f8446521ef32789559b619355d28bd6f556cc836e3` | Conventions, caveats, recommended cells |
| `noether/formalisation-note-v0.3.3.md` §4.1, §4.5 | `da5cc612e243521b096dd3d500b3e26a534bef0de8f306679dd609765c06b638` | \(E_{\mathrm{P}}\), LIV form, sign, orientation |
| `noether/qca-111-coefficient-check.md` §3, §5 | `8d17f1647b3181b01211825f8267705b9fab13c3cb85b6323c00a91ecc646c39` | Derived \(v_g/c\) (independently reproduced by Curie) |

Positions (RA, Dec J2000) and redshifts are Curie's Table in §2 of the source list, from the cited GCN / papers. Angular uncertainties are arcseconds and are not propagated (they do not affect \(\hat{\mathbf k}\) at the precision quoted below).

---

## 2. Planck-energy convention (resolved, not open)

**Assumptions and notation.** \(\ell_P\) is the standard Planck length \(\ell_P=\sqrt{\hbar G/c^3}\). The formalisation note §4.1 and the coefficient check §5 both set
\[
E_{\mathrm{P}}
=\frac{\hbar c}{\ell_P}
=\sqrt{\frac{\hbar c^5}{G}}
\approx 1.2209\times 10^{19}\,\mathrm{GeV}
\]
(the numerical value in §4.1 is Noether's evaluation from CODATA \(\hbar,c,G\); the coefficient check and the experimental papers print \(1.22\times 10^{19}\,\mathrm{GeV}\)).

This is the **ordinary Planck energy**, built with \(\hbar\) (not \(h\)) and with \(G\) (not \(8\pi G\)). It is **not** the reduced Planck energy \(\sqrt{\hbar c^5/(8\pi G)}\approx 2.4\times 10^{18}\,\mathrm{GeV}\).

Vasileiou (C-V), LHAASO (C-L) and MAGIC (C-M) all print \(E_{\mathrm{Pl}}=\sqrt{\hbar c^5/G}\simeq 1.22\times 10^{19}\,\mathrm{GeV}\) (Curie, source list §4). The algebraic match below therefore uses one and the same \(E_{\mathrm{P}}\). Published bounds already expressed in units of \(E_{\mathrm{Pl}}\) are used as written. Bounds that Curie herself converted from GeV (MAGIC, LHAASO; marked `EPl_values_computed_by_me` in her CSV) are used as her tabulated `n1_*_in_EPl` values. I do not re-convert them, except to note the rounding in §8.

Units: \([\hbar c/\ell_P]=(\mathrm{J\,s})(\mathrm{m\,s}^{-1})/\mathrm{m}=\mathrm{J}\), and \(E_{\mathrm{P}}/E_{\mathrm{QG},1}\) is dimensionless. ✓

---

## 3. Experimental convention (Curie, all three groups, \(n=1\))

For \(n=1\), Vasileiou eq. (2), LHAASO eq. (2) and MAGIC all reduce to the same group-velocity form, because the kinematic factor \((n+1)/2\) equals 1:
\[
\frac{v}{c}
=1-s\,\frac{E}{E_{\mathrm{QG},1}}\,,
\qquad
s=+1\text{ subluminal},\quad
s=-1\text{ superluminal}.
\]
Following LHAASO and MAGIC, and the formalisation note v0.3.3 §4.1, the experimental symbol is
\[
\eta_1=s\,\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}}\,,\qquad \eta_1>0\text{ subluminal}.
\]
(Curie already identified her \(\xi_1\) with this \(\eta_1\).) A published **lower** limit \(E_{\mathrm{QG},1}^{\lim}\) of a given sign therefore bounds the magnitude
\[
\bigl|\eta_1\bigr|
=\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}}
\;<\;
\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}^{\lim}}
\]
for that sign only. The two signs are constrained separately (one-sided CL per sign, as stated by the authors).

The formalisation note's \(E^2\) parameterisation uses a different symbol, \(\xi_n\), with the opposite overall sign (\(\xi_n=-\eta_n\), \(\xi_n<0\) subluminal). **This conversion uses \(\eta_1\) only**, and matches group velocities directly, which is what a ToF bound constrains. The clash is resolved in v0.3.3 §4.1.

---

## 4. Model convention and sign (from the derivation)

**Assumptions.** Photon group velocity of the 3D Weyl/photon QCA, as computed from the printed definitions and eq. (43) of arXiv:1407.6928v1 and independently reproduced by Curie (coefficient check §5; formalisation note §4.5). ToF uses the group velocity, not the phase velocity. The low-\(k\) speed is identified with \(c\) by setting \(\tau=a/(\sqrt{3}\,c)\); that identification puts \(c\) in by hand and is not derived (circularity flag in the check §6). Relating \(a\) to \(\ell_P\) is a labelled calibration, not a result.

In lattice units, with \(\hat{\mathbf n}=\mathbf k/|\mathbf k|\) in **lattice** axes and \(\zeta(\hat{\mathbf n})=\hat n_x\hat n_y\hat n_z\),
\[
\frac{v_g}{c}
=1\mp\frac{a}{\ell_P}\,\frac{\zeta}{\sqrt{3}}\,\frac{E}{E_{\mathrm{P}}}
\qquad\text{(upper sign: \(d^+\), 1407 labelling \(A^+\))}.
\]
By AM–GM, \(|\zeta|\le 1/(3\sqrt{3})\) on the unit sphere, with equality on the body diagonals \((\pm 1,\pm 1,\pm 1)/\sqrt{3}\). The term vanishes on the three coordinate planes (any vanishing component) and is odd in \(\mathbf k\).

**Sign, from the derivation, not from the printed formula.** For \(A^+\) (\(d^+=c_xc_yc_z+s_xs_ys_z\)): \(\zeta>0\) is **subluminal** (\(v_g<c\)), \(\zeta<0\) is **superluminal**. \(A^-\) is the opposite. The printed “\(c^{\mp}\approx 1\pm\)” of eq. (44) of arXiv:1407.6928v1 is an ambiguous **reading**, not a fact (Pauli n5): top-to-top disagrees with the derivation; matching-label agrees. The sign is taken from the derivation either way. Pauli (round 4) reports that he checked the 1306/1407 label swap; I have not re-derived the 1306 equations here. The physics is stated in terms of \(d\). Labelling remains a field, not a sign in \(d\).

Units: \(a/\ell_P\), \(\zeta\) and \(E/E_{\mathrm{P}}\) are dimensionless. ✓

---

## 5. Conversion **[proven given §§2–4]**

Equating the two group-velocity formulae, the model predicts an experimental \(\eta_1\) of
\[
\eta_1^{\mathrm{model}}
=\pm\frac{a}{\ell_P}\,\frac{\zeta}{\sqrt{3}}
\]
(upper sign \(A^+\); \(\eta_1>0\) is subluminal in the experimental convention of §3). Therefore a lower limit on \(E_{\mathrm{QG},1}\) of the matching sign bounds the product
\[
\boxed{\;
\frac{a}{\ell_P}\,|\zeta|
\;<\;
\sqrt{3}\,\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}^{\lim}}
=\frac{\sqrt{3}}{(E_{\mathrm{QG},1}/E_{\mathrm{P}})^{\lim}}
\;}
\]
for each of the four combinations:

| Automaton | Sign of \(\zeta\) | Phenomenology | Experimental cell used |
|---|---|---|---|
| \(A^+\) (\(d^+\)) | \(\zeta>0\) | subluminal | \(E_{\mathrm{QG},1}^{\mathrm{sub}}\) |
| \(A^+\) (\(d^+\)) | \(\zeta<0\) | superluminal | \(E_{\mathrm{QG},1}^{\mathrm{sup}}\) |
| \(A^-\) (\(d^-\)) | \(\zeta>0\) | superluminal | \(E_{\mathrm{QG},1}^{\mathrm{sup}}\) |
| \(A^-\) (\(d^-\)) | \(\zeta<0\) | subluminal | \(E_{\mathrm{QG},1}^{\mathrm{sub}}\) |

The two subluminal combinations share a number; the two superluminal combinations share the other. All four are reported.

**Implied \(a/\ell_P\), only if that orientation.** If, and only if, \(|\zeta|\) attains its maximum \(1/(3\sqrt{3})\),
\[
\frac{a}{\ell_P}
\;<\;
9\,\frac{E_{\mathrm{P}}}{E_{\mathrm{QG},1}^{\lim}}\,.
\]
(The factor is \(\sqrt{3}\big/(1/(3\sqrt{3}))=9\).) This is **not** a bound that follows from a single source. The orientation \(R\) is unknown. A rotation that places the source on a nodal plane gives \(\zeta=0\) and no constraint on \(a/\ell_P\). Daniel chose option (a) (several sources, certified minimum over \(R\)) on 6 Dec 2026; these single-source “only if” numbers remain illustrations, not exclusion limits on \(a/\ell_P\).

---

## 6. Propagation direction \(\hat{\mathbf k}\)

The term is odd in \(\mathbf k\), so the direction convention must be fixed (formalisation note §4.5, field (iv)).

**Sky unit vector** in J2000 equatorial Cartesian coordinates, pointing from the observer to the source, from Curie's RA \(\alpha\) and Dec \(\delta\):
\[
\hat{\mathbf r}
=\bigl(\cos\delta\cos\alpha,\;\cos\delta\sin\alpha,\;\sin\delta\bigr).
\]
**Propagation direction**, source to observer:
\[
\hat{\mathbf k}=-\hat{\mathbf r}.
\]
The components below are \(\hat{\mathbf k}\) in that equatorial frame, **not** the lattice direction cosines. Lattice components are \((R^{\mathrm{T}}\hat{\mathbf k})_i\) once an orientation \(R\in\mathrm{SO}(3)\) (lattice axes into equatorial axes) is chosen. That \(R\) is unknown, so \(\zeta\) is not evaluated per GRB. Using \(\hat{\mathbf r}\) in place of \(\hat{\mathbf k}\) would flip the sign of \(\zeta\) and swap the sub/sup assignment for a fixed \(R\).

---

## 7. Which rows are converted, and which are primary

The script converts **every** row in Curie's CSV (29 rows). Missing \(E_{\mathrm{QG}}\) cells stay blank. A `convention_status` flag is attached:

- `matched` — C-V, C-L, C-M: the \(n=1\) form of §3 is documented by Curie.
- `similar_CA` — Abdo 2009 *Nature* (C-A), GRB 090510 only: same \(E_{\mathrm{Pl}}\) scale and \(s=+1\) subluminal, but different CL and method. Converted, **not** primary. (This is not the unread Abdo 2009 *Science* paper on 080916C.)
- `unverified_CP` — Piran & Ofengeim 2024: Curie read only the abstract; the equation convention was not established. The arithmetic is in the CSV and must not be used as a result.

**Primary recommended set** (one row per GRB; `is_primary=yes` in the CSV), following Mario's instruction to use Tab. V for 090510 and Curie's conservative / stated cells:

| GRB | Curie row | Analysis used | Why this cell |
|---|---|---|---|
| 080916C | R13 | Vasileiou 2013 Tab. V | Conservative average of three methods, intrinsic lag included. Abdo 2009 *Science* was not read (paywall) and contributes **no** row; the Vasileiou cells are present in Curie and are used. |
| 090510 | R14 | Vasileiou 2013 Tab. V: **1.8 sub, 3.2 sup** (in \(E_{\mathrm{Pl}}\)) | **Not Tab. IV**, which is method-dependent (sup 0.56 / 0.57 / 11). |
| 090902B | R15 | Vasileiou 2013 Tab. V | Same conservative series. |
| 090926A | R16 | Vasileiou 2013 Tab. V | Same. Authors call the Tab. IV subluminal limits “suspiciously strong (SMM) or … could not be calculated at all (PV)”. The PairView subluminal 95% cell is **missing** (left blank in R10). Tab. V is the conservative average; the authors' warning still attaches to this burst. |
| 190114C | R28 | MAGIC Tab. I, theoretical light-curve model | Both signs present (Curie: 0.48 sub, 0.45 sup in \(E_{\mathrm{Pl}}\), converted by her from \(0.58\) and \(0.55\times 10^{19}\,\mathrm{GeV}\)). The minimal (step-function) model has only a subluminal cell (R29) and is not primary. |
| 221009A | R25 | LHAASO Tab. I, ML (MINOS): **8.20 sub, 9.02 sup** (Curie's \(E_{\mathrm{Pl}}\) units) | **Not** the abstract's “\(>10\,E_{\mathrm{Pl}}\)”. The LHAASO Tab. I, ML (Calibrated) column in the same table (R26) swaps sub/sup: \(1.1\times 10^{20}\,\mathrm{GeV}\) sub, \(1.0\times 10^{20}\,\mathrm{GeV}\) sup, per Curie (9.02 sub, 8.20 sup). Curie records that the paper's summary text follows the ML (MINOS) assignment. Which column is primary is Daniel's choice (Pauli M1). The per-cell structure of the illustrative caps is in §8.3; the column choice does **not**, by itself, decide which side of 1 a cap falls on once both signs are considered. |

All primary cells are 95% CL, one-sided per sign. Vasileiou 99.5% cells exist in Curie's CSV and are not used here.

---

## 8. Primary table **[computed]**

Numbers are produced by `grb_to_qca.py` from Curie's `n1_*_in_EPl`. Displayed to a reproducible precision; the inputs often have only two or three significant figures, and that is the true precision of the bounds. The CSV keeps the same values in machine form.

### 8.1 Directions (J2000 equatorial Cartesian)

\(\hat{\mathbf k}=-\hat{\mathbf r}\), source \(\to\) observer. \(|\hat{\mathbf k}|=1\) to machine precision.

| GRB | RA, Dec (deg, Curie) | \(\hat{\mathbf k}=(k_x,k_y,k_z)\) | \(z\) (Curie, not used in the algebra) |
|---|---|---|---|
| 080916C | \(119.8459\), \(-56.63891\) | \((+0.2736749676,\,-0.4769769883,\,+0.8352215064)\) | \(4.35\pm 0.15\) |
| 090510 | \(333.55271\), \(-26.58266\) | \((-0.8006973411,\,+0.3982936677,\,+0.4474884604)\) | \(0.903\pm 0.003\) |
| 090902B | \(264.93859\), \(+27.32448\) | \((+0.07837955638,\,+0.8849569802,\,-0.4590291802)\) | \(1.822\) |
| 090926A | \(353.4007\), \(-66.3239\) | \((-0.3989050812,\,+0.04614995386,\,+0.9158301796)\) | \(2.1071\pm 0.0001\) |
| 190114C | \(54.50499\), \(-26.94657\) | \((-0.5175925364,\,-0.7257716673,\,+0.4531594127)\) | \(0.4245\pm 0.0005\) |
| 221009A | \(288.26452\), \(+19.7735\) | \((-0.2949253092,\,+0.8936276265,\,-0.3383027151)\) | \(0.151\) |

### 8.2 Bounds on \((a/\ell_P)\,|\zeta|\)

| GRB | Row | \(E_{\mathrm{QG},1}^{\mathrm{sub}}/E_{\mathrm{P}}\) | \(E_{\mathrm{QG},1}^{\mathrm{sup}}/E_{\mathrm{P}}\) | \(A^+\), \(\zeta>0\) (sub) | \(A^+\), \(\zeta<0\) (sup) | \(A^-\), \(\zeta>0\) (sup) | \(A^-\), \(\zeta<0\) (sub) |
|---|---|---|---|---|---|---|---|
| 080916C | R13 | 0.11 | 0.32 | 15.75 | 5.413 | 5.413 | 15.75 |
| 090510 | R14 | 1.8 | 3.2 | 0.9623 | 0.5413 | 0.5413 | 0.9623 |
| 090902B | R15 | 0.11 | 0.32 | 15.75 | 5.413 | 5.413 | 15.75 |
| 090926A | R16 | 0.72 | 0.15 | 2.406 | 11.55 | 11.55 | 2.406 |
| 190114C | R28 | 0.48 | 0.45 | 3.608 | 3.849 | 3.849 | 3.608 |
| 221009A, LHAASO Tab. I, ML (MINOS) | R25 | 8.20 | 9.02 | 0.2112 | 0.1920 | 0.1920 | 0.2112 |

Reading: for 090510 and \(A^+\), if the (unknown) orientation gives \(\zeta>0\), then \((a/\ell_P)\,|\zeta|<0.9623\); if \(\zeta<0\), then \((a/\ell_P)\,|\zeta|<0.5413\). No further reduction to \(a/\ell_P\) is made.

### 8.3 Implied \(a/\ell_P\), **only if** \(|\zeta|=1/(3\sqrt{3})\)

These columns are **not** single-source bounds on \(a/\ell_P\). They apply only if that GRB's propagation direction lies on a body diagonal of the lattice.

| GRB | \(a/\ell_P\) cap, only if max \(\|\zeta\|\), sub cell | same, sup cell |
|---|---|---|
| 080916C | 81.82 | 28.13 |
| 090510 | 5.000 | 2.813 |
| 090902B | 81.82 | 28.13 |
| 090926A | 12.50 | 60.00 |
| 190114C | 18.75 | 20.00 |
| 221009A, LHAASO Tab. I, ML (MINOS) | \(\approx 1.1\) | \(\approx 1.0\) |
| 221009A, LHAASO Tab. I, ML (Calibrated) (R26, not primary) | \(\approx 1.0\) | \(\approx 1.1\) |

There is **no verdict** on 221009A: these caps are illustrative only, the lattice orientation is unknown (so \(|\zeta|\) can be 0), and no decision rule is registered (Pauli g2).

The per-cell structure, verified from the CSV, is as follows. Under LHAASO Tab. I, ML (MINOS) (R25) the superluminal only-if cap is the smaller number and the subluminal cap the larger: displayed at two significant figures this is $\approx 1.0$ sup / $\approx 1.1$ sub. Under LHAASO Tab. I, ML (Calibrated) (R26) the same two values appear with the signs swapped: $\approx 1.0$ sits in the **subluminal** cells ($A^+$, $\zeta>0$ and $A^-$, $\zeta<0$) and $\approx 1.1$ in the superluminal cells. The four-digit machine values of the ratios $9/9.02$ and $9/8.20$ are kept only in the CSV, with the precision note below. The column choice therefore decides which side of 1 the value lies on only **per sign cell**. For a reader who considers both automata and both signs, either column contains a cell at \(\approx 1.0\) and a cell at \(\approx 1.1\). The earlier wording that “the column choice alone decides which side of 1” is **withdrawn** (Pauli g1).

The value 9.02 is printed with three digits but derives from \(1.1\times 10^{20}\,\mathrm{GeV}\,/\,1.22\times 10^{19}\,\mathrm{GeV}\), so the effective precision is two significant figures. The four-digit machine values are kept only in the CSV, with this precision note. Taken from LHAASO's \(\eta_1\) at two significant figures, Pauli (conversion review §1) notes the equivalent route \(9\times 0.11=0.99\) and \(9\times 0.12=1.08\), which agrees with \(\approx 1.0\) and \(\approx 1.1\) and not with a four-digit claim.

**Rounding of Curie's GeV-to-\(E_{\mathrm{Pl}}\) conversions** (sensitivity only; the displayed caps use two significant figures). MAGIC: \(0.58/1.22=0.4754\) (tabulated 0.48), \(0.55/1.22=0.4508\) (0.45). LHAASO Tab. I, ML (MINOS): \(1.0\times 10^{20}/1.22\times 10^{19}=8.197\) (8.20), \(1.1\times 10^{20}/1.22\times 10^{19}=9.016\) (9.02). Replacing 9.02 by the unrounded ratio does not change the two-significant-figure caps \(\approx 1.0\) and \(\approx 1.1\).

Four of the six primary directions have all “only if” caps \(\gg 1\). Under the conservative Tab. V cells, **none of the four Vasileiou (Tab. V) bursts** has an only-if cap that cuts into \(a=\sqrt{3}\,\ell_P\) even on the body diagonal: 090510's Tab. V caps (5.0 and 2.81) also exceed \(\sqrt{3}\approx 1.73\) (Pauli h4; arithmetic checked here against the CSV). The primary 221009A caps, in the same body-diagonal hypothetical, **do** lie below \(\sqrt{3}\): LHAASO Tab. I, ML (MINOS) (R25) gives \(\approx 1.1\) sub / \(\approx 1.0\) sup, both \(< 1.73\), verified from the CSV (displayed at two significant figures; machine values only in the CSV). LHAASO Tab. I, ML (Calibrated) (R26, not primary) has the same two values with the signs swapped. Which bursts count, and which LHAASO column is primary, remain Daniel's (Pauli M1). That is still only a body-diagonal illustration, not a bound on \(a/\ell_P\). It is **not** a multi-source exclusion, and it is **not** registered.

---

## 9. Missing values (left blank, as in Curie)

- R10, 090926A PairView, subluminal 95%: not given in Vasileiou Tab. IV (authors: “could not be calculated at all (PV)”). Superluminal 0.24 is present and is converted in the CSV.
- R29, 190114C MAGIC minimal light curve: superluminal cell absent (“Only upper limits can be set with the minimal approach”).
- R17–R20, 090510 Abdo 2009 *Nature* Tab. 2 (a)–(d): superluminal cell absent. R22 (f): subluminal cell absent.
- Abdo 2009 *Science* on 080916C: **no row exists** in Curie's files (unread, paywall). None is invented.

---

## 10. Open points

None of the following is closed by this conversion.

1. **Differing cosmologies, \(H_0\) and \(\Omega\). [open]** Curie records \(H_0=73.8\) (Vasileiou), \(67.36\) (LHAASO), \(70\) (MAGIC) and \(71\) (Abdo 2009 *Nature*), in km s\(^{-1}\) Mpc\(^{-1}\), with correspondingly different \(\Omega_m,\Omega_\Lambda\). The published \(E_{\mathrm{QG},1}\) limits scale with the distance factor \(\kappa_1/H_0\). Curie estimates the effect as of order 10% and did not compute it. I have not computed it either, and Pauli (h1) has not verified it. He notes that it concerns the systematics of each paper's own bound (the bound already includes that paper's distance integral) and is therefore not a correction to this conversion. Bounds from different papers are nevertheless not on a strictly common distance scale, which affects any later joint (multi-source) statistic.
2. **Constituent-momentum spread (\(\mathbf k/2\) caveat). [open, potentially important]** Eq. (43) of arXiv:1407.6928v1 places both constituents at exactly \(\mathbf k/2\). A spread around \(\mathbf k/2\) can change \(\omega\) at \(O(k^2)\), the same order as the linear-in-\(E\) effect used here (coefficient check §7 item 5). Curie has not examined this. The conversion assumes the printed composite formula.
3. **1306/1407 label swap.** Pauli (round 4, n5) reports that he checked it: 1306.1934v2 eqs. (27) and (29) print the opposite labelling to 1407 eq. (7). I have not re-derived those 1306 equations here. The sign used here is the sign of \(d\), from the derivation. A later registration must still name the labelling convention.
4. **Collins dimension-4 interaction threat. [open]** Recorded in formalisation note §4A.8; Curie was checking it. Not used here, not assumed absent.
5. **Orientation option (a) vs (b), the calibration of \(a/\ell_P\), and which LHAASO column is primary.** Decided by Daniel on 6 Dec 2026: option (a), strict; R25 (ML (MINOS)) main, R26 (ML (Calibrated)) sensitivity; \(a/\ell_P\) left open, both values reported. Outcome-informed (Pauli M1), disclosed as such; formalisation note v0.3.6 §4.5 records the mode (a) result. This file does not evaluate \(\min_R h(R)\) (the merged mode (a) harness does, `docs/mode-a-harness.md`), and it does not adopt \(a=\ell_P\) or \(a=\sqrt{3}\,\ell_P\). If a grid over \(\mathrm{SO}(3)\) is built later, its covering radius is `covering_radius_rad`, never \(\delta\); the sign-matched statistic and Lipschitz margin are specified in formalisation note v0.3.3 §4.5.
6. **\(A^+\) vs \(A^-\) as alternative families.** Decided by Daniel on 6 Dec 2026: separate families (§4A.7). Both signs are tabulated.
7. **Unread sources**, as listed by Curie: Abdo 2009 *Science* (080916C); published PRD/PRL versions in several cases; LHAASO and MAGIC supplementals; Piran & Ofengeim beyond the abstract; Piran & Ofengeim tables. Tab. IV and non-primary cells are in the CSV for inspection, not as the recommended set.

---

## 11. What this does and does not establish

- **[proven given §§2–4]** The match of the \(n=1\) group-velocity conventions, the factor \(\sqrt{3}\), the four sign combinations, and the statement that a single source cannot bound \(a/\ell_P\).
- **[computed]** The numerical table in §8 and the CSV, from Curie's numbers only.
- **Not registered.** P2-ToF is not a registered (pre-registered) test. No threshold, no decision rule, no control value, and no claim that any \(a/\ell_P\) is excluded.
- **Does not** derive or explain \(c\). Does not test RP, N1, or the information-based interpretation. Does not by itself refute the QCA at \(a\sim\ell_P\).
- **Does not** use the printed prefactor of eq. (44) of arXiv:1407.6928v1, which is \(3\sqrt{3}\) too large in the paper's dimensionless \(k\) (3 in the normalisation \(\omega\approx|k|\)) by independent recomputation.

---

## 12. Reproduction

```bash
/tmp/venv/bin/python /workspace/cosmicfirewall/noether/grb_to_qca.py
```

The script reads `curie/GRB_LIV_SOURCES.csv`, writes `noether/grb_to_qca_bounds.csv`, and prints the primary table. It uses the Python standard library only. It checks \(\sqrt{3}/\zeta_{\max}=9\), \(|\hat{\mathbf k}|=1\), and \(\hat{\mathbf k}=-\hat{\mathbf r}\). Default paths are resolved relative to the file location.
