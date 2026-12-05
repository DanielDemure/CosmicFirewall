# REPRODUCE.md: regenerate and verify the Route A CSV and plot

Single source of truth for the exact steps. Everything is local and deterministic (no randomness, no network use
after `pip install`). Verified with **Python 3.13.5** on Linux x86_64 and **matplotlib 3.9.2** (the version recorded
in the committed PNG).

## 0. Provenance: reconstruction, not historical code

The script that originally produced `formalization/ops_per_bit.csv` and `ops_per_bit_plot.png` was not found
(searched 2026-12-05). The `routea/` package is a **reconstruction**: it copies the formulas, constants and
operation order of `formalization/python_toy_skeleton.py`. The CSV is byte-identical (sha256 `a7e46c25...3ade`) to
the output of the skeleton's own `margolus_levitin_ops` and `bekenstein_bits` over the 4 x 5 (E, R) grid, written
with Python's `csv` module. That shows the values follow from the skeleton; it does not show how they were
originally produced. The `v_max` formula of technical note item TN-06 remains an unresolved historical artefact.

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
.venv/bin/python -m pip install --upgrade pip==25.1.1   # version of the verified venv; do not float
.venv/bin/python -m pip install -r requirements-dev.txt     # exact pins, includes requirements.txt
.venv/bin/python -m pip --version                       # expect: pip 25.1.1
```

## 3. Run

```bash
make verify          # = pytest + reproduce --strict + cmp + PNG sha256 check (uses .venv; override with VENV=/path/to/venv)
# or step by step:
.venv/bin/python -m pytest -v                                         # expect: 72 passed
.venv/bin/python -m routea reproduce --outdir output --pdf --strict   # expect exit code 0 (CSV byte-identical AND PNG sha256 64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4)
cmp output/ops_per_bit.csv formalization/ops_per_bit.csv             # expect no output
cmp output/ops_per_bit_plot.png formalization/ops_per_bit_plot.png   # expect no output (matplotlib 3.9.2)
(cd output && sha256sum -c SHA256SUMS)                                # expect: every line OK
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

Outputs of `reproduce` besides the two reproduced files (none of them has an original to match):

| File | Content | In `SHA256SUMS` |
|---|---|---|
| `ops_per_bit_extended.csv` | 20 grid rows + toy point (E = 100 J, L = 1 m); closed form `c*ln2/(pi^2*L)` and `rel_dev` per point (all <= 2.3e-16) | yes |
| `constants.csv` | c, h, hbar (exact and toy-script value), relative difference 6.127e-10, G, ln2, pi, with source | yes |
| `ops_per_bit_plot_units.png` | plot in Emmy's notation with units | yes |
| `ops_per_bit_plot.pdf` (`--pdf`) | PDF, no creation date | yes |
| `ops_per_bit.units.json` | units/symbol sidecar | yes |
| `metadata.json` | repo HEAD, tree hash, dirty flag, Python/matplotlib/numpy versions, argv | **no** (HEAD changes with every commit or `git am`) |

Expected tree hash of the repo after `git am` of the series on `9cb0ca3`: see `patches/REPORT.md` (also printed in `metadata.json`).

## 4b. Notation (Emmy Noether, formalisation note v0.1, section 0.1)

| Symbol | Meaning | Unit | Repo / CSV name |
|---|---|---|---|
| `L` | characteristic radius | m | `R` (CSV `R`) |
| `nu_ML` | Margolus-Levitin bound | op s^-1 | `u_max`, `nu_max` (CSV `ops`) |
| `I_max` | Bekenstein capacity | bit | `N_max`, `I_max` (CSV `bits`) |
| `nu_ML/I_max` | rate per bit | op s^-1 bit^-1 (= s^-1 under **A4**) | CSV `ops_per_bit` |
| `nu_B` | Bremermann/Lloyd rate | op s^-1 | `R_max` |
| `v` / `c` | model max speed / measured invariant speed | m s^-1 | `v_max` / `c` |

**A4:** one operation updates one bit. The unit s^-1 per bit of `ops_per_bit` only holds under A4. The CSV header keeps the
legacy names (byte-identical); the new code uses the symbols above.

## 5. Strings to copy verbatim

* Reproduced CSV header (unchanged, no units): `E,R,ops,bits,ops_per_bit`
* Extended CSV header: `E_J,L_m,nu_ML_op_per_s,I_max_bit,rate_per_bit_op_per_s_per_bit,closed_form_c_ln2_over_pi2_L,rel_dev,point`
* Default plot (identical to the original): title `Toy model: ops/sec per bit vs region size R`, x label `R (m)`, y label `ops per bit per second`
* Plot variant `ops_per_bit_plot_units.png` (matplotlib mathtext source):
  * title `Toy model: $\nu_{\mathrm{ML}}/I_{\max}$ vs region radius $L$`
  * x label `L (m)`
  * y label `$\nu_{\mathrm{ML}}/I_{\max}$ [op s$^{-1}$ bit$^{-1}$] (A4: 1 op = 1 bit update)`
* Units: `E` in J, `L` (CSV `R`) in m, `nu_ML` (CSV `ops`) in op s^-1, `I_max` (CSV `bits`) a bit count, `ops_per_bit` in
  op s^-1 bit^-1, equal to s^-1 under assumption **A4** (one operation updates one bit); it is a rate, not a dimensionless ratio.

## 6. What to recompute independently

See `docs/route-a-findings.md`, section 2 (claims 1-5) and section 3 (open points). Note on circularity: `c` enters via
the Bekenstein bound, so the ratio returns `c`; the sweep reproduces an identity, it does not test the hypothesis.
