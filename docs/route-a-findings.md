# Route A: what the sweep computes, and open points in the existing work

Status: review notes by Grace Hopper (SAIS One) for Daniel Demure's CosmicFirewall repo, base commit `9cb0ca3`.
Nothing here changes the physics of the repo. Where something is unclear it is flagged, not fixed.

## 1. What is computed (exactly)

Source: `formalization/python_toy_skeleton.py` (formulas, constants), `formalization/technical_note.md`
(derivation), `formalization/ops_per_bit.csv` and `ops_per_bit_plot.png` (outputs).

Notation: Emmy Noether's formalisation note v0.1, section 0.1. The reproduced `ops_per_bit.csv` keeps the legacy
column names (byte-identical header); the table maps them.

| Symbol (Emmy) | Meaning | Unit | Repo / CSV name | Formula (as coded) |
|---|---|---|---|---|
| `L` | characteristic radius of the region | m | `R`, CSV `R` | input |
| `E` | energy | J | `E`, CSV `E` | input |
| `nu_ML` | Margolus-Levitin bound on the op rate | op s^-1 | `u_max`, `nu_max`, CSV `ops` | `2*E/(pi*hbar)`, hbar = 1.054571817e-34 J s |
| `I_max` | Bekenstein capacity | bit (dimensionless count) | `N_max`, `I_max`, CSV `bits` | `(2*pi*L*E)/(hbar*c*ln2)`, c = 299792458 m/s |
| `nu_ML/I_max` | rate per bit | op s^-1 bit^-1 (= s^-1 under A4) | CSV `ops_per_bit` | `nu_ML/I_max`; closed form `c*ln2/(pi^2*L)` |
| `nu_B` | Bremermann/Lloyd rate | op s^-1 | `R_max` | not in the sweep (tests only) |
| `v` / `c` | model max speed / measured invariant speed | m s^-1 | `v_max` / `c` | not in the sweep |

A4 = "one operation updates one bit" (Emmy, section 0.2). Without A4, `I_max/nu_ML` is not a time.

Parameter grid (inferred from the CSV, exact): E in {1e-3, 1, 1e3, 1e6} J x R in {1e-6, 1e-4, 1e-2, 1, 10} m,
20 rows, energy-major order. The original generator script is not in the repo; the PNG metadata says it was made
with Matplotlib 3.9.2, figure 8x5 in at 200 dpi, log-log, circle markers, dashed grid (`which='both'`, alpha 0.5).
The guess reproduces the committed CSV **byte for byte** and the PNG **byte for byte** (sha256 in `tests/conftest.py`).
No randomness is involved, so there is no seed.

## 2. Claims and numbers the sweep produces (for independent recomputation)

1. CSV column `ops` (= `nu_ML`): 20 values, depends on E only: 4 distinct values
   (E=1e-3: 6.036760722267446e30 ... E=1e6: 6.036760722267446e39).
2. CSV column `bits` (= `I_max`): 20 values, `2*pi*R*E/(hbar*c*ln2)`, linear in R and in E (2.867e17 ... 2.867e33).
3. CSV column `ops_per_bit` (= `nu_ML/I_max`): 20 values, equal to `c*ln2/(pi^2*R)`, **independent of E**: exactly 5 distinct values
   (up to last-digit float noise): R=1e-6: 2.1054572054874e13, 1e-4: 2.1054572054874e11, 1e-2: 2.1054572054874e9,
   1: 2.1054572054874e7, 10: 2.1054572054874e6 (all op s^-1 bit^-1, i.e. s^-1 under A4).
4. The plot: 4 series (one per E) of `ops_per_bit` against R (= L), log-log, slope -1. The four series lie exactly on top of
   each other (claim 3).
5. Derived, not in the CSV: `ops_per_bit * L = c*ln2/pi^2 = 0.0702305 c` = 2.1054572e7 m/s, a fixed speed.

The extended output (`ops_per_bit_extended.csv`, separate from the byte-compatible CSV) adds the toy point
(E = 100 J, L = 1 m; not in the 20-row grid), the closed form `c*ln2/(pi^2*L)` and the relative deviation per point
(all <= 2.3e-16). `constants.csv` lists the constants with source; `metadata.json` records repo HEAD, tree hash and versions.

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
`T_proc = I_max/nu_ML = pi^2 L/(c ln2)` (under A4) and `T_cross = L/v`. `T_proc >= T_cross` is equivalent to
`v >= c*ln2/pi^2` (about 0.07 c). An infinite `v` satisfies it, so it cannot force finiteness. Status:
**open, not well-posed**. Pinned by `tests/test_consistency.py::test_TN04_*` (fails if the substitution stops giving the lower bound).

**F4. Technical note: "<~" and "up to prefactors".** (a) `nu_ML/I_max` (repo: `u_max/N_max`) is a ratio of two separate maxima, not an upper
bound on ops per bit; "<~" is unjustified as written. (b) The packing heuristic (spacing `R/N^(1/3)`) gives
`v = ops_per_bit * R/N^(1/3) = c*ln2/(pi^2 N^(1/3))`. On the CSV grid N^(1/3) is 6.6e5 to 1.4e11, so `v/c` is
1.1e-7 down to 4.9e-13, not "c up to O(1) prefactors" (`python -m routea regime`, advisory).

**F5. Units and assumption A4.** `nu_ML` is op s^-1, `I_max` is a bit count (dimensionless), so `nu_ML/I_max` is a rate
in op s^-1 bit^-1, not a dimensionless ratio. It equals s^-1 only under **A4** (one operation updates one bit; Emmy,
formalisation note section 0.2). A4 is not stated in the repo; it is a convention (Lloyd 2000), open as physics. The CSV
header has no units; units are given in the plot variant (`ops_per_bit_plot_units.png`) and in `ops_per_bit.units.json`,
not in the reproduced CSV.

**F6. Two meanings of E.** ML uses average energy above the ground state; Bekenstein uses total energy (incl. rest
mass). The technical note itself lists "consistent definitions of E" as open. The code uses one number for both.

**F7. Symbol R is overloaded in the repo** (radius `R`, but `R_ops` and `R_max` are rates in the framework document).
Resolved in the new code with Emmy's symbols (`L`, `nu`, `nu_ML`, `nu_B`; mapping table in section 1). The legacy CSV
column names are kept for byte-compatibility; legacy function names remain as aliases for parity tests.

**F8. Grid and defaults.** R is not evenly spaced in log10 (1e-6, 1e-4, 1e-2, 1, 10: steps of 2, 2, 2 and 1 decades);
reproduced literally. The skeleton's default point (R=1 m, E=100 J) is not in the
CSV. The CSV and PNG generator is not in the repo.

**F9. Constants.** c and h are exact SI defining constants (same in CODATA 2018 and 2022). The toy script's
`hbar = 1.054571817e-34` is **not** the exact value: it is a 10-significant-figure rounding of `h/(2 pi) =
1.0545718176461565e-34`; relative difference (repo - exact)/exact = -6.127e-10. It cancels in `nu_ML/I_max` and does not
affect the closed-form comparison, but it makes `nu_ML` and `I_max` individually differ at that level, and the
Bremermann factor with the repo hbar is 4(1+6.1e-10), not 4. The sweep keeps the script's value so that the CSV stays
byte-identical; `constants.csv` tabulates both values.

**F10. Validity regime (advisory, `routea/regime.py`).** All 20 grid points are far inside the usual regime of the
Bekenstein bound: `R/(hbar c/E) >= 3.2e16`, `R/(2GE/c^4) >= 6.0e31`, bits >= 2.9e17. The `bits` column is a bound,
not a count (non-integer floats).

**F11. Repository hygiene (not touched).** A nested duplicate directory `CosmicFirewall/` repeats most files; its
`technical_note.md` is corrupted (the `\f` of `\frac` became a form-feed, rendering "rac"), and it lacks the CSV/PNG.
`README.md` mentions `.github/ISSUE_TEMPLATE/` but the files are `.github/ISSUE_TEMPLATE.md` and
`PULL_REQUEST_TEMPLATE.md`. `requirements.txt` was unpinned (`matplotlib`). `references.bib` untouched.
