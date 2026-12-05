# O3 harness (`routeb/`): rule-independent groundwork

Status: the current tests are a consistency check of the harness: they compare the simulation with its own analytic formula. They do not test the model, and no species rule or physical prediction has been filled in.

Status: **code only, nothing run on any species.** Local, not pushed. Companion to
`docs/route-b-design.md` (O3 candidate) and Emmy Noether's formalisation note v0.2, §4A.

## What it does

`routeb/` extracts the low-k dispersion of one translation-invariant lattice model and fixes,
**before any two-species run**, the method and the tolerance δ.

1. **Dispersion extraction** (`dispersion.py`). Input: a Bloch matrix function, either a Hermitian
   H(k) (energies = eigenvalues) or a one-step unitary U(k) = exp(-i ε) (quasi-energies ε, tick 1).
   The non-negative band connected to k = 0 is tracked by continuity (nearest candidate to a linear
   extrapolation), not by sorting. A lost branch raises an error. Samples are k = 2π n d / N along
   an axis, a face diagonal and a body diagonal, on a lattice of linear size N.
2. **Doubler exclusion.** Any window with k_max > π/2, or any sample with a folded component
   |k_i| > π/2, is refused. Modes near k_i = π are the naive-discretisation doublers; beyond π/2 the
   band turns back and the low-k expansion no longer describes it.
3. **Low-k fit and ka → 0.** Least squares on E² = M² + v0² k² + b k⁴ over |k| ≤ k_max, per
   direction, and combined (M², v0² shared, one b per direction). v0 = √(coefficient of k²) is the
   k → 0 limit of the effective speed. The leading correction order n is diagnosed by comparing
   n = 1…4 (smallest residual); the sign is the sign of b. If n ≠ 2 the compare output warns.
4. **Tolerance δ** (`tolerance.py`), from calibration runs of **one** model only (so the runs cannot
   contain an O3 signal):

   ```
   u_window = max_f |v0(N_ref, f·k_max) − v0_ref| / v0_ref
   u_N      = max_N |v0(N, k_max)       − v0_ref| / v0_ref
   u_fp     = Σ_j |w_j|·(2 E_j ε_E + ε_E²) / (2 v0_ref²),  ε_E = 16·eps(float64)·max(1, E_max)
   δ        = ceil to 3 significant digits of  2 · sqrt(u_window² + u_N² + u_fp²)
   ```
   `w_j` are the fixed weights of the linear estimator (a pseudo-inverse row), so `u_fp` is a
   deterministic worst-case rounding bound, with no random numbers. The coverage factor 2 and the
   constant 16 are **conventions**, written into the record; Daniel and Edsger may change them
   before the record is locked, not after. A control run with two identical species is not used:
   in a deterministic simulation it gives δ = 0 (accepted by Emmy).
5. **Pre-registration** (`prereg.py`). `calibrate` writes `o3_record.json` (fit window, directions,
   N values, extrapolation method, δ and its formula, harness source digest) and `o3_record.sha256`
   (sha256sum format). `compare` **refuses** (exit 2) unless the record exists, the lock exists, the
   hash matches, the record is schema-valid, single-species and `calibration_only`, the harness
   source digest is unchanged, the prediction block below is filled in, and the two hypotheses are
   separated (section "Separating power"). Records are never overwritten.

CLI: `python -m routeb calibrate|verify|compare` (see `--help`). `compare` reports the statistic
`|v0_a − r·v0_b| / (0.5 (v0_a + r·v0_b))` against δ, with r the pre-registered ratio.

## N3: the analytic prediction is pre-registered in the record

The record has a required block `preregistered_prediction` with the keys `model_family`, `rule_id`,
`predicted_v0_ratio` (v0_a / v0_b, dimensionless, derived analytically from the rule before the run)
and, from patch 0022, the competing hypothesis `alternative_rule_id` and `alternative_v0_ratio`
(same definition). In this patch series all five are **null by default**. A record with nulls is valid
and lockable, but `compare` raises `PredictionNotRegistered` and exits 2. The values are read from the
locked record only; there is no command-line or function override. No rule and no prediction are filled
in. (The tests use dummy labels such as `CODE-CHECK-NOT-A-RULE`.) Because the block is inside the hash,
it has to be written before the lock, i.e. before the first real run. A record written by 0021 (three
prediction keys, no `separation_factor`) is rejected as `RecordOutdated` ("record predates the separating-power guard and must be recalibrated"), exit 2. The check runs before the source-digest comparison.

## Separating power (0022)

A tolerance that is wider than the gap between two hypotheses cannot tell them apart: the measurement
would "confirm" whichever one is closer to the data, and a pass would be empty. `compare` therefore
checks, after the lock, digest and null checks and before extracting anything:

1. `rule_id != alternative_rule_id`, else `HypothesesIdentical`.
2. `separation = |predicted_v0_ratio - alternative_v0_ratio| > separation_factor * delta`, with the
   **locked** delta. Equality refuses: only a *strictly* larger separation proceeds. Otherwise
   `HypothesesNotResolvable` ("hypotheses not resolvable at this delta").

Both are refusals (exit 2). `separation_factor` is a recorded convention (`delta.separation_factor`,
default 2, CLI `--separation-factor` at calibration time), changeable only before locking. Values below 1
are refused because they would switch the guard off. The factor does not enter delta itself. The guard is
absolute in the ratio, as specified; it is a first-order match to the relative statistic when the ratios
are near 1.

Motivation, not a result: in a Dirac-QCA family Marie Curie derived v0^2 = theta*cot(theta) with
m = sin(theta), hence v0 ~ 1 - m^2/6 for small m (I did not re-derive or check this here). A tolerance
well above m^2/6 would then pass a "shared v0" claim although the species have different v0: a false
pass. The guard makes such a comparison impossible to run by accident. It says nothing about whether any
rule is right, and it fills in no prediction.

## N2: lattice units only (binding, tested)

All code works in dimensionless lattice units (a = 1, action unit = 1, tick = 1); v0 is in units of
a per tick. The core modules contain no SI constant and no speed, no scipy/astropy/pint import and
no import of `routea` (and so no `routea.bounds`). Inputs are validated as plain finite numbers
(`plain_float`, numeric square Bloch matrices). `tests/test_routeb_units.py` scans the core sources
(AST + regex) and fails on SI constant values (speed of light, ħ, h, G, k_B, e, Planck units, …),
on any bare numeric literal whose absolute value lies in the inclusive window [2.5×10^8, 3.5×10^8]
(the c-magnitude range: 3e8, 2.998e8, 299792458, …), on banned names (`c`, `c0`, `h`, `hbar`, `G`,
`kB`, …, `*planck*`, `*speed_of_light*`), on banned imports, and on dynamic imports
(`__import__(...)`, `importlib.import_module(...)`) whose module name is a string constant with a
banned part. The scanner is tested on synthetic violations of each of these. **The scan is
heuristic:** it does not catch a computed value (`2.99792458 * 10**8`), an f-string, or an import
whose name is in a variable or is concatenated at run time.
Any conversion to SI is isolated in `routeb/si_calibration.py` ("CALIBRATION, not a result":
needs externally supplied a [m] and tau [s]; any c that appears is put in by that step). The core
never imports it; a test checks the sources and a fresh interpreter's `sys.modules`.

## What the fixtures are

`routeb/fixtures.py` has analytic code checks (naive lattice Dirac 3D/2D, 1D toy, a unitary version
exp(-i dt H)). Their v0 is known exactly. Recovering it verifies the code. They are **not species,
not physics results**, and nothing was calibrated on a real species.

Example (code check only): `fixture:dirac_3d:J=1,M=0.3`, defaults k_max = 0.8, windows ×(0.5, 0.75, 1),
N = 128/192/256: `u_window` = 1.97e-3, `u_N` = 1.39e-4, `u_fp` = 3.0e-14, **δ = 0.00395**; recovered
v0 = 0.99789 (J = 1). δ is dominated by the window variation, i.e. by higher-order terms of the fixture.

## Limits and what stays open

- **Rule choice (C1/C2/C3) is Daniel's.** No rule, no prediction, no species code in this patch.
- **C3 needs an update model** (how a species with per-hop cost n_s moves; no H_s or U_s or
  scheduler is specified). The harness cannot test C3 until that exists.
- δ is relative and is calibrated on one model; it is assumed to carry over to species with a
  similar dispersion. Check this with a second calibration if the species differ strongly.
- The record cannot prove nobody edited it before locking; commit record and lock before the first
  real run. The digest also ties the record to the exact harness sources: any code change means a
  new calibration.
- Model-specific parts (interacting species, phase 2, g(θ) for C1) are out of scope.
