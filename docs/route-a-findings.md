# Route A: what the sweep computes, and open points in the existing work

Status: review notes by Grace Hopper (SAIS One) for Daniel Demure's CosmicFirewall repo, base commit `9cb0ca3`.
Nothing here changes the physics of the repo. Where something is unclear it is flagged, not fixed.

## 1. What is computed (exactly)

Source: `formalization/python_toy_skeleton.py` (formulas, constants), `formalization/technical_note.md`
(derivation), `formalization/ops_per_bit.csv` and `ops_per_bit_plot.png` (outputs).

| Symbol | Formula (as coded) | Unit | Input/constant |
|---|---|---|---|
| `ops` | `2*E/(pi*hbar)` (Margolus-Levitin) | s^-1 | E in J; hbar = 1.054571817e-34 J s |
| `bits` | `(2*pi*R*E)/(hbar*c*ln2)` (Bekenstein, in bits) | 1 (dimensionless) | R in m, E in J; c = 299792458 m/s |
| `ops_per_bit` | `ops/bits` | s^-1 per bit (a rate) | closed form `c*ln2/(pi^2*R)` |

Parameter grid (inferred from the CSV, exact): E in {1e-3, 1, 1e3, 1e6} J x R in {1e-6, 1e-4, 1e-2, 1, 10} m,
20 rows, energy-major order. The original generator script is not in the repo; the PNG metadata says it was made
with Matplotlib 3.9.2, figure 8x5 in at 200 dpi, log-log, circle markers, dashed grid (`which='both'`, alpha 0.5).
The guess reproduces the committed CSV **byte for byte** and the PNG **byte for byte** (sha256 in `tests/conftest.py`).
No randomness is involved, so there is no seed.

## 2. Claims and numbers the sweep produces (for independent recomputation)

1. CSV column `ops`: 20 values, depends on E only: 4 distinct values
   (E=1e-3: 6.036760722267446e30 ... E=1e6: 6.036760722267446e39).
2. CSV column `bits`: 20 values, `2*pi*R*E/(hbar*c*ln2)`, linear in R and in E (2.867e17 ... 2.867e33).
3. CSV column `ops_per_bit`: 20 values, equal to `c*ln2/(pi^2*R)`, **independent of E**: exactly 5 distinct values
   (up to last-digit float noise): R=1e-6: 2.1054572054874e13, 1e-4: 2.1054572054874e11, 1e-2: 2.1054572054874e9,
   1: 2.1054572054874e7, 10: 2.1054572054874e6 (all s^-1 per bit).
4. The plot: 4 series (one per E) of `ops_per_bit` against R, log-log, slope -1. The four series lie exactly on top of
   each other (claim 3).
5. Derived, not in the CSV: `ops_per_bit * R = c*ln2/pi^2 = 0.0702305 c` = 2.1054572e7 m/s, a fixed speed.

The sweep makes **no** claim about the causal-coherence inequality of `docs/2026-07-31-...md` section 2 and does not
test the hypothesis. It reproduces an algebraic identity.

## 3. Findings and unclear assumptions

**F1. The E sweep carries no information.** The ratio is independent of E (ML is linear in E, Bekenstein is linear in
E). The plot shows 4 legend entries but one visible curve. Pinned by tests.

**F2. Circularity: c enters via the Bekenstein bound.** The ML bound has no c; the Bekenstein bound has `1/c`. The ratio
therefore returns `c` times `ln2/pi^2/R`; it cannot say why c is finite or what it is. The framework document
acknowledges this (section 5), but the technical note and plot do not. Test:
`test_changing_c_changes_the_ratio_proportionally`.

**F3. The inequality as written gives a lower bound (Emmy's finding, confirmed algebraically).**
`T_process = I_max/R_ops = pi^2 R/(c ln2)` and `T_cross = R/v_max`. `T_process >= T_cross` is equivalent to
`v_max >= c*ln2/pi^2` (about 0.07 c). An infinite `v_max` satisfies it, so it cannot force finiteness. Status:
**open, not well-posed**. Tested only as an algebraic identity (`test_process_time_over_cross_time_identity`).

**F4. Technical note: "<~" and "up to prefactors".** (a) `u_max/N_max` is a ratio of two separate maxima, not an upper
bound on ops per bit; "<~" is unjustified as written. (b) The packing heuristic (spacing `R/N^(1/3)`) gives
`v = ops_per_bit * R/N^(1/3) = c*ln2/(pi^2 N^(1/3))`. On the CSV grid N^(1/3) is 6.6e5 to 1.4e11, so `v/c` is
1.1e-7 down to 4.9e-13, not "c up to O(1) prefactors" (`python -m routea regime`, advisory).

**F5. Units and the "one op = one bit" assumption.** `ops` is s^-1, `bits` is dimensionless, so `ops_per_bit` is a rate
(s^-1 per bit), not a dimensionless ratio. It additionally assumes that one ML "operation" (an orthogonal state
transition of the whole system) updates exactly one bit. That assumption is not stated in the repo (Emmy). The CSV
header has no units; units are therefore given in the plot-axis variant and in a sidecar, not in the reproduced CSV.

**F6. Two meanings of E.** ML uses average energy above the ground state; Bekenstein uses total energy (incl. rest
mass). The technical note itself lists "consistent definitions of E" as open. The code uses one number for both.

**F7. Symbol R is overloaded.** `R` is a radius (m) in Bekenstein, but `R_ops` and `R_max` are rates in the framework
document (Bremermann). Emmy will rename; **not renamed in code**.

**F8. Grid and defaults.** R is not evenly spaced in log10 (1e-6, 1e-4, 1e-2, 1, 10: steps of 2, 2, 2 and 1 decades);
reproduced literally. The skeleton's default point (R=1 m, E=100 J) is not in the
CSV. The CSV and PNG generator is not in the repo.

**F9. Constants.** hbar = 1.054571817e-34 is the rounded CODATA 2018 value; `h/(2 pi)` with the exact SI-2019 h gives
1.0545718176461565e-34 (relative difference 6.1e-10, irrelevant at the tolerance used). Kept as in the skeleton.

**F10. Validity regime (advisory, `routea/regime.py`).** All 20 grid points are far inside the usual regime of the
Bekenstein bound: `R/(hbar c/E) >= 3.2e16`, `R/(2GE/c^4) >= 6.0e31`, bits >= 2.9e17. The `bits` column is a bound,
not a count (non-integer floats).

**F11. Repository hygiene (not touched).** A nested duplicate directory `CosmicFirewall/` repeats most files; its
`technical_note.md` is corrupted (the `\f` of `\frac` became a form-feed, rendering "rac"), and it lacks the CSV/PNG.
`README.md` mentions `.github/ISSUE_TEMPLATE/` but the files are `.github/ISSUE_TEMPLATE.md` and
`PULL_REQUEST_TEMPLATE.md`. `requirements.txt` was unpinned (`matplotlib`). `references.bib` untouched.
