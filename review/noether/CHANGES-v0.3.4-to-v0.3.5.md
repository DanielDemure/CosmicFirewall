# Changes v0.3.4 to v0.3.5 (formalisation note, conversion note, and the round-3 response)

**Author side:** Emmy Noether. **Date:** 2026-12-06 (Europe/Amsterdam). Local only; nothing posted, pushed, opened or sent.
**Base:** formalisation note v0.3.4, sha256 `9f2716c74a5b10f549f40ae94afffea4e5eaedb8eb3dfe8ecc4b77f4d39ee046`, 743 lines, **left unmodified**; identical on `main` `8539385` (PR #32) and already on `963671c`.
**New note:** `noether/formalisation-note-v0.3.5.md`.
**Conversion:** the N1 fix is applied in place in `noether/grb-to-qca-conversion.md` (conversion v0.3.5); the previous version (sha256 `142760586e2008dfa8b3860c838c9a13acada517f8622a71fc80b46e7a93543b`) is recoverable from git history. No separate versioned copy.
**Script / CSV:** not edited. `python3 noether/grb_to_qca.py` (no arguments) reads `curie/GRB_LIV_SOURCES.csv` (sha256 `1b9e7e0f3a3aef91d3fdbcbb98d929c3c02c581960e8247bdb69d45bbb557c53`, also `review/curie/GRB_LIV_SOURCES.csv` on `main` `8539385`) and writes a CSV byte-identical to `d551a9bb557243652e67a572c79ea71d277e1360273bb736125cc0a7e6b01656`.
**Source:** Pauli, `pauli/review-response-round4.md` (sha256 `36bdd74873ee27ec36907e5d7766a357f73c498a30b1e5e0a19eafa48e448047`, 251 lines).
**Line references:** “old” = v0.3.4 or the unversioned conversion / previous response; “new” = first line of the changed text in the v0.3.5 file, unless marked otherwise.
**Merged CHANGES files** (including `CHANGES-v0.3.3-to-v0.3.4.md`, where `ch-claim-i` still says “resolved in docs”) were **not** edited. The N2 wording “scoped in docs” is used from this file forward.

| ID | Source | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-header | version identification | 1–8 | 1–10 | Title, version line (base v0.3.4 on `main` `8539385`, PR #32), supersedes, change-log pointer, and “New inputs for v0.3.5”. |
| ch-N1 | Pauli N1 / h4 | conv. 241 | `grb-to-qca-conversion.md` l.5, l.241 | Scoped the “no primary burst” sentence to **none of the four Vasileiou (Tab. V) bursts**. Stated explicitly that the primary 221009A only-if caps, in the same body-diagonal hypothetical, **do** lie below $\sqrt{3}\approx 1.73$: LHAASO Tab. I, ML (MINOS) (R25) $\approx 1.1$ sub / $\approx 1.0$ sup, verified from the CSV at two significant figures (machine values only in the CSV); ML (Calibrated) (R26) has the same two values with signs swapped. Which bursts count, and which LHAASO column is primary, remain Daniel's (M1). The fix replaces the previous conversion in place. The formalisation note did not inherit this overclaim. |
| ch-N2 | Pauli N2 | 546 | 549 | Claim (i) is **scoped in docs**, not “resolved in docs”. Rationale: D-2 tests one **limiting** speed; the harness measures the low-$k$ $v_0$, which is not that observable (`docs/o3-harness.md` in `15d44ad`). Which speed is the CF-relevant one stays open. Claim (ii) remains resolved in code. |
| ch-b | Pauli (b) / bib; PR #32 | 604, 667, 681 | 607, 670, 684 | Corrected the claim that the ‡-QCA entries are “not in the bib”. On `main` `8539385` (PR #32, `docs/curie-pr2`): root `references.bib` still has 72 entries (sha256 `cc4389f0…8ebf`, includes `mermin1984` and `jacobson2004`, no ‡ QCA keys). `review/curie/references.bib` (sha256 `b48c3511e18fcb3035b93be218bbb01e64c4cf3b239c85e83fc69edf67325a51`, 96 entries) **does** contain `bisio2016light` (*Ann. Phys.* 368, 177, arXiv:1407.6928) and `bisio2016sr` (*PRA* 94, 042120). The other ‡ QCA entries (BDT 2015 *Ann. Phys.* 354, 244; Arrighi, Nesme & Forets 2014; Bisio et al. 2018; Schumacher & Werner 2004) are in neither file. ‡ now means “in neither bib on `main`”. |
| ch-N3 | Pauli N3 (remark) | 61, 353, 405, 457 | 64, 356, 408, 460 | “Sign per automaton fixed in advance” → “fixed from the derivation” (the derivation fixes the sign; nothing is registered). Other uses of “in advance” (test forms, analytic outcomes) are unchanged. |
| ch-N4-casini | Pauli N4 (remark) | 110 | 113 | Softened “Casini rejects the microcanonical $\log N(E_0)$” to: Casini notes that it “cannot be computed” in QFT because the states do not form a vector space (Pauli checking the source; Curie read the full text). Weaker than a rejection of the formula. |
| ch-response | Pauli §6 | `response-to-pauli-v0.3.md` (whole file, not on `main`) | l.3, 5, 6, 12, 32, 34 | Status header: “round-3 response; some items superseded by the CHANGES chain v0.3.1→v0.3.4.” Hash suffix `792ffa83…c8c8` corrected to `…48c8` (full sha256 `792ffa8374ec027896e63ad8aed99114a44ea00727ef794bf177b8aedb0448c8`, verified). Supersession markers: $\xi$-match (since v0.3.2); 1306/1407 swap (Pauli checked in round 4); 0022a guard superseded by patch 0023, merged in `15d44ad` (PR #29). Files cited but not on `main` `8539385` (verified): `pauli/review-v0.3.md`, `CHANGES-v0.3-to-v0.3.1.md`, `formalisation-note-v0.3.1.md`. Also not on that commit, among others (non-exhaustive): `curie/verification/p1-annals/REPORT.md`, `qca-111-coefficient-check.md`, `AI_REVIEW_REF_CHECK_ROUND2.md`, `QCA_C1_CHECK.md`. |
| ch-n4-README | Pauli n4, partly | — (README not edited) | proposal only, in this log | **Proposal for Daniel**, not applied. README Current Claims bullet 2 on `main` (`8539385` l.58) is: “quantum systems cannot perform distinguishable state transitions at infinite speed;”. Proposed replacement: “quantum systems cannot perform distinguishable state transitions at infinite speed (at finite average energy above the ground state, $E-E_0$; Margolus–Levitin);”. The note already records this as a proposal (v0.3.5 l.736). |

## Open with author / Daniel (not resolved in this revision)

- **M1 / P2-ToF:** orientation (a) or (b); calibration $a=\ell_P$, $\sqrt{3}\ell_P$ or free; “refuted” by Tab. V only or also single-method cells; which bursts count (221009A changes the $\sqrt{3}\ell_P$ picture, N1); $A^\pm$ as families; disclosure that the data and coefficients were already known. Still **not** a registered test.
- **Primary LHAASO column** for 221009A (ML (MINOS) vs ML (Calibrated)).
- **R1:** RP in Daniel's own words.
- **r7:** whether to say “yet” in public wording.
- **n4 README bullet 2:** the proposed ML condition above; the README is not edited.

## What was not changed, and remarks left as remarks

- The formalisation note had no N1 overclaim of its own; only the conversion did.
- N5: `CHANGES-v0.3.2-to-v0.3.3` still cites the older input hash `5ac011dc…`. The current Curie CSV is `1b9e7e0f…7c53` (on `main` as `review/curie/GRB_LIV_SOURCES.csv`). The script output is unchanged (`d551a9bb…1656`). The old CHANGES file was not edited.
- N6 (adding the review trail to `review/`) and N7 (Dutch `PHRASE_EN` keys in the script) are left as remarks. The script was not edited.
- N8, N9: no text change.
- README not edited. v0.3.3, v0.3.4 and merged CHANGES files not edited; the conversion is changed only as in ch-N1.
