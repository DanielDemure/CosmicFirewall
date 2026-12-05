# REPRODUCE.md: regenerate and verify the Route A CSV and plot

Single source of truth for the exact steps. Everything is local and deterministic (no randomness, no network use
after `pip install`). Verified with **Python 3.13.5** on Linux x86_64 and **matplotlib 3.9.2** (the version recorded
in the committed PNG).

## 1. Start from a clean clone

```bash
git clone https://github.com/DanielDemure/CosmicFirewall.git cf && cd cf
git checkout 9cb0ca3
git am /path/to/patches/*.patch        # Route A series; expected tree hash: see patches/REPORT.md
# (or, if you received the branch instead: git checkout route-a-reproducible)
```

## 2. Environment

```bash
python3 --version                      # expect 3.13.x (verified with 3.13.5)
python3 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -r requirements-dev.txt     # exact pins, includes requirements.txt
```

## 3. Run

```bash
make verify          # = pytest + reproduce + byte-level cmp (uses .venv; override with VENV=/path/to/venv)
# or step by step:
.venv/bin/python -m pytest -v                                         # expect: 50 passed
.venv/bin/python -m routea reproduce --outdir output --pdf --strict   # expect exit code 0
cmp output/ops_per_bit.csv formalization/ops_per_bit.csv             # expect no output
cmp output/ops_per_bit_plot.png formalization/ops_per_bit_plot.png   # expect no output (matplotlib 3.9.2)
```

CLI (`python -m routea --help`): `reproduce`, `sweep` (custom grids: `--E`, `--R`, `--E-logspace`, `--R-logspace`,
`--csv/--png/--pdf/--units`), `compare A.csv B.csv --rtol --atol`, `regime` (advisory diagnostics).

## 4. Expected results and tolerances

| Item | Expected |
|---|---|
| CSV rows / grid | 20 rows = 4 E (1e-3, 1, 1e3, 1e6 J) x 5 R (1e-6, 1e-4, 1e-2, 1, 10 m), energy-major |
| CSV vs original | **byte-identical**; tolerance used by the tests and `reproduce`: `rtol = 1e-12`, `atol = 0`; max abs error 0, max rel error 0 |
| CSV sha256 | `a7e46c25befbbf4d24e067d2f5c811bfc20447789a4feb863e19e067ebdc3ade` |
| PNG sha256 (matplotlib 3.9.2) | `64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4` (pixel- and byte-identical to the original). With another matplotlib version only the data-series hash test applies. |
| Closed form | `ops_per_bit = c*ln2/(pi^2*R)`, independent of E: exactly 5 distinct values (2.1054572054874e13 ... 2.1054572054874e6) |
| Determinism | two runs (other cwd, TZ, locale, `SOURCE_DATE_EPOCH`) give identical CSV, PNG and PDF |

Extra outputs of `reproduce`: `ops_per_bit_plot.pdf` (with `--pdf`), `ops_per_bit_plot_units.png` (axis labels with units) and
`ops_per_bit.units.json` (units sidecar). They are not part of the original files and have no reference to match.

## 5. Strings to copy verbatim

* CSV header (unchanged, no units): `E,R,ops,bits,ops_per_bit`
* Default plot (identical to the original): title `Toy model: ops/sec per bit vs region size R`, x label `R (m)`, y label `ops per bit per second`
* Units variant y label: `ops per bit per second [s$^{-1}$ per bit]` (mathtext; renders "ops per bit per second [s⁻¹ per bit]"); x label `R (m)`
* Units: `E` in J, `R` in m, `ops` in s^-1, `bits` dimensionless, `ops_per_bit` in s^-1 per bit (a rate, not a dimensionless ratio).
  This assumes one operation updates one bit. The symbol `R` is overloaded in the repo and will be renamed by Emmy; it is
  not renamed here.

## 6. What to recompute independently

See `docs/route-a-findings.md`, section 2 (claims 1-5) and section 3 (open points). Note on circularity: `c` enters via
the Bekenstein bound, so the ratio returns `c`; the sweep reproduces an identity, it does not test the hypothesis.
