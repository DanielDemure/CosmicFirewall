# O3 harness (`routeb/`): rule-independent groundwork

Status: **code only, nothing run on any species.** The current tests are a consistency check of the harness: they compare the simulation with its own analytic formula. They do not test the model, and no species rule or physical prediction has been filled in. Companion to `docs/route-b-design.md` (O3 candidate) and Emmy Noether's formalisation note v0.2, §4A.

These tests are a consistency check of the harness: for a lattice model given by its Bloch matrix, they check that the numerically extracted low-momentum speed v0 matches a pre-registered analytic ratio within a calibrated numerical tolerance. This is software verification, not an observation: it does not test wavepacket propagation, the maximum group velocity, light-cone bounds or interacting species, and says nothing about whether nature realises the model.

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
   in a deterministic simulation it gives δ = 0 (accepted by Emmy). The δ above is the tolerance of
   **one** species. For a two-species ratio the record locks `delta.value = ceil_3sig(sqrt(2)·δ_raw)` of the
   calibration model, and `compare` checks that it accounts for both species ("δ for two species", below).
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
2. `separation = |alt - r| / (0.5 (alt + r)) > separation_factor * delta`, with r =
   `predicted_v0_ratio`, alt = `alternative_v0_ratio` and the **locked** delta. This is the statistic of
   the verdict, evaluated for data exactly at the alternative (v0_a / v0_b = alt, whatever v0_b is), so
   guard and verdict are in the same relative, dimensionless unit. Equality refuses: only a *strictly*
   larger separation proceeds. Otherwise `HypothesesNotResolvable` ("hypotheses not resolvable at this delta").

Both are refusals (exit 2). `separation_factor` is a recorded convention (`delta.separation_factor`,
default 2, CLI `--separation-factor` at calibration time), changeable only before locking. Values below 1
are refused because they would switch the guard off. The factor does not enter delta itself.

The guard uses the same statistic as the verdict, evaluated for data exactly at the alternative:
|alt - r| / (0.5 (alt + r)). It is relative and dimensionless, it is unchanged when the species labels are
swapped (r -> 1/r, alt -> 1/alt), and it is strict (equality refuses). `delta` is the tolerance locked in the
record; since 0023 it accounts for both species (section "δ for two species").

Why 0023 changed this: 0022/0022a compared the *absolute* difference |r - alt| with factor * delta, while delta
and the verdict statistic are *relative*. The two agree only near r = 1, and the old decision depended on the
species labels. Counterexample (ChatGPT, round 3): r = 10, alt = 10.05, delta = 0.01, factor 2: the absolute
guard passes (0.05 > 0.02), but data exactly at alt give 2 * 0.05 / 20.05 = 0.00499 < delta, so they also pass
r. The same guard refused well separated small ratios (0.004 vs 0.006). A record written by 0022/0022a (no
`delta.separation_statistic`, or locked text that differs from the code) is refused as `RecordOutdated`,
exit 2, and must be recalibrated.

Motivation, not a result: in a Dirac-QCA family Marie Curie derived v0^2 = theta*cot(theta) with
m = sin(theta), hence v0 ~ 1 - m^2/6 for small m (I did not re-derive or check this here). A tolerance
well above m^2/6 would then pass a "shared v0" claim although the species have different v0: a false
pass. The guard makes such a comparison impossible to run by accident. It says nothing about whether any
rule is right, and it fills in no prediction.

## δ for two species (0023, ADR-style)

**Context.** The verdict statistic |v0_a − r·v0_b| / (0.5 (v0_a + r·v0_b)) is a relative difference of two
extracted speeds, so its numerical uncertainty contains *both* species. Until 0022a δ came from one model and was
assumed to carry over. Edsger's check (round 3, §4) showed that this is not safe: for the 1D Dirac QCA, δ from
θ = 0.1 is 3.95e-6, while δ_raw of θ = 0.5 is about 9e-5 (its actual extraction deviation is 4.7e-5), and the *correct* ratio √(θ cot θ) then ended as
`exceeds_delta` (a correct derivation rejected).

**Options.** (a) a joint calibration on both species; rejected, because `write_record` deliberately takes exactly one
model, so that calibration runs cannot contain an O3 signal (Edsger's condition, still tested). (b) keep δ from
one model and assume the partner is equally noisy; rejected alone, because that assumption failed in the example.
(c) lock a ratio δ from one model *and* check the assumption for both species at compare time.

**Decision (c).** The record locks `delta.value = ceil_3sig(sqrt(2)·δ_raw)` of the calibration model (the partner is
assumed as noisy). `compare` then calibrates each species **on its own** (single-species runs, no v0 comparison,
so nothing depends on the O3 outcome) and refuses with `DeltaTooSmall` (exit 2, before any extraction for the verdict) unless
`value >= ceil_3sig(sqrt(δ_raw_a² + δ_raw_b²))` (quadrature: relative uncertainties of the two speeds add in
quadrature). Calibrating on the noisier of the two species always suffices; the refusal says so. Rule text and
formula are locked in `delta.ratio_delta_rule` and `delta.separation_rule`.

**Consequences.** (1) Locked δ is larger by up to sqrt(2) than the single-species δ (`delta.single_species_value`
keeps the old number); the separation guard therefore also uses a δ that accounts for both species. (2) A calibration on the
lighter species is refused at compare time instead of producing a false rejection. (3) `compare` does two more
calibrations (a few seconds). (4) Records of 0022/0022a lack `delta.ratio_delta_rule`: `RecordOutdated`, exit 2.
(5) Not addressed: systematic bias that the three δ components (window, N, floating point) do not see, and
anisotropic models with a shared v0 fit (open item, not addressed here).

## What v0 measures

`v0` is the **k -> 0 coefficient** of the fit E^2 = M^2 + v0^2 k^2 + b k^4 over |k| <= k_max (default 0.8):
a low-momentum speed, extrapolated with one k^4 term. It is not the maximum group velocity
`max_k |d omega / d k|` of a species, and the two differ in general: for the `dirac_3d` fixture the fitted v0 is
0.997888 for M = 0, 0.3 and 0.6 alike (the mass is absorbed by the intercept), while the maximum group velocity
along an axis is 1.0, 0.744 and 0.566 (`tests/test_routeb_observable.py`). A pass or fail of `compare` is
therefore a statement about the universality of the low-momentum v0, not about maximum group velocities.

Proposal, **not implemented**: a maximum-group-velocity observable needs a specification the harness does not
have (which direction or norm, the k range inside the doubler guard, how the maximum is located and what its
resolution error adds to delta, band and sign conventions for unitary models) and depends on Daniel's C1/C2
choice of rule. After that specification, add `extract_vmax(model, N, directions)` beside `extract`, with its
own delta components and an `observable` field in the record, so that a record states which of the two
quantities it locks. No species code is part of this change.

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
N = 128/192/256: `u_window` = 1.97e-3, `u_N` = 1.39e-4, `u_fp` = 3.0e-14, **δ = 0.00395** (single species; the record locks √2 times the raw value, 0.00559); recovered
v0 = 0.99789 (J = 1). δ is dominated by the window variation, i.e. by higher-order terms of the fixture.

## Limits and what stays open

- **Rule choice (C1/C2/C3) is Daniel's.** No rule, no prediction, no species code in this patch.
- **C3 needs an update model** (how a species with per-hop cost n_s moves; no H_s or U_s or
  scheduler is specified). The harness cannot test C3 until that exists.
- δ is relative. It is calibrated on one model and, from 0023, checked against both species at compare time
  (`DeltaTooSmall`, see "δ for two species").
- The record cannot prove nobody edited it before locking; commit record and lock before the first
  real run. The digest also ties the record to the exact harness sources: any code change means a
  new calibration.
- Model-specific parts (interacting species, phase 2, g(θ) for C1) are out of scope.
