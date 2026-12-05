"""Parametric sweep over (E, R), CSV serialisation and CSV comparison."""

from __future__ import annotations

import csv
import io
import math
from dataclasses import dataclass
from pathlib import Path

from .model import bekenstein_bits, margolus_levitin_ops

HEADER = ("E", "R", "ops", "bits", "ops_per_bit")

# Grid inferred from formalization/ops_per_bit.csv: 4 energies x 5 radii,
# energy-major order. The values are the exact decimal literals of the CSV
# (R is NOT evenly spaced in log10: 1e-6, 1e-4, 1e-2, 1, 10).
DEFAULT_E = (1e-3, 1.0, 1e3, 1e6)  # J
DEFAULT_R = (1e-6, 1e-4, 1e-2, 1.0, 10.0)  # m


@dataclass(frozen=True)
class Row:
    E: float
    R: float
    ops: float
    bits: float
    ops_per_bit: float

    def as_tuple(self):
        return (self.E, self.R, self.ops, self.bits, self.ops_per_bit)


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
        for R in R_values:
            ops = margolus_levitin_ops(E)
            bits = bekenstein_bits(R, E)
            opb = ops / bits if bits > 0 else float("inf")
            rows.append(Row(E, R, ops, bits, opb))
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


# Units of the CSV columns (SI). Kept OUT of the reproduced CSV so its header stays
# byte-compatible with formalization/ops_per_bit.csv; written as a sidecar instead.
COLUMN_UNITS = {
    "E": {"unit": "J", "meaning": "energy"},
    "R": {"unit": "m", "meaning": "region radius (symbol R is overloaded in the repo; not renamed here)"},
    "ops": {"unit": "s^-1", "meaning": "Margolus-Levitin bound 2E/(pi hbar), operations per second"},
    "bits": {"unit": "1 (dimensionless)", "meaning": "Bekenstein bound in bits, 2 pi R E/(hbar c ln2)"},
    "ops_per_bit": {
        "unit": "s^-1 per bit",
        "meaning": "ops / bits: a RATE, not a dimensionless ratio; assumes one operation updates one bit",
    },
}


def format_units_sidecar() -> str:
    import json

    return json.dumps(COLUMN_UNITS, indent=2, sort_keys=True, ensure_ascii=True) + "\n"
