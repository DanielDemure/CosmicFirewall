"""Run mode (a) on a source set and on Daniel's two 221009A rows; build the disclosed output."""

from __future__ import annotations

import hashlib
import math
from dataclasses import asdict
from pathlib import Path

from . import data as D
from . import geometry as G
from . import nodal as N
from . import statistic as S

# Fixed in advance (not tuned on the verdict): grid resolution of the real-data run.
N_GRID = 128
# Calibration branches reported (the calibration itself is Daniel's and still open).
A_SETTINGS = (("a = l_P", 1.0), ("a = sqrt(3) l_P", math.sqrt(3.0)))

STATUS_221009A = "onbeslist op de rand (undecided at the edge)"

DISCLOSURE = {
    "main_test": "GRB test (a): certified min over ALL orientations R in SO(3) of max_i h_i(R), "
                 "strict; verdict 'valt af' only if the certified lower bound > 1.",
    "m1_disclosure": "The GRB data, the QCA coefficient and the convention match were known when "
                     "these choices were made (Pauli M1). Verdicts are reported for all branches: "
                     "both 221009A rows, both automata (A+, A-), and a/l_P = 1 and sqrt(3).",
    "row_221009A_main": D.LABEL_MAIN_221009A,
    "row_221009A_sensitivity": D.LABEL_SENS_221009A,
    "row_chosen_after_both_rows_known": True,
    "significant_figures_of_221009A_limits": 2,
    "grb_221009A_status": STATUS_221009A,
    "grb_221009A_presentation_rule": "At two significant figures the binding only-if cap ~1.0 is "
                                     "indistinguishable from 1; it is never presented as narrowly "
                                     "excluded or narrowly allowed.",
    "not_registered": "Code output, not a registration. Source set = rows flagged is_primary in "
                      "grb_to_qca_bounds.csv.",
}


def source_digest() -> str:
    h = hashlib.sha256()
    for p in sorted(Path(__file__).resolve().parent.glob("*.py")):
        h.update(p.name.encode()); h.update(p.read_bytes())
    return h.hexdigest()


def run_sources(sources, n_grid: int = N_GRID, a_settings=A_SETTINGS) -> dict:
    out = {"n_sources": len(sources),
           "sources": [{"grb": s.grb, "row_id": s.row_id, "row_label": s.row_label,
                        "k_hat": list(s.k_hat), "b_sub": s.b_sub, "b_sup": s.b_sup} for s in sources]}
    if len(sources) < N.MIN_SOURCES:
        out["status"] = "refused"
        out["reason"] = f"fewer than {N.MIN_SOURCES} sources"
        return out
    nod = N.find_nodal_rotation([s.k_hat for s in sources])
    out["nodal_check"] = {"outcome": nod.outcome, "best_max_abs_f": nod.best_max_abs_f,
                          "starts_converged": nod.starts_converged, "settings": nod.settings}
    if nod.refused:
        out["status"] = "refused"
        out["reason"] = "rotation found: all sources can lie on nodal planes; the test cannot fail"
        return out
    out["status"] = "evaluated"
    out["grid"] = {"n": n_grid, "size": G.grid_size(n_grid),
                   "covering_radius_rad": G.covering_radius_rad(n_grid),
                   "covering_radius_formula": "4 asin(sqrt(3)/(2n)), proven (modea/geometry.py)",
                   "lipschitz_L": G.L_PROVEN, "lipschitz_L_note": "1/sqrt(3), proven; 1/2 not used"}
    per = {}
    for aut in S.AUTOMATA:
        gm1 = S.grid_min(sources, aut, n_grid, 1.0)
        m1 = S.margin(sources, n_grid, 1.0)
        branches = []
        for name, a in a_settings:
            c = S.certify(sources, aut, n_grid, a, gm=S.scale_grid_min(gm1, a))
            d = asdict(c); d["setting"] = name
            branches.append(d)
        per[aut] = {
            "grid_min_at_a_eq_lP": gm1.value, "margin_at_a_eq_lP": m1,
            "argmin_quaternion": list(gm1.quaternion),
            "h_at_argmin_a_eq_lP": dict(zip([s.grb for s in sources], gm1.h_at_min)),
            "a_over_lP_where_grid_min_reaches_1": 1.0 / gm1.value,
            "a_over_lP_above_which_certified_valt_af":
                (1.0 / (gm1.value - m1)) if gm1.value > m1 else None,
            "branches": branches,
        }
    out["per_automaton"] = per
    return out


def per_sign_221009A(rows) -> dict:
    """Only-if caps (|zeta| = zeta_max) and the sign each automaton uses, for both rows."""
    res = {}
    for role, rid in (("main", D.ROW_MAIN_221009A), ("sensitivity", D.ROW_SENS_221009A)):
        s = D.source_from_row(rows[rid])
        cap = {"sub": math.sqrt(3) * s.b_sub / G.ZETA_MAX, "sup": math.sqrt(3) * s.b_sup / G.ZETA_MAX}
        res[role] = {
            "row_id": rid, "row_label": s.row_label,
            "E_QG1_over_EP_sub": 1 / s.b_sub, "E_QG1_over_EP_sup": 1 / s.b_sup,
            "only_if_cap_alP_sub": cap["sub"], "only_if_cap_alP_sup": cap["sup"],
            "only_if_cap_2sf": {k: float(f"{v:.2g}") for k, v in cap.items()},
            "A+": {"f>0": ("sub", cap["sub"]), "f<0": ("sup", cap["sup"])},
            "A-": {"f>0": ("sup", cap["sup"]), "f<0": ("sub", cap["sub"])},
            "single_source_max_h_at_a_eq_lP": {k: 1 / v for k, v in cap.items()},
        }
    return res


def run_all(n_grid: int = N_GRID, csv_path: Path = D.BOUNDS_CSV) -> dict:
    rows = D.read_rows(csv_path)
    return {
        "harness": "modea", "spec": "hopper/MODE-A-SPEC.md (sha256 d34fe08d...a641)",
        "harness_source_sha256": source_digest(),
        "input_csv": "review/noether/grb_to_qca_bounds.csv", "input_csv_sha256": D.sha256_file(csv_path),
        "disclosure": DISCLOSURE,
        "per_sign_221009A": per_sign_221009A(rows),
        "main": {"row_label_221009A": D.LABEL_MAIN_221009A, **run_sources(D.main_sources(rows), n_grid)},
        "sensitivity": {"row_label_221009A": D.LABEL_SENS_221009A,
                        **run_sources(D.sensitivity_sources(rows), n_grid)},
    }


def render_text(res: dict) -> str:
    L = ["Mode (a) GRB harness (code output, not a registration)",
         f"input {res['input_csv']} sha256 {res['input_csv_sha256']}",
         f"harness source sha256 {res['harness_source_sha256']}", "", "Disclosure:"]
    L += [f"  {k}: {v}" for k, v in res["disclosure"].items()]
    L += ["", "GRB 221009A per sign (only-if caps on a/l_P at |zeta| = zeta_max; 2 s.f. in brackets):"]
    for role, p in res["per_sign_221009A"].items():
        L.append(f"  [{role}] {p['row_label']} ({p['row_id']}): sub {p['only_if_cap_alP_sub']:.10g} "
                 f"(~{p['only_if_cap_2sf']['sub']}), sup {p['only_if_cap_alP_sup']:.10g} "
                 f"(~{p['only_if_cap_2sf']['sup']})")
        for aut in ("A+", "A-"):
            L.append(f"      {aut}: f>0 uses {p[aut]['f>0'][0]} (cap {p[aut]['f>0'][1]:.4f}); "
                     f"f<0 uses {p[aut]['f<0'][0]} (cap {p[aut]['f<0'][1]:.4f})")
    for role in ("main", "sensitivity"):
        r = res[role]
        L += ["", f"[{role}] 221009A row: {r['row_label_221009A']}; {r['n_sources']} sources: "
              + ", ".join(f"{s['grb']} ({s['row_id']})" for s in r["sources"])]
        if "nodal_check" in r:
            nc = r["nodal_check"]
            L.append(f"  nodal check: {nc['outcome']} (best max|f| = {nc['best_max_abs_f']:.3e}, "
                     f"delta = {nc['settings']['delta']}, starts = {nc['settings']['n_starts']})")
        if r["status"] != "evaluated":
            L.append(f"  REFUSED: {r['reason']}")
            continue
        g = r["grid"]
        L.append(f"  grid n = {g['n']} ({g['size']} rotations), covering_radius_rad = "
                 f"{g['covering_radius_rad']:.6g}, L = {g['lipschitz_L']:.6g}")
        for aut, p in r["per_automaton"].items():
            L.append(f"  {aut}: grid_min(a=l_P) = {p['grid_min_at_a_eq_lP']:.6g}, "
                     f"margin(a=l_P) = {p['margin_at_a_eq_lP']:.6g}")
            for b in p["branches"]:
                L.append(f"      {b['setting']}: grid_min {b['grid_min']:.6g} - margin {b['margin']:.6g}"
                         f" = lower bound {b['lower_bound']:.6g} -> {b['verdict']}")
            thr = p["a_over_lP_above_which_certified_valt_af"]
            L.append(f"      a/l_P where grid_min reaches 1: {p['a_over_lP_where_grid_min_reaches_1']:.6g}; "
                     f"certified 'valt af' above a/l_P = {thr:.6g}" if thr else
                     "      certificate cannot exceed 1 at any a/l_P with this grid (grid_min <= margin)")
            L.append("      h_i at argmin (a=l_P): " + ", ".join(
                f"{k} {v:.4g}" for k, v in p["h_at_argmin_a_eq_lP"].items()))
    return "\n".join(L) + "\n"
