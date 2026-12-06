"""Source sets from Noether's converted table ``review/noether/grb_to_qca_bounds.csv``.

Read-only: the CSV and ``grb_to_qca.py`` are inputs and are never written here.
b_sub = 1 / n1_sub_in_EPl and b_sup = 1 / n1_sup_in_EPl, i.e. E_P / E_QG,1^lim
(conversion note section 3). k_hat is the propagation direction (source -> observer)
in J2000 equatorial axes (conversion note section 6).

Source sets:
* MAIN: the rows flagged ``is_primary = yes`` (R13, R14, R15, R16, R28, R25). For
  221009A that is R25 "LHAASO Tab. I, ML (MINOS)" (Daniel, pre-registered main row).
* SENSITIVITY: identical, with R25 replaced by R26 "LHAASO Tab. I, ML (Calibrated)".
"""

from __future__ import annotations

import csv
import hashlib
from pathlib import Path

from .statistic import Source

ROOT = Path(__file__).resolve().parent.parent
BOUNDS_CSV = ROOT / "review" / "noether" / "grb_to_qca_bounds.csv"
# Pinned: Noether's output on main fb92e2e; must stay unchanged.
BOUNDS_CSV_SHA256 = "d551a9bb557243652e67a572c79ea71d277e1360273bb736125cc0a7e6b01656"

ROW_MAIN_221009A = "R25"
ROW_SENS_221009A = "R26"
LABEL_MAIN_221009A = "LHAASO Tab. I, ML (MINOS)"
LABEL_SENS_221009A = "LHAASO Tab. I, ML (Calibrated)"


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with Path(path).open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def read_rows(path: Path = BOUNDS_CSV, expect_sha256: str | None = BOUNDS_CSV_SHA256) -> dict[str, dict]:
    if expect_sha256 is not None:
        got = sha256_file(path)
        if got != expect_sha256:
            raise ValueError(f"{path}: sha256 {got} != pinned {expect_sha256}")
    with Path(path).open(newline="", encoding="utf-8") as fh:
        return {r["row_id"]: r for r in csv.DictReader(fh)}


def source_from_row(row: dict) -> Source:
    n_sub, n_sup = row["n1_sub_in_EPl"].strip(), row["n1_sup_in_EPl"].strip()
    if not n_sub or not n_sup:
        raise ValueError(f"{row['row_id']} {row['GRB']}: a sign cell is blank; mode (a) needs both")
    k = tuple(float(row[f"k_hat_{c}"]) for c in "xyz")
    return Source(row["GRB"], row["row_id"], row["analysis"], k, 1.0 / float(n_sub), 1.0 / float(n_sup))


def primary_row_ids(rows: dict[str, dict]) -> list[str]:
    return [rid for rid, r in rows.items() if r["is_primary"] == "yes"]


def main_sources(rows: dict[str, dict]) -> list[Source]:
    ids = primary_row_ids(rows)
    assert ROW_MAIN_221009A in ids and rows[ROW_MAIN_221009A]["analysis"] == LABEL_MAIN_221009A
    return [source_from_row(rows[i]) for i in ids]


def sensitivity_sources(rows: dict[str, dict]) -> list[Source]:
    assert rows[ROW_SENS_221009A]["analysis"] == LABEL_SENS_221009A
    return [source_from_row(rows[ROW_SENS_221009A] if i == ROW_MAIN_221009A else rows[i])
            for i in primary_row_ids(rows)]
