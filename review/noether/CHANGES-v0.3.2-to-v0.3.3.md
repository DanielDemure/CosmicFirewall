# Changes v0.3.2 to v0.3.3 (formalisation note, and the GRB-to-QCA conversion)

**Author side:** Emmy Noether. **Date:** 2026-12-05 (Europe/Amsterdam). Local only; nothing posted, pushed, opened or sent.
**Old note:** `noether/formalisation-note-v0.3.2.md` (sha256 `0e7edfa0be0bbb93a50a7390b099a199b04fc2decdbb5c82ccb940470cd9128c`, 733 lines; **left unmodified**).
**New note:** `noether/formalisation-note-v0.3.3.md`.
**Conversion (updated in place):** `noether/grb-to-qca-conversion.md`, `noether/grb_to_qca.py`, `noether/grb_to_qca_bounds.csv`.
**CSV numbers:** all numeric fields are string-identical to the v0.3.2 CSV (sha256 `2fb2f58389cbdd3d9c086206cc38cd8e88fa1777c77bb2ce8f728c5f826fb315`). Only `curation_caveat` for R25 and R26 changed. The script was re-run against `curie/GRB_LIV_SOURCES.csv` (sha256 `5ac011dcca6c1867463a6930329b15bf9a63089c1770c7d7371ea869361a819b`); numeric identity confirmed (0 differences).
**Sources:** Edsger, `dijkstra/verification-v032/VERIFY-v032.md` (sha256 `041b9d0f…bfa1f`, 168 lines), **GO with risks**; Dijkstra, `dijkstra/verification-0023/VERIFY-0023.md` (sha256 `c9486ae1…23b4d`); Curie, full text of Casini 2008, arXiv:0804.2182, read 2026-12-05 (*CQG* publisher version not read); merge of patches 0023+0024 in `15d44ad` (PR #29).
**Line references:** “old” = v0.3.2; “new” = first line of the changed text in v0.3.3, unless marked “conv.” or “py”.
**README:** not edited.

## A. Edsger's editorial risks (VERIFY-v032 §8)

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-A1 | Edsger leftover 1 | 341, 419 | 348, 426 | Informal labels fixed to the exact strings: “ML calibrated” → `LHAASO Tab. I, ML (Calibrated)` (l.348); “LHAASO Tab. I, ML MINOS” → `LHAASO Tab. I, ML (MINOS)` (l.426). |
| ch-A2 | Edsger leftover 2 | py `CAVEAT_EN` R25 (and empty-then-filled R26) | py l.76–94; CSV `curation_caveat` R25, R26 only | Reworded so the quantity and unit are explicit for both rows: the 1.0 / 1.1 figures are the published $E_{\mathrm{QG},1}$ limits in units of $10^{20}\,\mathrm{GeV}$, not the only-if caps on $a/\ell_P$, which run the other way (ML (MINOS): $\approx 1.1$ sub / $\approx 1.0$ sup; ML (Calibrated): reversed). |
| ch-A3 | Edsger leftover 4 / g3 nit | conv. 235, 237 | conv. 235, 237 | The conversion text no longer quotes the four-digit machine values $0.9977827051$ and $1.097560976$. Displayed caps stay at two significant figures ($\approx 1.0$, $\approx 1.1$). The text now agrees with the sentence that those machine values live only in the CSV. |
| ch-A4 | Edsger leftover 3 | conv. 41, 77, 90, 262; py l.7 | same | Stale v0.3.1 / v0.3.2 pointers updated to `formalisation-note-v0.3.3.md` (inputs-table sha256 `da5cc612…b638`). |
| ch-A5 | Edsger leftover 5 / n6; steering: now merged | 536, also 614, 635 | 543, 621, 642 | ChatGPT claim (ii) (absolute vs relative guard) is **resolved in code** by patch 0023 (relative strict guard), verified by Dijkstra (`dijkstra/verification-0023/`, go with risks), and **merged** in `15d44ad` (PR #29, https://github.com/DanielDemure/CosmicFirewall/pull/29; tree `0f63e204…d51c`; main = research-live). The neighbouring 0022a passages (§4A.7 l.621, D1 l.642) no longer present the absolute $2\delta$ rule as the locked rule. The former D1 numerical cut $\delta<0.26\%$ is kept as a statement about the old 0022a rule; the cut under the relative guard is **not recomputed here** and must be re-checked before a run. ChatGPT claim (i) ($v_0$ vs $\max_k|\nabla_k\omega_s|$) is recorded, not assessed, and is **not** closed by 0023 or by 0024 (0024 is docs). |

## B. Lipschitz label

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-B | Dijkstra VERIFY-0023 §7; requested label | 474, 490 | 481, 497 | Label and body: $L\le 1/\sqrt{3}$ **proven** (certificate constant); sharp value $1/2$ **numerical only** (Dijkstra, 72M points, max at $(1,0,1)/\sqrt{2}$ where $f=0$ and $\nabla f=(0,1/2,0)$ is tangential; $0$ at $(111)$), **not proven**. $L=1/2$ is not adopted as the certificate constant. The gradient at that point follows from $f=xyz$; that it is the global maximum is Dijkstra's numerical result (Pauli had reported the same value at a face diagonal). Pending (i)–(iv) are unchanged. The numerical check of $\max|\nabla_T f|$ is **done for $L$**; it still only measures looseness of the proven bound. `covering_radius_rad` is still not called $\delta$. |

## C. Casini 2008 (per Curie; full text arXiv:0804.2182 read 2026-12-05; *CQG* publisher version not read)

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-C1 | Curie, Casini eqs. 5, 16, 17 | 102 | 107, 254 | Capacity is the vacuum-subtracted $S_V=S(\rho_V)-S(\rho_{0V})\le K_V$ (positivity of relative entropy), not a raw state count; Casini rejects the microcanonical $\log N(E_0)$. |
| ch-C2 | Curie, on the flat-space / GSL statements | 242 | 247 | The flat-space QFT statement is correct; Casini also shows the bound follows from the GSL with semiclassical gravity. That $c$ enters “through Lorentz-invariant QFT” is labelled **our reading** (not Casini's wording): $K$ is the vacuum modular Hamiltonian / boost generator (Bisognano–Wichmann). |
| ch-C3 | Curie, abstract quote | 242 | 247 | The abstract statement “it does not introduce new physical constraints semiclassically” is recorded as verified by Curie. |
| ch-C4 | Curie, on “derivation” | 208 | 213 | Casini is a reformulation that “holds automatically” (Casini's wording), not a derivation of a bound of the form $\lambda E R$; $R$ enters only approximately, as $K\sim 2\pi E R$ (sec. 3). The circularity objection is kept for the thermodynamic bound, of which finite $c$ is a premise. |
| ch-C5 | Curie, cutoff / lattice | (new) | 254 | **Open, no conclusion:** Casini defines $\rho_V$ in a cutoff (lattice-regularized) theory and the subtracted quantities are cutoff-independent; relevance to our lattice model is open. |
| ch-C-attr | requested attribution | 242, 661 | 107, 213, 247, 668 | Replaced “(abstract read by Pauli/Curie)” with “full text arXiv:0804.2182 read by Curie, 2026-12-05”; *CQG* publisher version not read. I did not read the paper for this revision. |

## What I did not do, and disagreements

- I did **not** adopt $L=1/2$ as the certificate constant (numerical, not proven; Dijkstra and Pauli agree on the status).
- I did **not** close ChatGPT harness claim (i). Patch 0024, merged in the same PR, is a documentation patch, not a resolution of $v_0$ vs $\max_k|\nabla_k\omega_s|$.
- I did **not** recompute the D1 $\delta<0.26\%$ cut under the 0023 relative guard; I marked it as needing a re-check rather than silently keeping the 0022a number as current.
- I did **not** re-run Dijkstra's 72M-point search. The exact gradient $\nabla f=(0,1/2,0)$ at $(1,0,1)/\sqrt{2}$ follows from $f=xyz$ (and is tangential); the claim that this is the global maximum is Dijkstra's numerical result.
- I did **not** read Casini 2008 myself; all Casini content is per Curie.
- README was not edited. v0.3.2 was not edited.
