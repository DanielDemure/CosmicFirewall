# Mode (a) GRB harness (`modea/`)

Status: **code output, not a registration.** The harness was built and run locally on the
primary GRB set; the result below is "onbeslist" (undecided) everywhere. Daniel decided
on 2026-12-06: the source set is the six `is_primary` bursts (Pauli M1), with the 221009A
Calibrated row (R26) as a sensitivity check; the lattice step a/l_P stays open and both
a = l_P and a = sqrt(3) l_P are reported. Both choices were made after the result was known
(see Disclosure).

Spec: `hopper/MODE-A-SPEC.md` (sha256 `d34fe08d…a641`, local). Physics: formalisation note
v0.3.5, §4.5 ("Certification of the option-(a) statistic", "Proposed Lipschitz certificate").
Inputs: `review/noether/grb-to-qca-conversion.md` and `review/noether/grb_to_qca_bounds.csv`.
Nothing in `modea/` re-derives the physics.

## What it tests

For the 3D Weyl QCA the leading group-velocity correction is linear in energy, odd and
direction-dependent, with the sign set by the automaton (A+ or A-):
f(n) = n_x n_y n_z of the propagation direction in lattice axes (note v0.3.5, §4.5).
The lattice orientation relative to the sky is unknown, so test (a) asks whether **any**
orientation R in SO(3) keeps every source within its time-of-flight bound.

Per source i and orientation R:

```
h_i(R) = (a/l_P) * |f(R^T k_i)| / (sqrt(3) * b_i)
```

where b_i is the bound with the **matching sign**: for A+, f > 0 uses the subluminal bound
and f < 0 the superluminal one; for A- it is the other way round. h_i is zero on the
nodal planes and continuous.

Decision quantity (spec point 3): min over R of max_i h_i(R).

## Method

1. **Nodal-plane pre-check** (`nodal.py`). With at least 4 sources, the harness first looks
   for one rotation that puts every source on a nodal plane (then the test cannot fail).
   Method, starts and tolerance are fixed in advance: Levenberg-Marquardt on
   r_i = f(R^T k_i), 64 starts, seed 20261206, `delta` = 1e-10 on max_i |f|.
   Outcome is "rotation found" (refuse) or "no rotation found". "No rotation found" is a
   numerical outcome, not a proof.
2. **Grid minimum** (`geometry.py`, `statistic.py`). max_i h_i(R) is evaluated on an SO(3)
   grid of size n. `covering_radius_rad` is proven in the SO(3) rotation-angle metric:
   4 asin(sqrt(3) / (2n)).
3. **Certified lower bound.**
   `lower bound = grid_min - margin`, with
   `margin = max_i[(a/l_P) * L / (sqrt(3) * min(b_i_sub, b_i_sup))] * covering_radius_rad`
   and L = 1/sqrt(3) (proven). min(b_sub, b_sup) appears **only** in the margin, never in
   the statistic: there it would inflate h and rule out too early.
4. **Verdict.** "valt af" (ruled out) only if the certified lower bound is strictly > 1;
   otherwise "onbeslist".

Terminology: `delta` is only ever a tolerance; `covering_radius_rad` is the grid covering
radius.

## Source sets and labels

- **Main**: rows flagged `is_primary = yes` in `grb_to_qca_bounds.csv`: 080916C (R13),
  090510 (R14), 090902B (R15), 090926A (R16), 190114C (R28), 221009A (R25,
  "LHAASO Tab. I, ML (MINOS)").
- **Sensitivity**: identical, with R25 replaced by R26, "LHAASO Tab. I, ML (Calibrated)".

The CSV is pinned by sha256 (`d551a9bb…1656`) and is read-only for the harness.

## Disclosure (printed in every report)

- The GRB data, the QCA coefficient and the convention match were known when these
  choices were made (Pauli M1). Verdicts are reported for all branches: both 221009A rows,
  both automata (A+, A-), and a/l_P = 1 and sqrt(3).
- The 221009A main row was chosen after both rows were known.
- The 221009A limits have 2 significant figures. MINOS gives sub 1.0976 (~1.1) and
  sup 0.9978 (~1.0) as only-if caps on a/l_P; Calibrated swaps them.
- At 2 significant figures the only-if cap ~1.0 of this one source is indistinguishable from 1; it is never
  presented as narrowly excluded or narrowly allowed.

## Run

```
python -m modea run --outdir DIR [--n-grid N]
```

Default n = 128. Writes `DIR/mode_a_result.json` and `DIR/mode_a_report.txt` and prints
the report. Local only.

## Result (n = 128, main and sensitivity rows)

Grid: 8,586,756 rotations, `covering_radius_rad` = 0.0270635, L = 0.57735.
Nodal check: no rotation found (best max|f| = 5.249e-02).

| Automaton | a | grid_min | margin | lower bound | verdict |
|---|---|---|---|---|---|
| A+ | l_P | 0.00943841 | 0.0813709 | -0.0719325 | onbeslist |
| A+ | sqrt(3) l_P | 0.0163478 | 0.140939 | -0.124591 | onbeslist |
| A- | l_P | 0.00929105 | 0.0813709 | -0.0720799 | onbeslist |
| A- | sqrt(3) l_P | 0.0160926 | 0.140939 | -0.124846 | onbeslist |

The numbers are the same for both 221009A rows: 221009A does not set the maximum at the
grid minimum.

The report (`mode_a_report.txt` at `bc9dfd20`) says, verbatim:

> At n=128 the Lipschitz certificate is not informative: the margin (0.0813709 at a = l_P, 0.140939 at a = sqrt(3) l_P) is much larger than grid_min, so there is no positive certified lower bound. At a = l_P, grid_min is 0.00943841 (A+) / 0.00929105 (A-), 0.94% / 0.93% of the decision threshold 1 (~1%). At a = sqrt(3) l_P, grid_min is 0.0163478 (A+) / 0.0160926 (A-), 1.63% / 1.61% (~2%). The verdict 'onbeslist' remains rigorously supported because the grid minimum is an upper bound on the true min_R h(R) and lies far below 1. No bound on a/l_P is claimed.

**How to read this** (documentation wording agreed in review, not report text). There are two separate statements; keep them apart:

1. **Strict test (a): not refuted.** The grid minimum (0.0094 at a = l_P; 0.0163 at
   a = sqrt(3) l_P) is an upper bound on the true minimum, so there is an orientation in
   which every primary source stays below ~1% (a = l_P) / ~2% (a = sqrt(3) l_P) of its
   bound. The certificate is inconclusive at n = 128 (margin 0.081 > grid minimum).
2. **221009A per-cell comparison (LHAASO Tab. I, ML (MINOS)): undecided at the edge**
   (cap ≈1.0, 2 significant figures). This concerns one source's cap, not the minimum over
   orientations, where 221009A is not binding.

**Open, indicative (not a bound on a).** grid_min scales linearly with a/l_P and would
reach 1 at a/l_P = 105.95 (A+) and 107.63 (A-) on this grid (report: "indicative only, not
a bound on a"). This is not certified (that needs a finer
grid), not a registered test, and a/l_P is deliberately left open (Daniel, 2026-12-06). Because
grid_min is an upper bound on the true minimum, the true crossing lies at or above these
values, never below; at n=128 there is no certified upper limit on it, so no a is excluded.
No bound on the lattice spacing is claimed.

At the grid minimum (a = l_P), 090902B binds for both automata. 190114C is 7.4% lower for
A+ and near-co-binding for A- (0.0717% lower). 221009A is not binding: 12.3% (A+) and
43.0% (A-) lower with the MINOS row, 20.3% and 48.2% lower with the Calibrated row.
The report prints this per branch ("binding source at argmin").

**Limits of the certificate.** At n = 128 the margin (0.081) is much larger than grid_min
(0.0094), so the lower bound is negative and the certificate cannot reach 1 at any a/l_P
with this grid; the report says so in its "Certificate" block. A positive lower bound would need a much finer grid (rough, untested
estimate by Edsger Dijkstra: n ≳ 1e3; not stated by the harness).

The nodal check's best max|f| (5.2e-2) and grid_min (0.009) are different quantities:
the first is unweighted (no bounds, no a/l_P) and asks only whether all sources can sit on
a nodal plane at once; grid_min is the weighted maximum of h_i, which need not occur at
the same rotation.

## Tests

60 mode (a) tests in `tests/test_modea_{geometry,statistic,nodal,harness,n128_pins}.py`
(284 in the full suite). They include Edsger Dijkstra's controls (3 random sources must refuse; 4 sources
planted on nodal planes and randomly rotated must be found), a known-minimum control just
below 1 that must not be ruled out, and a positive control that must be ruled out.
`tests/test_modea_n128_pins.py` pins the n = 128 values (rel 1e-12, abs 1e-15 on all
floats; verdicts compared exactly). It is marked `slow` (~16 s); skip it with
`pytest -m "not slow"`.

## Provenance and verification

- Commits on `feat/mode-a-harness`, base `fb92e2e9`: `b8ea71d5`, `27f01a05`, `1f0a8a66`,
  `18f72180`, plus follow-up `bc9dfd20` (pinned values, certificate note, binding
  source at argmin) (Grace Hopper).
- Harness source digest `ed90a43a…f5ee` at `bc9dfd20` (was `31ebbfc1…cfb8` at `18f72180`;
  covers `modea/*.py` only, not the tests).
- At `041e03a0` (R26 sensitivity, `--source-set {both,main,r26}`, Grace Hopper) the digest is
  `cd3e70df…04f6`; verified by Edsger Dijkstra (go), 296 tests passed.
- Verified by Edsger Dijkstra on the four commits up to `18f72180`: go with risks; grid_min
  and margin reproduced independently; mutation tests caught every planted fault.
  `bc9dfd20` is checked separately as a diff.

## Decided (2026-12-06, Daniel)

- Source set: the six `is_primary` bursts (Pauli M1). The 221009A Calibrated row (R26) is a
  sensitivity check; its run (`--source-set r26`, at `041e03a0`) is Grace Hopper's result,
  verified by Edsger Dijkstra (go).
- a/l_P: left open; both a = l_P and a = sqrt(3) l_P are reported. The model does not fix a.

## Open

- A finer grid (rough, untested estimate by Edsger Dijkstra: n ≳ 1e3) if a positive
  certified lower bound is wanted. Not started; a separate decision for Daniel.
