# Changelog

All notable changes to this project are documented in this file.

The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
This project has no tags or GitHub releases; versions are the ones named in
the repository itself (`docs/wiki/Version-History.md`, `CITATION.cff`).
Commit links are given as short hashes of `DanielDemure/CosmicFirewall`.

What would qualify as v0.3 is described in
[docs/wiki/Roadmap.md](docs/wiki/Roadmap.md) ("v0.3 Target"); open work is
tracked in GitHub issues #3 to #12.

## [Unreleased]

### Added
- `review/noether/formalisation-note-v0.3.6.md` (v0.3.5 unchanged): Daniel's decisions of 2026-12-06 (Q1-Q6, 7-18, source set, a/l_P), recorded by Emmy Noether. The Q1 README status sentence is not yet applied (next round).
- `review/pauli/`: Pauli's four later reviews, unchanged (decision Q5).
- `modea`: `--source-set {both,main,r26}` and the R26 sensitivity run (Grace Hopper, `041e03a0`; harness digest `cd3e70df…04f6`), verified by Edsger Dijkstra.
- `modea/`: mode (a) GRB harness (nodal-plane pre-check, sign-matched statistic on an SO(3) grid with proven `covering_radius_rad`, Lipschitz-certified lower bound, disclosure block, CLI), tests, and `docs/mode-a-harness.md`. Result at n = 128: onbeslist for A+ and A-, both 221009A rows, a/l_P = 1 and sqrt(3). Code output, not a registration.
- `routeb` separating-power guard: the pre-registered prediction block gains the required competing hypothesis (`alternative_rule_id`, `alternative_v0_ratio`) and the record a `separation_factor` convention (default 2); `compare` refuses (exit 2) on null values, identical rule ids, or |predicted - alternative| <= separation_factor * delta (equality included); this absolute comparison is superseded by 0023 under Changed (relative verdict statistic). The record/lock/digest gate runs before the species spec is parsed. The N2 units scan also flags c-magnitude literals and dynamic imports (heuristic). Documented in `docs/o3-harness.md`; code-check tests only, no rule or prediction filled in.
- `routeb/`: rule-independent O3 harness (dispersion extraction, doubler exclusion, low-k fit, tolerance δ, pre-registration record with sha256 lock and a required analytic-prediction block, lattice-units-only guard), `docs/o3-harness.md`, tests. No species rule, no physics result.
- `docs/TERMINOLOGY.md`: symbol names from Emmy Noether's formalisation note v0.1 §0.1, with occurrences of the older repository names; linked from the README and the wiki index.
- Root `references.bib` replaced by Marie Curie's audited bibliography, then updated from her follow-up audit: 72 entries. `peres1978` was removed (the cited version could not be found; no `.tex` file cited it) and seven verified entries were added; `mermin1984` and `jacobson2004` (metadata checked against Crossref) were added for Emmy Noether's formalisation note v0.3. All other keys are unchanged.
- `paper/main.tex`: notation macros matching `docs/TERMINOLOGY.md`; section TODOs may mention the new symbol names. Still no paper content or claims.
- `CHANGELOG.md` (this file), issue #11.
- LaTeX skeleton for the paper-style draft in `paper/` (structure only, no content), issue #12.
- `archive/CosmicFirewall-old-copy/` with the files of the old duplicate folder that differed from the root, plus `ARCHIVE_NOTE.md`.

### Changed
- README claims list: bullet 1 (Bekenstein, motivation only; the bound contains $c$) and bullet 2 (Margolus-Levitin, time-independent Hamiltonian, $E-E_0$), Daniel's decisions 17 and 18; "currently does not claim" in README and wiki Home (decision 16).
- `docs/mode-a-harness.md`: source set and a/l_P recorded as decided (`is_primary` with R26 as sensitivity check; a/l_P open, both reported); the crossing at 105.95 / 107.63 is a lower end, never an upper one.
- `review/noether/grb-to-qca-conversion.md`: status lines only; numbers and CSV pin unchanged.
- `routeb` separating-power guard (0023): the guard compared an absolute difference of the ratios with `separation_factor * delta`, while delta and the verdict are relative. It now uses the verdict statistic for data exactly at the alternative, `|alt - r| / (0.5 (alt + r))`; the locked record gains `delta.separation_statistic` and a new `separation_rule` text. A record written by 0022/0022a is refused as `RecordOutdated`, exit 2. `separation_factor >= 1` (default 2) is unchanged. New tests include ChatGPT's and Edsger's round-3 counterexamples as negative controls. The locked delta now accounts for both species: the record locks `ceil_3sig(sqrt(2) * delta_raw)` of the calibration model, and `compare` refuses (`DeltaTooSmall`, exit 2) unless that is at least `ceil_3sig(sqrt(delta_raw_a^2 + delta_raw_b^2))` from single-species calibrations of both species (`write_record` still takes exactly one model). `docs/o3-harness.md` says what `v0` measures (the k -> 0 coefficient, not the maximum group velocity), records the delta decision ADR-style, and merges the two Status lines.
- `routeb` separating-power guard: the locked `delta.separation_rule` now says compare refuses unless the separation is strictly greater (`>`); a record written by 0021 is refused as `RecordOutdated` ("record predates the separating-power guard and must be recalibrated"), exit 2.
- `CITATION.cff`: version 0.2, date-released 2026-07-31.
- README, wiki pages and roadmap aligned (version, structure, issue numbers, terminology); `docs/index.html` text and image path updated.
- `.github/ISSUE_TEMPLATE.md` and `.github/PULL_REQUEST_TEMPLATE.md` now contain the real template text instead of "moved to .github" stubs.
- README now points to these two template files instead of the non-existent `.github/ISSUE_TEMPLATE/`.

### Removed
- Duplicate folder `CosmicFirewall/` (identical files removed; differing files archived, see above).
- Duplicate `hero_image.png`; the single remaining copy is `assets/hero_image.png`.

### Changed, merged on 2026-08-01 (PR #13, `9cb0ca3`)
Unknown whether this belongs to the v0.2 release: the repository has no tag
and the version pages give 2026-07-31 as the v0.2 date.
- README rewritten (epistemic status, claims and non-claims, research tracks).
- Added `assets/cosmic-firewall-hero.png` and the wiki baseline in `docs/wiki/`.
- Fixed LaTeX formatting in `formalization/technical_note.md`.

## [0.2] - 2026-07-31

Date is the baseline date stated in the framework document and in
`docs/wiki/Version-History.md`. The commit that added the document is
`3445fe0`, merged on 2026-08-01 via PR #2 (`838e7b8`).

### Added
- `docs/2026-07-31-cosmic-firewall-mathematical-framework.md`: mathematical and ontological framework baseline (`3445fe0`).
- Per the version history: `c` reframed as a finite synchronization factor; circular derivation claims explicitly rejected; the Ontological Singularity introduced as a formalization target; candidate falsifiability directions identified; the exact-value problem stated as open.
- Tracking: GitHub issues #3 to #12 (research and documentation tracks, see Roadmap) were opened on 2026-08-01, i.e. right after the baseline was merged; they are not part of the repository files.

## Between 0.1 and 0.2: repository improvements, 2025-11-18

These changes are not labelled with a version in the repository (the commit
message says "v2 improvements"); they are listed separately instead of being
assigned a version number.

### Added
- `CODE_OF_CONDUCT.md`, `.github/ISSUE_TEMPLATE.md` and `.github/PULL_REQUEST_TEMPLATE.md` (stubs, see above), `.gitignore`, `SOCIAL_BLURB.md`, `requirements.txt`, `docs/index.html` (`7866a43`, PR #1).
- `formalization/ops_per_bit.csv` and `formalization/ops_per_bit_plot.png` (toy output) (`7866a43`).
- A copy of the root files in the folder `CosmicFirewall/` (`7866a43`; removed in Unreleased).

### Changed
- `references.bib`: `doi` fields added to the entries (`7866a43`).
- `LICENSE`: wording changed, still CC BY 4.0 (`7866a43`).
- README one-line description edited twice and restored to its previous text (`1ebbe64`, `93c7381`).

## [0.1] - 2025-10-26

Date is the one written in `hypothesis.md`. The repository itself starts on
2025-11-18 (initial commit `4217511`), so the actual publication date of v0.1
is unknown.

### Added
- `hypothesis.md`: the initial structured hypothesis.
- `formalization/technical_note.md` and `formalization/python_toy_skeleton.py`: Route A toy derivation.
- `README.md`, `references.bib`, `CITATION.cff` (version 0.1.0), `CONTRIBUTING.md`, `REVIEW_GUIDELINES.md`, `LICENSE` (CC BY 4.0), issue and pull request templates, `hero_image.png` (uploaded in `aea676a`; `4217511` contains only a README).
