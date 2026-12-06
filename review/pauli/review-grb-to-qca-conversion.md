# Review of Noether, *GRB-to-QCA bound conversion* (final version)

**Reviewer:** Wolfgang Pauli (independent scientific reviewer; not a co-author)
**Date:** 2026-12-05, 23:40 CET (Europe/Amsterdam)
**Status:** local working file. Nothing posted, pushed or sent.

## 0. Inputs (final versions, per the coordinator's second correction of 23:12)

| File | sha256 | Expected |
|---|---|---|
| `noether/grb-to-qca-conversion.md` (279 lines) | `e47c79f3c2b62e6cb0d27420dc1053e133b2a3fd65515561f7dbd8c0ffe91302` | `e47c79f3…1302` ✓ |
| `noether/grb_to_qca.py` (355 lines) | `3cb16c60d9094b2ae5fc75e04fb09a83af35e3f795b4d8693afbec46c82402fd` | `3cb16c60…02fd` ✓ |
| `noether/grb_to_qca_bounds.csv` (30 lines) | `45b525d9683e3eb9021165ad213d0fc985cf66718d38c40bf414e9bcfe280dee` | `45b525d9…0dee` ✓ |

**Snapshot and comparison with the earlier review state:**
- Snapshot: `pauli/work/snap-grb-final/`.
- Diff against the version reviewed earlier this evening:
  - The code adds `LHAASO_TAB_I_LABELS`, which only relabels the R25/R26 `analysis`/`method` fields.
  - The CSV changes only in those label fields.
  - The doc changes in §8.3 and the 221009A discussion.
- **Numbers unchanged:** confirmed. All numeric CSV fields are identical.

**Reproduction.** I ran the script in a copy, with input Curie's `GRB_LIV_SOURCES.csv` as used by the script. The output is byte-identical to the delivered CSV (sha256 `45b525d9…0dee`).

**Primary sources I read myself:**
- LHAASO, arXiv:2402.06009v3 (= *PRL* 133, 071501), eq. (2) and Tab. I.
- Vasileiou et al., arXiv:1305.3463v1, eq. (2), Tab. IV and Tab. V.
- Bisio, D'Ariano & Perinotti, arXiv:1407.6928v1, eqs. (7), (43) and (44).

The *PRL* version of record of LHAASO is **not** checked.

## 1. Verification

**Labels.** LHAASO arXiv v3 Tab. I prints the column headers literally as "CCF", "ML (MINOS)" and "ML (Calibrated)" ✓. The new labels "LHAASO Tab. I, ML (MINOS)" and "LHAASO Tab. I, ML (Calibrated)" match. (Verified against arXiv v3; the *PRL* typesetting is not verified.)

**Tab. I values, read by me:**

| Column | $\eta_1$ LL (superluminal) | $\eta_1$ UL (subluminal) | $E_{\text{QG},1}$ sup / sub [$10^{20}$ GeV] |
|---|---|---|---|
| ML (MINOS) | $-0.11$ | $0.12$ | 1.1 / 1.0 |
| ML (Calibrated) | $-0.12$ | $0.11$ | 1.0 / 1.1 |
| CCF | $-0.18$ | $0.20$ | 0.7 / 0.6 |

- Curie's 8.20/9.02 (MINOS sub/sup) and 9.02/8.20 (Calibrated sub/sup) follow with $E_{\text{Pl}}=1.22\times10^{19}$ GeV ✓.
- $\eta_1=E_{\text{Pl}}/E_{\text{QG},1}$ is consistent with this $E_{\text{Pl}}$ at two significant figures ($1.22\times10^{19}/0.12=1.02\times10^{20}$) ✓.

**Sign convention.**
- Experiment: $v/c=1-s\,E/E_{\text{QG},1}$, with $s=+1$ subluminal (Vasileiou eq. 2). Equivalently, $\eta_1>0$ is subluminal (LHAASO eq. 2).
- Model, re-derived independently from 1407.6928 eqs. (7) and (43) (see `review-v0.3.1.md` §3): $v_g/c=1\mp(a/\ell_P)\,\zeta\,(E/E_P)/\sqrt3$. The upper sign is $d^+$ ("1407 $A^+$"), so $A^+$ with $\zeta>0$ is subluminal.
- The CSV columns follow this exactly:

| Automaton | $\zeta>0$ | $\zeta<0$ |
|---|---|---|
| $A^+$ | sub | sup |
| $A^-$ | sup | sub |

  ✓
- $\hat{\mathbf k}=-\hat{\mathbf r}$ (propagation from source to observer) is computed correctly. Because $\zeta$ is odd, this only flips signs, and it matters only for relative orientations, i.e. option (a).
- No unit or convention error found.

**Recomputed rows:**

| Row | Quantity | Recomputed | Matches |
|---|---|---|---|
| R14 090510 Tab. V | $\sqrt3/1.8$ | $0.9623$ | ✓ |
| | $\sqrt3/3.2$ | $0.5413$ | ✓ |
| | only-if caps $9/1.8$, $9/3.2$ | $5.000$, $2.813$ | ✓ |
| R25 | $\sqrt3/8.20$ | $0.2112$ | ✓ |
| | $\sqrt3/9.02$ | $0.1920$ | ✓ |
| | caps | $1.0976$, $0.9978$ | ✓ |
| R26 | | the same numbers with sub/sup swapped | ✓ |
| R13/R15, R16, R28 caps | | match $9/\text{bound}$ | ✓ |

The factor 9 is $\sqrt3\big/\bigl(1/(3\sqrt3)\bigr)$, with $\max|\zeta|=1/(3\sqrt3)$ by AM–GM ✓.

**The two candidate values for 221009A.**
- $9/9.02=0.998$ (ML (MINOS), superluminal cell) ✓.
- $9/8.20=1.098\approx1.10$ (ML (Calibrated), superluminal cell) ✓.
- Both are correctly derived from Curie's tabulated $E_{\text{Pl}}$ units.
- Taken directly from $\eta_1$, they are $9\times0.11=0.99$ and $9\times0.12=1.08$. The $\eta$ route and the $E_{\text{QG}}$ route agree only at two significant figures. This supports her two-significant-figure statement.

## 2. Is any exclusion reading left? (check 1)

**Largely removed:**
- §8.3 is headed "only if $|\zeta|=1/(3\sqrt3)$" and states "not single-source bounds on $a/\ell_P$".
- l.228 says "undecided, not a near-exclusion".
- l.267 says "Not registered … no claim that any $a/\ell_P$ is excluded".
- The CSV column names carry `only_if_max_zeta`.
- The v0.3.1 note does not mention 0.998 at all.

Residual issues follow.

## 3. Findings

**Critical:** none. **Major:** none.

### Minor

**g1. "The column choice alone decides which side of 1" is wrong as stated (l.230).**
- *What:* The value below 1 occurs in **both** columns, in opposite sign cells. Under ML (MINOS) the superluminal cap is 0.998 and the subluminal cap 1.098. Under ML (Calibrated) the **subluminal** cap is 0.998 and the superluminal cap 1.098. The CSV R26 shows exactly this: `0.9977827051` in the $A^+\zeta{>}0$ (sub) and $A^-\zeta{<}0$ (sub) columns.
- *Why:* The column choice decides which side of 1 the value lies on only **per sign cell**. For a reader who considers both automata and both signs, either column contains a sub-1 cell.
- *Change:* State the per-cell structure ("0.998 sup / 1.10 sub for ML (MINOS), reversed for ML (Calibrated)"). The 0.998/1.10 dichotomy as written is incomplete.

**g2. "Undecided under our own rule" uses decision-rule vocabulary that does not exist (l.228, l.230 against l.267).**
- *What:* l.267 says there is no registered threshold or decision rule. The note's proposed D2 rule (v0.3.1 l.476) is unlocked. "Undecided" is the vocabulary of the certified-bound procedure (found minimum $>1$, certified bound $\le1$). That procedure does not apply to a single-source, fixed-orientation hypothetical.
- *Why:* "Undecided" implies a test was run and came close. The accurate status is: no verdict, because no test is defined, and the orientation is unknown, so $|\zeta|$ can be 0.
- *Change:* Replace "undecided under our own rule" with a phrase that names the actual status, e.g. "no verdict: illustrative only, orientation unknown, no rule registered". The wording is hers to choose.

**g3. Precision: printing 0.9978 invites the reading she disclaims (table l.226; l.228; l.234).**
- *What:* The source precision is two significant figures (her own l.232), and the $\eta$ route gives 0.99 rather than 0.998. The four-digit "0.9978" and the "margin below 1 is 0.2%" sentence therefore give a precision the data do not have.
- *Change:* Report the 221009A caps as $\approx1.0$ and $\approx1.1$ (two significant figures) in the table and the text. Keep the four-digit values only in the CSV, with the precision note.
- *Context:* The comparison with the "order 10% $H_0/\Omega$ effect" is from Curie and is not verified by me (remark h1).

**g4. Cross-document convention clash.**
- The note v0.3.1 (§4.1) uses $\xi_n<0$ for subluminal. This doc uses $\xi_1>0$ for subluminal, in the experimental convention.
- The note still says "no comparison until conventions are matched", while this doc performs the matching, correctly.
- See `review-v0.3.1.md` n2. One symbol (e.g. LHAASO's $\eta_1$) should be used for the experimental convention in both documents before either goes public.

### Remarks

- **h1.** The "$H_0/\Omega$ effect of order 10%" (l.228) is cited as open (§10). I have not verified it. It concerns the systematics of LHAASO's own bound, since the bound already includes their distance integral. It is therefore not a correction to her conversion.
- **h2.** The CSV `curation_caveat` fields are in Dutch, and R26 has an empty caveat. For a public English repo, translate them and give R26 its own caveat (the column choice and its non-primary status).
- **h3.** The R25 caveat, "abstract says $E_{\text{QG},1}>10$ times $E_{\text{Pl}}$, which does not fit 8.2–9.0 $E_{\text{Pl}}$ in Tab. I", is correct. I verified it in arXiv v3 (abstract l.126 of my text extraction, and Tab. I). Using the Tab. I values rather than the abstract is the right choice.
- **h4.** l.236 says the four other primary directions do not cut into $a\sim\ell_P$ or $a=\sqrt3\ell_P$ even on the body diagonal ✓. Note that 090510's Tab. V caps (5.0 and 2.81) also exceed $\sqrt3=1.73$. So under Tab. V no burst cuts into $a=\sqrt3\ell_P$ even in the most favourable hypothetical. That is worth saying, because it is the strongest honest statement available.

## 4. Verdict

- The conversion is **correct**: units, the $n=1$ convention, the sign assignment per automaton, the factor $\sqrt3$ and the factor 9.
- It is **reproducible**: the script output is byte-identical to the delivered CSV.
- The exclusion reading is almost entirely removed.
- **Recommendation: minor revision** (g1–g4). Nothing in it claims an exclusion.
- Before public inclusion, fix g1 and g2 (wording) and g4 (consistency with the note). These are editorial fixes, not physics errors.

## 5. Decisions for Daniel

1. Which LHAASO column is primary. Curie's R25 = ML (MINOS) is currently primary; the choice should be made, and stated, without reference to the resulting cap (see `review-v0.3.1.md` M1).
2. Whether the conversion doc goes public together with v0.3.1.
