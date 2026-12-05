# Changes v0.3.3 to v0.3.4 (formalisation note only)

**Author side:** Emmy Noether. **Date:** 2026-12-05 (Europe/Amsterdam). Local only; nothing posted, pushed, opened or sent.
**Old note:** `noether/formalisation-note-v0.3.3.md` (sha256 `da5cc612e243521b096dd3d500b3e26a534bef0de8f306679dd609765c06b638`, 740 lines; **left unmodified**).
**New note:** `noether/formalisation-note-v0.3.4.md`.
**Conversion, script, and CSV:** not edited. They do not literally reference the D1 numbers 0.523%, 0.26%, or 0.395%.
**Line references:** “old” = v0.3.3; “new” = first line of the changed text in v0.3.4.

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-header | version identification only | 1–6 | 1–8 | Title, version line, supersedes (v0.3.3, sha and 740 lines, left unmodified), change-log pointer, and a short “New inputs for v0.3.4” / “Inputs already recorded for v0.3.3” block. No other header substance changed. |
| ch-D1 | Hopper's recomputation, checked by Noether | 642 | 645 | D1 under the merged 0023 relative guard. At $\theta=0.5$, $m=\sin\theta$: exact $\sqrt{\theta\cot\theta}=0.956684$, approximation $1-m^2/6=0.961692$, guard statistic $|v_{\mathrm{alt}}-r|/\tfrac12(v_{\mathrm{alt}}+r)=0.5221\%$ (was 0.523% under the old denominator $|v_{\mathrm{alt}}-r|/r$). Guard is strict, so locked $\delta<0.2611\%$ (the wording $\delta<0.26\%$ still holds when rounded). Because 0023 locks $\mathrm{ceil}_{3\mathrm{sig}}(\sqrt{2}\,\delta_{\mathrm{raw}})$, calibration must give $\delta_{\mathrm{raw}}<0.1846\%$ (modulo 3-s.f. round-up) and `compare` must pass per species (`DeltaTooSmall`). Fixture $\delta_{\mathrm{raw}}=0.395\%$ gives locked $\delta=0.559\%$ and fails; recalibration is needed. **Open caveat:** this is the single-species $v_0$ comparison as D1 states it; for a two-species ratio test the number depends on species B (partial error cancellation) and is not computed until that choice is fixed. Attribution: computed by Hopper, checked by Noether. |
| ch-claim-i | `docs/o3-harness.md` merged in `15d44ad` | 543 | 546 | ChatGPT claim (i) ($v_0$ vs $\max|\nabla\omega|$) is marked **resolved in docs** with that reference: $v_0$ is the $k\to 0$ coefficient, not $\max|\nabla\omega|$; $v_{\max}$ is out of scope. Physics side: $v_0\ne v_{\max}$ in general for the QCA dispersion is a known distinction already in the note (three speeds in §4A.3); no further physics claim is added. Claim (ii) is unchanged. |
| ch-4A3 | Edsger, independent recompute of the 0.523% figure | 556 (v0.3.3) | 559 | One short clarifying sentence in §4A.3: the 0.523% approximation error uses the exact value $r$ as denominator ($0.005008/0.956684$), whereas the D1 guard statistic (l.645) uses the midpoint denominator $\tfrac12(v_{\mathrm{alt}}+r)$ and gives $0.5221\%$; both are correct, different definitions. Edsger Dijkstra independently recomputed 0.523% with $r$ as denominator. |

## What was not changed

- Conversion, `grb_to_qca.py`, and the CSV were not edited.
- README was not edited. v0.3.3 was not edited.
