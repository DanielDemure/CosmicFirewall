"""Parametric sweep over (E, R), CSV serialisation and CSV comparison."""

from __future__ import annotations

import csv
import io
import math
from dataclasses import dataclass
from pathlib import Path

from .model import I_max, nu_ML

# CSV header: byte-identical to formalization/ops_per_bit.csv (legacy repo names, no units).
# Symbol mapping (Emmy's notation): R = L, ops = nu_ML, bits = I_max, ops_per_bit = nu_ML/I_max.
HEADER = ("E", "R", "ops", "bits", "ops_per_bit")

# Grid inferred from formalization/ops_per_bit.csv: 4 energies x 5 radii,
# energy-major order. The values are the exact decimal literals of the CSV
# (R is NOT evenly spaced in log10: 1e-6, 1e-4, 1e-2, 1, 10).
DEFAULT_E = (1e-3, 1.0, 1e3, 1e6)  # J
DEFAULT_R = (1e-6, 1e-4, 1e-2, 1.0, 10.0)  # m


@dataclass(frozen=True)
class Row:
    """One grid point. Fields use Emmy's symbols; CSV columns keep the legacy repo names."""

    E: float  # J
    L: float  # m (repo: R)
    nu_ML: float  # op/s (repo: ops)
    I_max: float  # bit (repo: bits)
    rate_per_bit: float  # nu_ML/I_max, op s^-1 bit^-1 (repo: ops_per_bit)

    # legacy aliases
    @property
    def R(self) -> float:
        return self.L

    @property
    def ops(self) -> float:
        return self.nu_ML

    @property
    def bits(self) -> float:
        return self.I_max

    @property
    def ops_per_bit(self) -> float:
        return self.rate_per_bit

    def as_tuple(self):
        return (self.E, self.L, self.nu_ML, self.I_max, self.rate_per_bit)


def logspace(lo_exp: float, hi_exp: float, num: int) -> tuple[float, ...]:
    """``num`` values 10**e with e linearly spaced in [lo_exp, hi_exp].

    Deterministic, but not guaranteed to equal the decimal literal (e.g. 1e-06)
    to the last bit; the default grid therefore uses literals.
    """
    if num < 1:
        raise ValueError("num must be >= 1")
    if num == 1:
        return (10.0**lo_exp,)
    step = (hi_exp - lo_exp) / (num - 1)
    return tuple(10.0 ** (lo_exp + i * step) for i in range(num))


def sweep(E_values=DEFAULT_E, R_values=DEFAULT_R) -> list[Row]:
    """Evaluate the model on the grid, energy-major (outer E, inner R)."""
    rows = []
    for E in E_values:
        for L in R_values:
            nu = nu_ML(E)
            cap = I_max(L, E)
            rows.append(Row(E, L, nu, cap, nu / cap if cap > 0 else float("inf")))
    return rows


def format_csv(rows) -> str:
    """CSV text: ``\\n`` line endings, Python ``repr`` float formatting
    (shortest round-trip), same header as the committed file."""
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(HEADER)
    for r in rows:
        w.writerow([repr(float(v)) for v in r.as_tuple()])
    return buf.getvalue()


def write_csv(rows, path) -> Path:
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="") as fh:
        fh.write(format_csv(rows))
    return path


def read_csv(path) -> list[Row]:
    with open(path, newline="") as fh:
        reader = csv.reader(fh)
        header = tuple(next(reader))
        if header != HEADER:
            raise ValueError(f"unexpected header {header!r}, want {HEADER!r}")
        return [Row(*(float(x) for x in rec)) for rec in reader]


@dataclass(frozen=True)
class Comparison:
    n_rows: int
    max_abs_err: float
    max_rel_err: float
    per_column: dict
    ok: bool
    rtol: float
    atol: float


def compare(a: list[Row], b: list[Row], rtol: float, atol: float) -> Comparison:
    """Compare two row lists (same length, same (E, R) keys per row).

    ``ok`` iff every value satisfies ``|a-b| <= atol + rtol*|b|`` (b = reference).
    """
    if len(a) != len(b):
        raise ValueError(f"row count differs: {len(a)} vs {len(b)}")
    per_col = {n: [0.0, 0.0] for n in HEADER}
    ok = True
    for ra, rb in zip(a, b):
        for name, x, y in zip(HEADER, ra.as_tuple(), rb.as_tuple()):
            if name in ("E", "R") and x != y:
                raise ValueError(f"grid mismatch in {name}: {x!r} vs {y!r}")
            if math.isinf(x) or math.isinf(y) or math.isnan(x) or math.isnan(y):
                same = x == y
                ok &= same
                continue
            abs_err = abs(x - y)
            rel_err = abs_err / abs(y) if y != 0 else (0.0 if x == 0 else math.inf)
            per_col[name][0] = max(per_col[name][0], abs_err)
            per_col[name][1] = max(per_col[name][1], rel_err)
            ok &= abs_err <= atol + rtol * abs(y)
    return Comparison(
        n_rows=len(a),
        max_abs_err=max(v[0] for v in per_col.values()),
        max_rel_err=max(v[1] for v in per_col.values()),
        per_column={k: {"max_abs": v[0], "max_rel": v[1]} for k, v in per_col.items()},
        ok=bool(ok),
        rtol=rtol,
        atol=atol,
    )


# Units and symbols of the CSV columns (SI). Kept OUT of the reproduced CSV so its header stays
# byte-compatible with formalization/ops_per_bit.csv; written as a sidecar instead.
# Symbols follow Emmy Noether's formalisation note v0.1, section 0.1.
COLUMN_UNITS = {
    "E": {"symbol": "E", "unit": "J", "meaning": "energy"},
    "R": {"symbol": "L", "unit": "m", "meaning": "characteristic radius of the region (repo name R)"},
    "ops": {
        "symbol": "nu_ML",
        "unit": "op s^-1",
        "meaning": "Margolus-Levitin bound 2E/(pi hbar) (repo names u_max, nu_max)",
    },
    "bits": {
        "symbol": "I_max",
        "unit": "bit (dimensionless)",
        "meaning": "Bekenstein capacity 2 pi L E/(hbar c ln2) (repo names N_max, I_max)",
    },
    "ops_per_bit": {
        "symbol": "nu_ML/I_max",
        "unit": "op s^-1 bit^-1 (= s^-1 under assumption A4)",
        "meaning": "a RATE, not a dimensionless ratio; assumption A4: one operation updates one bit",
    },
}


def format_units_sidecar() -> str:
    import json

    return json.dumps(COLUMN_UNITS, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
