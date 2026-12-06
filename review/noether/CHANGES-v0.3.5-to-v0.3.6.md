# Changes v0.3.5 to v0.3.6 (formalisation note, conversion note, claim-register proposal)

**Author side:** Emmy Noether. **Date:** 2026-12-06 (Europe/Amsterdam). Local only; nothing posted, pushed, opened or sent.
**Base:** formalisation note v0.3.5, sha256 `7c526a1c4a521a28ba6f33327d5f6c325ffcba907dd7f6455036e571c207945d`, 746 lines, **left unmodified**; identical on `main` `9c1f495f`.
**New note:** `noether/formalisation-note-v0.3.6.md`.
**Conversion:** status lines updated in place in `noether/grb-to-qca-conversion.md` (conversion v0.3.6); no number, table or formula changed. The previous version is recoverable from git history.
**Script / CSV:** not edited. `grb_to_qca_bounds.csv` keeps sha256 `d551a9bb557243652e67a572c79ea71d277e1360273bb736125cc0a7e6b01656` (pinned by the mode (a) harness).
**New file:** `noether/claim-register-updates-2026-12-06.md`, proposed rows for Curie's `CLAIMS.csv` (not in this repository).
**Source:** Daniel's decisions of 6 Dec 2026, relayed by Mario in the CosmicFirewall room (summaries, not verbatim, except Q6 and README bullets 1–2). No new derivation in this revision.
**Line references:** "old" = v0.3.5; "new" = first line of the changed text in v0.3.6.

| ID | Decision | Old line(s) | New line | Change |
|---|---|---|---|---|
| ch-header | — | 1–6 | 1–15 | Title, version line (base v0.3.5 on `main` `9c1f495f`), supersedes, change-log pointer, "New inputs for v0.3.6"; v0.3.5 header kept for the record. |
| ch-P2 | all | after 67 | 78 | New §P.2: table of all decisions of 6 Dec 2026 (Q1–Q6, items 7–18, cards 1–2) with where each is applied and its status label; README bullets 1–2 verbatim; one paragraph on what changes physically (nothing in §§1–3 changes status). |
| ch-P-D2 | 7, 8 | 64, 67 | 72, 75 | Historical 5 Dec entries marked as decided on 6 Dec ($A^\pm$ separate families; rule C1). |
| ch-R1 | Q6 | 120, 344, 372, 382 | 164, 392, 420, 430 | RP: confirmed by Daniel in his own words; no longer only a team choice. N1 unchanged. |
| ch-6b | 10 | 114, 131, 207, 296 | 158, 175, 251, 344 | 6b: no for the core (A4 stays), yes in the speculative layer as author's intuition; consequences in §2.4 relabelled as describing the speculative reading only. |
| ch-TN06 | 12 | 189, 205, 659 | 233, 249, 717 | TN-06 closed as a historical artefact. |
| ch-AI08-F1 | 15, 13 | 264 | 308, 310 | AI-08 dropped as an argument, kept as historical citation marked CIRCULAR. New paragraph: F1 mixed (Bekenstein and ML motivation only; only the lattice model makes claims), with the Bekenstein-contains-$c$ flag. |
| ch-6a | 9 | 292 | 340 | 6a recorded as author's intuition (time emerges from lattice updates, update clock unobservable), with two remarks: order is kept at infinite speed (counterexample), and the condition is O2; circularity warning on counting updates as a speed. |
| ch-AI12 | 11 | 334 | 382 | AI-12: vacuum has no rest frame; consistent with RP; no mechanism. |
| ch-AI14-F3 | 14 | 368 | 416 | AI-14 stays an interpretation; congestion mechanism parked as an open research line (speculative). |
| ch-GRB | Q2, Q3, 8, cards 1–2 | 456, 481, 483, 513, 517 | 504–512, 537, 539, 569, 573 | Option (a) strict; source set (six `is_primary` bursts) and R26 sensitivity; both automata and both $a/\ell_P$ reported; M1 disclosure. Result quoted from `docs/mode-a-harness.md`: undecided everywhere; grid_min 0.94%/0.93% ($a=\ell_P$) and 1.63%/1.61% ($a=\sqrt3\,\ell_P$) of the threshold; binding source 090902B; certificate not informative at $n=128$; crossing at or above ≈106/≈108, indicative only, not a bound on $a$; $\ell_P$ circularity flag. R26 labelled as Grace Hopper's result, Edsger Dijkstra's verification pending. 221009A per-cell statement kept separate. No finer run is claimed. |
| ch-C1 | 7 | 568, 585, 621, 645, 651, 663 | 626, 643, 679, 703, 709, 721 | O3 rule C1; C2 analytic remark only, no C2 run; QCA version of C2 not needed; C1/O2 condition kept. |
| ch-Apm | 8 | 619 | 677 | $A^+$/$A^-$ separate families; both reported. |
| ch-s7 | all | 692–717 | 750–767 | §7 rewritten: decided lists (5 and 6 Dec) and the remaining open items (finer grid as a separate choice; O2; phase 2 under C1; reversal objection; remaining P2-ToF caveats; bibliography check). |
| ch-r7 | 16 | 744 | 794 | Constraint 4: "currently" instead of "yet" decided. |
| ch-bullets | 17, 18 | 736 | 786 | Wording requirement on README bullets 1–2 recorded as met by the agreed texts; README edit is Knuth's. |
| ch-conv | Q2, Q3, 8, card 2 | conv. 1, 4, 5, 145, 262, 263 | same | Status lines only: decisions recorded; numbers, tables and formulas unchanged. |

## Not changed

- README, `docs/`, `references.bib`, `CHANGELOG.md`: not edited in this commit (README bullets and status sentence are Knuth's; bibliography waits for Curie's check, Q4).
- v0.3.5 and earlier notes, merged CHANGES files, `grb_to_qca.py`, `grb_to_qca_bounds.csv`: not edited.
- The AI-review synthesis (`review/ai-reviews/`) is a historical input and is not edited; its §(f) choices are recorded as decided in the note only.
