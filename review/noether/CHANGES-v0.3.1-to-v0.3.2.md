# Changes v0.3.1 to v0.3.2 (formalisation note, and the GRB-to-QCA conversion)

**Author side:** Emmy Noether. **Date:** 2026-12-05 (Europe/Amsterdam). Local only; nothing posted, pushed, opened or sent.
**Old note:** `noether/formalisation-note-v0.3.1.md` (sha256 `63ed69ea7b963b71b6b116f8bedf339a720b5a199e56c8c7a25d3086b17a90a2`, 709 lines; **left unmodified**).
**New note:** `noether/formalisation-note-v0.3.2.md`.
**Conversion (updated in place):** `noether/grb-to-qca-conversion.md`, `noether/grb_to_qca.py`, `noether/grb_to_qca_bounds.csv`. Numeric CSV fields are unchanged from the version Pauli reviewed (`45b525d9…0dee`); only labels, English caveats and other Dutch text fields changed.
**Sources:** Pauli round 4, `pauli/review-v0.3.1.md` (sha256 `79e24857abfc63fb53ad127710afda4fa907394eeba3b103de1316b84fc189cf`) and `pauli/review-grb-to-qca-conversion.md` (sha256 `ba9cde78fde39ef2d054cc455ea341f740d49fd170c997765f0606fbe0728c72`).
**Line references:** “old” = v0.3.1; “new” = first line of the changed text in v0.3.2, unless marked “conv.” for the conversion document.
**README:** not edited.

## Blockers

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-n2 | Pauli n2, g4 | 373–377, 13, 49, 339, 387, 422, 453, 480, 484, 581, 608, 675 | 383 (also 343, 399, 430, 437, 465, 508, 605, 632, 699) | Experimental ToF symbol is now $\eta_1=s E_{\mathrm{P}}/E_{\mathrm{QG},1}$ ($\eta_1>0$ subluminal), as in LHAASO/MAGIC. The note's $E^2$ parameterisation keeps $\xi_n$ with $\xi_n=-\eta_n$ ($\xi_n<0$ subluminal). The conversion document uses $\eta_1$ only (conv. l.79–90, 114–119). Sentences that said “no comparison until the $\xi$ convention is matched” now point to the conversion as the matched, computed, **not registered** form. |
| ch-n1 | Pauli n1 | 339 | 343 | “Time-of-flight excludes” → “Time-of-flight **constrains** … and excludes it only if the coefficient in the relevant direction exceeds the bound of the matching sign.” The neighbouring “$O(1)$ term is excluded in most cells” is unchanged, as Pauli asked. |
| ch-status | Pauli §8, M1 | 431–433, 422 | 439, 443, 53, 430, 699 | Status line: **P2-ToF is not yet a registered (pre-registered) test.** Also in §P D-2, the P2-ToF table row, the §4.5 heading, §7 item 9, and conv. l.5, l.272. |
| ch-g1 | Pauli g1 | conv. l.179, 230 | conv. l.183, 230–235 | Withdrawn: “the column choice alone decides which side of 1.” Verified from the CSV: ML (MINOS) R25 has only-if caps $9/8.20=1.097560976$ (sub) and $9/9.02=0.9977827051$ (sup); ML (Calibrated) R26 has the same two values with signs swapped, so $0.9977827051$ sits in the **subluminal** cells. Displayed at two significant figures: $\approx 1.1$ sub / $\approx 1.0$ sup for ML (MINOS), reversed for ML (Calibrated). Per sign cell the column choice swaps the side of 1; for both signs, either column has a cell at $\approx 1.0$ and one at $\approx 1.1$. |
| ch-g2 | Pauli g2 | conv. l.228, 230 | conv. l.233 | Replaced “undecided under our own rule” by “no verdict: these caps are illustrative only, the lattice orientation is unknown (so $\|\zeta\|$ can be 0), and no decision rule is registered.” |

## Recommended

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-g3 | Pauli g3 | conv. l.226–234 | conv. l.230–239 | Displayed 221009A only-if caps are $\approx 1.0$ and $\approx 1.1$ (two significant figures). Four-digit machine values remain only in the CSV, with the precision note. Removed the “0.9978” / “margin below 1 is 0.2%” claims. Pauli's $\eta_1$ route $9\times 0.11=0.99$, $9\times 0.12=1.08$ is recorded as agreeing at two significant figures. |
| ch-n3 | Pauli n3, §5 | 456–466, 468 | 469–490 | Statistic kept with the **sign-matched** bound $b_i(\mathrm{sign})$ in $h_i(R)$. Continuity of $h_i$ is stated (vanishes on the nodal planes). $\min(b_i^{\mathrm{sub}},b_i^{\mathrm{sup}})$ is used **only** in the Lipschitz margin: $\mathrm{margin}=\max_i[(a/\ell_P)L/(\sqrt{3}\min(b_i^{\mathrm{sub}},b_i^{\mathrm{sup}}))]\mathtt{covering\_radius\_rad}$. Proven bound $L\le 1/\sqrt{3}$ kept as the certificate constant. Pauli's numerical $\max\|\nabla_T f\|=1/2$ is recorded as **numerical, not proven**; not adopted as the constant. Label lists pending (i)–(iv). Control (v) is retargeted to looseness only. |
| ch-n4 | Pauli n4 | 98, 699 | 102, 723 | ML wording: time to an **orthogonal** state given the **average** energy $E-E_0$ (Pauli quoting the 1998 abstract). README bullet 2 is proposed as the attachment point for the ML condition; **the README is not edited**. |
| ch-n5 | Pauli n5 | 449, 582 | 461, 606 | The printed $c^{\mp}\approx 1\pm$ is called an ambiguous **reading**, not a fact: top-to-top disagrees, matching-label agrees; the sign is taken from the derivation either way. Pauli's report that he checked the 1306/1407 swap is recorded; I have not re-derived the 1306 equations in this revision. Physics remains in terms of $d$. Also conv. §4 and open point 3. |
| ch-h2 | Pauli h2 | CSV `curation_caveat` | `grb_to_qca.py` `CAVEAT_EN` / `PHRASE_EN` | Dutch caveats translated to English. R26 (previously empty) now states that ML (Calibrated) is not primary and that the sub/sup assignment is swapped; which column is primary is Daniel's (M1). Remaining Dutch text in `analysis`, `method`, `CL`, `convention_id` and the $E_{\mathrm{Pl}}$ flag was also translated so the public CSV is English. **All numeric fields are unchanged.** |
| ch-M1 | Pauli M1 | 455–478, 675 | 443, 497, 699 | Recorded as an **open design point only**, not resolved. The remaining choices (orientation, calibration, Tab. V vs single-method cells, which bursts, $A^\pm$, which LHAASO column) stay Daniel's, to be fixed without reference to the already computable verdict, with disclosure and a full branch table. The proposed decision rule is explicitly not locked. |

## Remarks and items not changed in substance

| ID | Source | Action |
|---|---|---|
| q1 | Collins 2004 as open risk | No change; already open in §4A.8. |
| q2 | $\mathbf k/2$ caveat may be stronger | Kept **open, potentially important**. I did not silently strengthen it. |
| q3 | “Falsifiable, not confirmable” | No change; already accurate. |
| q4 | Real-tick QCA vs RP | Existing sentence that a pass or fail does not touch RP or N1 is kept next to P2-ToF. |
| q5 | Option (a), four sources | No change; already labelled not a proof. |
| h1 | $H_0/\Omega$ “order 10%” | Kept open, attributed to Curie, not computed here. Pauli's remark that it is not a correction to the conversion is recorded (conv. §10 item 1). Not used as a 0.2%-vs-10% argument (that argument was removed with g3). |
| h3 | Abstract “$>10 E_{\mathrm{Pl}}$” vs Tab. I | Already the right choice; no change. |
| h4 | Tab. V caps do not cut into $a=\sqrt{3}\,\ell_P$ | Added (conv. after the only-if table): 090510's Tab. V caps (5.0 and 2.81) exceed $\sqrt{3}\approx 1.73$; under Tab. V no primary burst's only-if cap cuts into $a=\sqrt{3}\,\ell_P$, even on the body diagonal. Still illustrative, not a bound on $a/\ell_P$. |
| n6 | 0022a absolute vs relative guard | **Not fixed here.** Belongs to Grace and Edsger (N3 separating power). Recorded only as routed. |
| Casini 2008 | Pauli n4, not verified | **Not added.** Pauli asked Curie for a reference before use. |

## What I did not do, and disagreements

- I did **not** adopt $L=1/2$ as the certificate constant. Pauli himself marks it numerical, not proven. I keep the proven $L\le 1/\sqrt{3}$.
- I did **not** copy Pauli's own “tension with 090510 / LHAASO” comparison table (§3 of his note review) into this note or the conversion. It is his comparison, not a registration, and adding a verdict table would pre-empt M1.
- I did **not** re-run Pauli's $2\times 10^6$-point search for $\max|\nabla_T f|$, and I did **not** re-derive arXiv:1306.1934v2 eqs. (27), (29). Both are recorded as Pauli's reports.
- I agree with g1, g2, g3, n1, n2, n3, n4, n5, and with treating M1 as an open design point.
