#!/usr/bin/env python3
"""Convert Curie GRB n=1 ToF bounds into bounds on (a/l_P)*zeta.

Local only: reads Marie Curie's GRB_LIV_SOURCES.csv and writes
noether/grb_to_qca_bounds.csv. Nothing is committed, pushed or posted.

Formulas and sign convention: formalisation-note-v0.3.3.md §4.5 and
qca-111-coefficient-check.md §5. Experimental convention: Curie,
GRB_LIV_SOURCES.md §4 (C-V, C-L, C-M).

This is a computed table, not a pre-registration.
"""

from __future__ import annotations

import argparse
import csv
import hashlib
import math
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
DEFAULT_INPUT = ROOT / "curie" / "GRB_LIV_SOURCES.csv"
DEFAULT_OUTPUT = HERE / "grb_to_qca_bounds.csv"

# Primary recommended analyses (one per GRB that Curie documented
# with a usable conservative / stated table value).
# 080916C is included from Vasileiou Tab. V; Abdo 2009 Science was
# not read by Curie and is not in the input (no row is invented).
PRIMARY_ROW_IDS = frozenset({"R13", "R14", "R15", "R16", "R28", "R25"})

# LHAASO arXiv v3 Tab. I column names, as printed (Curie check of the
# primary source). R25 is primary. Never use a bare "MINOS" or bare "ML".
LHAASO_TAB_I_LABELS = {
    "R25": "LHAASO Tab. I, ML (MINOS)",
    "R26": "LHAASO Tab. I, ML (Calibrated)",
}

# English translations of Curie's Dutch curation caveats (Pauli h2).
# R26 had an empty caveat; the English note is new and records the
# column choice and its non-primary status. Other empty caveats stay empty.
CAVEAT_EN = {
    "R14": (
        "Average over three methods; this is the most conservative set "
        "(MCRF: recommended for a test that can fail)."
    ),
    "R23": (
        "CL 99% (|Δt/ΔE|<30 ms/GeV at 99%), spectral lag, not a single-photon limit."
    ),
    "R10": (
        'Authors: n=1 CIs "offset to a degree that their edges ... very close to zero '
        '(e.g., GRB 090926A)"; subluminal limits "suspiciously strong (SMM) or ... '
        'could not be calculated at all (PV)". Treat the 090926A subluminal values as '
        'suspect (p. 15). For 090926A PairView sub 95%: the table gives "–" '
        "(could not be calculated)."
    ),
    "R11": (
        'Authors: n=1 CIs "offset to a degree that their edges ... very close to zero '
        '(e.g., GRB 090926A)"; subluminal limits "suspiciously strong (SMM) or ... '
        'could not be calculated at all (PV)". Treat the 090926A subluminal values as '
        "suspect (p. 15)."
    ),
    "R12": (
        'Authors: n=1 CIs "offset to a degree that their edges ... very close to zero '
        '(e.g., GRB 090926A)"; subluminal limits "suspiciously strong (SMM) or ... '
        'could not be calculated at all (PV)". Treat the 090926A subluminal values as '
        "suspect (p. 15)."
    ),
    "R28": (
        "Both bounds are < 1 E_Pl: this is therefore not an exclusion of |η1|=1, "
        "but it is a directional data point."
    ),
    "R29": "One-sided (subluminal only).",
    "R25": (
        "The sub/sup assignment of the published E_QG,1 limits differs by column. "
        "Those E_QG,1 limits, in units of 10^20 GeV (not the only-if caps on a/l_P), "
        "are: LHAASO Tab. I, ML (MINOS): 1.0 subluminal and 1.1 superluminal; "
        "LHAASO Tab. I, ML (Calibrated): 1.1 subluminal and 1.0 superluminal. "
        "The only-if caps run the other way (ML (MINOS): approx 1.1 sub / 1.0 sup; "
        "ML (Calibrated): approx 1.0 sub / 1.1 sup; two significant figures; "
        "see the conversion note). The summary text states "
        '"E_QG,1 > 1.0×10^20 GeV (1.1×10^20) subluminal (superluminal)", which is '
        "the ML (MINOS) E_QG,1 assignment. The abstract says "
        '"E_QG,1 > 10 times of E_Pl", which does not match 8.2–9.0 E_Pl '
        "(with E_Pl=1.22×10^19 GeV) in Tab. I."
    ),
    "R26": (
        "LHAASO Tab. I, ML (Calibrated): not the primary column (primary is R25, "
        "LHAASO Tab. I, ML (MINOS)). The published E_QG,1 limits, in units of "
        "10^20 GeV (not the only-if caps on a/l_P), are 1.1 subluminal and 1.0 "
        "superluminal, swapped relative to ML (MINOS) (1.0 sub / 1.1 sup). "
        "The only-if caps run the other way (approx 1.0 sub / 1.1 sup for this "
        "column; two significant figures; see the conversion note). Which column "
        "is primary is Daniel's choice (Pauli M1)."
    ),
    "R27": (
        "Only the abstract was read; table, CL and equation convention were not "
        "established. Same source direction as the LHAASO rows: does not count as "
        "an extra sky direction."
    ),
}

# Exact-string English replacements for remaining Dutch field values copied
# from Curie (analysis, method, CL, convention_id, EPl flag). Numbers unchanged.
PHRASE_EN = {
    "Vasileiou 2013 Tab. V (gemiddeld 3 methoden, met GRB-intrinsieke dispersie ruimte)":
        "Vasileiou 2013 Tab. V (average of 3 methods, with room for GRB-intrinsic dispersion)",
    "gemiddelde PV/SMM/ML op CI's van τ_LIV (conservatief, intrinsiek meegenomen)":
        "average of PV/SMM/ML on CIs of τ_LIV (conservative, intrinsic effects included)",
    "ML (calibrated) (limieten uit gekalibreerde ML-CI's)":
        "ML (calibrated) (limits from calibrated ML CIs)",
    "enkel-foton ToF (31 GeV foton; 1σ-ondergrens 28.0 GeV; z=0.900 1σ-ondergrens)":
        "single-photon ToF (31 GeV photon; 1σ lower bound 28.0 GeV; z=0.900 1σ lower bound)",
    "spectrale-lag / dispersie van >1 GeV pieken (99%)":
        "spectral lag / dispersion of >1 GeV peaks (99%)",
    "maximum likelihood (minimale stapfunctie-lichtkromme)":
        "maximum likelihood (minimal step-function light curve)",
    "maximum likelihood (theoretische intrinsieke lichtkromme, ref. [19])":
        "maximum likelihood (theoretical intrinsic light curve, ref. [19])",
    "MAGIC PRL 125, 021301 Tab. I, Theoretical LC model (bias-gecorrigeerd, CI gekalibreerd)":
        "MAGIC PRL 125, 021301 Tab. I, Theoretical LC model (bias-corrected, CI calibrated)",
    "Piran & Ofengeim 2024 (onafhankelijke herberekening op publieke LHAASO-data; zelfde richting als LHAASO-rij)":
        "Piran & Ofengeim 2024 (independent recalculation on public LHAASO data; same direction as the LHAASO row)",
    "ToF-fit op publieke LHAASO 0.2–7 TeV data":
        "ToF fit on public LHAASO 0.2–7 TeV data",
    "95% (ook 99.5% in aparte kolom)":
        "95% (also 99.5% in a separate column)",
    "95% (aangenomen; in abstract niet expliciet gelezen — niet gecontroleerd)":
        "95% (assumed; not read explicitly in the abstract — not checked)",
    "niet als 95% vermeld (conservatieve 1σ-ondergrenzen op E en z)":
        "not stated as 95% (conservative 1σ lower bounds on E and z)",
    "C-P (niet nader gelezen)":
        "C-P (not read in detail)",
    "ja: GeV / 1.22×10^19":
        "yes: GeV / 1.22×10^19",
    "ja: GeV / 1.22×10^19 (E_Pl uit het paper zelf)":
        "yes: GeV / 1.22×10^19 (E_Pl from the paper itself)",
    "nee":
        "no",
    "nee (M_Planck ≈ 1.22×10^19 GeV)":
        "no (M_Planck ≈ 1.22×10^19 GeV)",
}


def en(value: str) -> str:
    return PHRASE_EN.get(value, value)

# Conventions for which the n=1 group-velocity form
#   v/c = 1 - s * E / E_QG,1
# with s=+1 subluminal and E_Pl = 1.22e19 GeV is documented by Curie.
CONVENTION_MATCHED = frozenset({"C-V", "C-L", "C-M"})
# C-A (Abdo 2009 Nature): same E_Pl scale and s=+1 subluminal, but
# different CL / method presentation. Converted, not primary.
# C-P (Piran & Ofengeim): convention not read by Curie.
CONVENTION_SIMILAR = frozenset({"C-A"})

# |zeta| maximum on the unit sphere (AM-GM): body diagonals.
ZETA_MAX = 1.0 / (3.0 * math.sqrt(3.0))  # 1/(3 sqrt(3))


def sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1 << 16), b""):
            h.update(chunk)
    return h.hexdigest()


def parse_float(cell: str | None) -> float | None:
    """Parse a Curie numeric cell; blank or a lone unit stub -> None."""
    if cell is None:
        return None
    s = cell.strip()
    if not s:
        return None
    # Guard against a unit label left in a numeric column.
    try:
        return float(s)
    except ValueError:
        return None


def sky_unit_and_khat(ra_deg: float, dec_deg: float) -> tuple[tuple[float, float, float], tuple[float, float, float]]:
    """J2000 equatorial Cartesian.

    Sky unit vector r_hat points from the observer to the source:
        r = (cos Dec * cos RA, cos Dec * sin RA, sin Dec)
    Propagation direction k_hat points from the source to the observer:
        k_hat = - r_hat
    """
    ra = math.radians(ra_deg)
    dec = math.radians(dec_deg)
    cdec = math.cos(dec)
    r = (cdec * math.cos(ra), cdec * math.sin(ra), math.sin(dec))
    k = (-r[0], -r[1], -r[2])
    return r, k


def bound_alP_abs_zeta(e_qg_over_epl: float) -> float:
    """(a/l_P) |zeta| < sqrt(3) * E_Pl / E_QG,1^lim = sqrt(3) / (E_QG/E_Pl)."""
    return math.sqrt(3.0) / e_qg_over_epl


def bound_alP_best_orientation(e_qg_over_epl: float) -> float:
    """Implied a/l_P bound if and only if |zeta| = 1/(3 sqrt(3)).

    sqrt(3) / zeta_max = 9, so a/l_P < 9 * E_Pl / E_QG,1^lim.
    This does not follow from a single source: the lattice orientation
    is unknown, and nodal planes give zeta = 0.
    """
    return 9.0 / e_qg_over_epl


def fmt(x: float | None, digits: int = 10) -> str:
    if x is None:
        return ""
    # Enough digits to be reproducible; inputs often have 2--3 sig figs.
    return f"{x:.{digits}g}"


def convention_status(convention_id: str) -> str:
    cid = (convention_id or "").strip()
    # C-P is recorded as "C-P (niet nader gelezen)"
    if cid in CONVENTION_MATCHED or cid.startswith("C-V") or cid.startswith("C-L") or cid.startswith("C-M"):
        if cid.split()[0] in CONVENTION_MATCHED or cid in CONVENTION_MATCHED:
            return "matched"
    if cid in CONVENTION_SIMILAR or cid.startswith("C-A"):
        return "similar_CA"
    if cid.startswith("C-P"):
        return "unverified_CP"
    return "unknown"


def is_matched(status: str) -> bool:
    return status == "matched"


def convert_row(row: dict) -> dict:
    ra = parse_float(row["RA_deg_J2000"])
    dec = parse_float(row["Dec_deg_J2000"])
    if ra is None or dec is None:
        raise ValueError(f"{row.get('row_id')}: missing RA/Dec")

    r_hat, k_hat = sky_unit_and_khat(ra, dec)
    k_norm = math.sqrt(sum(c * c for c in k_hat))
    if abs(k_norm - 1.0) > 1e-12:
        raise RuntimeError(f"k_hat not unit: {k_norm}")

    sub = parse_float(row["n1_sub_in_EPl"])
    sup = parse_float(row["n1_sup_in_EPl"])
    status = convention_status(row.get("convention_id", ""))

    # Convert only when we have a number. For unverified C-P we still
    # compute the arithmetic, but flag it so it is not used as a result.
    convert = status in {"matched", "similar_CA", "unverified_CP"}

    def maybe_bound(epl_units: float | None) -> tuple[float | None, float | None]:
        if not convert or epl_units is None or epl_units <= 0.0:
            return None, None
        return bound_alP_abs_zeta(epl_units), bound_alP_best_orientation(epl_units)

    # Four combos. A+ (d+ = ccc+sss): zeta>0 is subluminal, zeta<0 superluminal.
    # A- is the mirror.
    ap_pos = maybe_bound(sub)  # A+, zeta>0: sub
    ap_neg = maybe_bound(sup)  # A+, zeta<0: sup
    am_pos = maybe_bound(sup)  # A-, zeta>0: sup
    am_neg = maybe_bound(sub)  # A-, zeta<0: sub

    row_id = row["row_id"].strip()
    analysis = row["analysis"].strip()
    method = row["method"].strip()
    if row_id in LHAASO_TAB_I_LABELS:
        analysis = method = LHAASO_TAB_I_LABELS[row_id]
    else:
        analysis = en(analysis)
        method = en(method)
    return {
        "row_id": row_id,
        "GRB": row["GRB"].strip(),
        "is_primary": "yes" if row_id in PRIMARY_ROW_IDS else "no",
        "analysis": analysis,
        "method": method,
        "convention_id": en(row.get("convention_id", "").strip()),
        "convention_status": status,
        "CL": en(row.get("CL", "").strip()),
        "RA_deg_J2000": fmt(ra, 8),
        "Dec_deg_J2000": fmt(dec, 8),
        "z": row.get("z", "").strip(),
        "r_hat_x": fmt(r_hat[0]),
        "r_hat_y": fmt(r_hat[1]),
        "r_hat_z": fmt(r_hat[2]),
        "k_hat_x": fmt(k_hat[0]),
        "k_hat_y": fmt(k_hat[1]),
        "k_hat_z": fmt(k_hat[2]),
        "n1_sub_in_EPl": row.get("n1_sub_in_EPl", "").strip(),
        "n1_sup_in_EPl": row.get("n1_sup_in_EPl", "").strip(),
        "EPl_values_computed_by_Curie": en(row.get("EPl_values_computed_by_me", "").strip()),
        # Bounds on (a/l_P)|zeta|. Blank if the matching E_QG limit is missing.
        "bound_alP_abszeta_Aplus_zeta_pos_sub": fmt(ap_pos[0]),
        "bound_alP_abszeta_Aplus_zeta_neg_sup": fmt(ap_neg[0]),
        "bound_alP_abszeta_Aminus_zeta_pos_sup": fmt(am_pos[0]),
        "bound_alP_abszeta_Aminus_zeta_neg_sub": fmt(am_neg[0]),
        # Implied a/l_P if and only if |zeta|=1/(3 sqrt(3)). NOT a single-source bound.
        "alP_only_if_max_zeta_Aplus_zeta_pos_sub": fmt(ap_pos[1]),
        "alP_only_if_max_zeta_Aplus_zeta_neg_sup": fmt(ap_neg[1]),
        "alP_only_if_max_zeta_Aminus_zeta_pos_sup": fmt(am_pos[1]),
        "alP_only_if_max_zeta_Aminus_zeta_neg_sub": fmt(am_neg[1]),
        "zeta_max": fmt(ZETA_MAX),
        "curation_caveat": CAVEAT_EN.get(row_id, row.get("caveat", "").strip()),
    }


OUTPUT_FIELDS = [
    "row_id",
    "GRB",
    "is_primary",
    "analysis",
    "method",
    "convention_id",
    "convention_status",
    "CL",
    "RA_deg_J2000",
    "Dec_deg_J2000",
    "z",
    "r_hat_x",
    "r_hat_y",
    "r_hat_z",
    "k_hat_x",
    "k_hat_y",
    "k_hat_z",
    "n1_sub_in_EPl",
    "n1_sup_in_EPl",
    "EPl_values_computed_by_Curie",
    "bound_alP_abszeta_Aplus_zeta_pos_sub",
    "bound_alP_abszeta_Aplus_zeta_neg_sup",
    "bound_alP_abszeta_Aminus_zeta_pos_sup",
    "bound_alP_abszeta_Aminus_zeta_neg_sub",
    "alP_only_if_max_zeta_Aplus_zeta_pos_sub",
    "alP_only_if_max_zeta_Aplus_zeta_neg_sup",
    "alP_only_if_max_zeta_Aminus_zeta_pos_sup",
    "alP_only_if_max_zeta_Aminus_zeta_neg_sub",
    "zeta_max",
    "curation_caveat",
]


def self_checks() -> None:
    """Sanity checks on the algebra, not on observational numbers."""
    assert abs(ZETA_MAX - 1.0 / (3.0 * math.sqrt(3.0))) < 1e-15
    assert abs(math.sqrt(3.0) / ZETA_MAX - 9.0) < 1e-12
    # A known arithmetic example: E_QG = 1.8 E_Pl (090510 Tab. V sub).
    b = bound_alP_abs_zeta(1.8)
    assert abs(b - math.sqrt(3.0) / 1.8) < 1e-15
    assert abs(bound_alP_best_orientation(1.8) - 5.0) < 1e-15
    # |k_hat| = 1 at a pole and on the equator.
    _, k_pole = sky_unit_and_khat(0.0, 90.0)
    assert abs(k_pole[0]) < 1e-15 and abs(k_pole[1]) < 1e-15 and abs(k_pole[2] + 1.0) < 1e-15
    _, k_eq = sky_unit_and_khat(0.0, 0.0)
    assert abs(k_eq[0] + 1.0) < 1e-15 and abs(k_eq[1]) < 1e-15 and abs(k_eq[2]) < 1e-15
    _, k = sky_unit_and_khat(333.55271, -26.58266)
    assert abs(math.sqrt(sum(c * c for c in k)) - 1.0) < 1e-14


def print_primary_table(rows: list[dict]) -> None:
    primary = [r for r in rows if r["is_primary"] == "yes"]
    # Stable order: as in Curie's GRB list, not row_id order.
    order = ["080916C", "090510", "090902B", "090926A", "190114C", "221009A"]
    primary.sort(key=lambda r: order.index(r["GRB"]) if r["GRB"] in order else 99)

    print()
    print("PRIMARY recommended rows (one per GRB).")
    print("k_hat = -r_hat (J2000 equatorial Cartesian, source -> observer).")
    print("Bounds are on (a/l_P)|zeta|; blank if the matching E_QG limit is missing.")
    print("alP_best is a/l_P < ... ONLY IF |zeta|=1/(3 sqrt(3)); not a single-source bound.")
    hdr = (
        f"{'GRB':8} {'row':4} {'k_x':11} {'k_y':11} {'k_z':11} "
        f"{'sub EPl':8} {'sup EPl':8} "
        f"{'A+|z>0 sub':12} {'A+|z<0 sup':12} "
        f"{'A-|z>0 sup':12} {'A-|z<0 sub':12} "
        f"{'alP* A+sub':11} {'alP* A+sup':11}"
    )
    print(hdr)
    for r in primary:
        print(
            f"{r['GRB']:8} {r['row_id']:4} "
            f"{r['k_hat_x']:11} {r['k_hat_y']:11} {r['k_hat_z']:11} "
            f"{r['n1_sub_in_EPl']:8} {r['n1_sup_in_EPl']:8} "
            f"{r['bound_alP_abszeta_Aplus_zeta_pos_sub']:12} "
            f"{r['bound_alP_abszeta_Aplus_zeta_neg_sup']:12} "
            f"{r['bound_alP_abszeta_Aminus_zeta_pos_sup']:12} "
            f"{r['bound_alP_abszeta_Aminus_zeta_neg_sub']:12} "
            f"{r['alP_only_if_max_zeta_Aplus_zeta_pos_sub']:11} "
            f"{r['alP_only_if_max_zeta_Aplus_zeta_neg_sup']:11}"
        )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, default=DEFAULT_INPUT)
    parser.add_argument("--output", type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()

    self_checks()

    if not args.input.is_file():
        raise SystemExit(f"Input not found: {args.input}")

    input_sha = sha256_file(args.input)
    with args.input.open(newline="") as f:
        reader = csv.DictReader(f)
        src_rows = list(reader)

    out_rows = [convert_row(r) for r in src_rows]

    args.output.parent.mkdir(parents=True, exist_ok=True)
    with args.output.open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=OUTPUT_FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(out_rows)

    out_sha = sha256_file(args.output)

    print("grb_to_qca.py")
    print(f"  input:  {args.input}")
    print(f"  sha256: {input_sha}")
    print(f"  rows:   {len(src_rows)}")
    print(f"  output: {args.output}")
    print(f"  sha256: {out_sha}")
    print(f"  rows:   {len(out_rows)} + header")
    print(f"  zeta_max = 1/(3 sqrt(3)) = {ZETA_MAX:.10g}")
    print("  E_Pl convention: standard Planck energy  E_Pl = hbar c / l_P")
    print("                   = sqrt(hbar c^5 / G) ~ 1.22e19 GeV (not reduced 8 pi G).")
    print("  Sign: from the derivation (A+: d+=ccc+sss is subluminal for zeta>0),")
    print("        not from the printed c-/+ of arXiv:1407.6928v1.")
    print("  covering_radius_rad is the SO(3) grid covering radius; never called delta.")
    print("  This table is computed, not registered.")
    print_primary_table(out_rows)

    # Missing-value report
    print()
    print("Missing E_QG cells (bound left blank):")
    any_missing = False
    for r in out_rows:
        miss = []
        if not r["n1_sub_in_EPl"]:
            miss.append("sub")
        if not r["n1_sup_in_EPl"]:
            miss.append("sup")
        if miss:
            any_missing = True
            print(f"  {r['row_id']} {r['GRB']}: missing {', '.join(miss)}  ({r['analysis'][:70]})")
    if not any_missing:
        print("  (none)")

    unver = [r for r in out_rows if r["convention_status"] != "matched"]
    if unver:
        print()
        print("Rows with convention_status other than 'matched':")
        for r in unver:
            print(f"  {r['row_id']} {r['GRB']} {r['convention_status']} ({r['convention_id']})")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
