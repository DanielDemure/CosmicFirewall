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
# A non-binding source is 'near-co-binding' at the argmin when it is within this
# fraction of max_i h_i (1%).
NEAR_COBINDING_FRAC = 0.01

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
    "grb_221009A_status_scope": "The phrase 'onbeslist op de rand' / 'undecided at the edge' applies "
                                "only to the only-if cap of GRB 221009A (a single source, body-diagonal "
                                "|zeta| = zeta_max). It is not a statement about the multi-source minimum "
                                "over orientations, and 221009A is not the binding source of that minimum.",
    "grb_221009A_presentation_rule": "At two significant figures the only-if cap ~1.0 of this one source "
                                     "is indistinguishable from 1; it is never presented as narrowly "
                                     "excluded or narrowly allowed.",
    "not_registered": "Code output, not a registration. Source set = rows flagged is_primary in "
                      "grb_to_qca_bounds.csv. No bound on a/l_P is claimed.",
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
        h_arg = dict(zip([s.grb for s in sources], gm1.h_at_min))
        per[aut] = {
            "grid_min_at_a_eq_lP": gm1.value, "margin_at_a_eq_lP": m1,
            "argmin_quaternion": list(gm1.quaternion),
            "h_at_argmin_a_eq_lP": h_arg,
            "binding_at_argmin": binding_at_argmin(h_arg),
            "a_over_lP_where_grid_min_reaches_1": 1.0 / gm1.value,
            "a_over_lP_above_which_certified_valt_af":
                (1.0 / (gm1.value - m1)) if gm1.value > m1 else None,
            "a_over_lP_crossings_are_indicative_only": True,
            "branches": branches,
        }
    out["per_automaton"] = per
    out["certificate_note"] = certificate_note(out)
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


def binding_at_argmin(h_at_argmin: dict) -> dict:
    """Identify the binding source of h(R*) = max_i h_i(R*) from the computed h_i.

    'near-co-binding' means the source is within NEAR_COBINDING_FRAC (1%) of the maximum.
    """
    if not h_at_argmin:
        raise ValueError("empty h_at_argmin")
    ranked = sorted(h_at_argmin.items(), key=lambda kv: (-kv[1], kv[0]))
    binding, hmax = ranked[0]
    near = NEAR_COBINDING_FRAC
    others = []
    for grb, h in ranked[1:]:
        frac_below = (hmax - h) / hmax if hmax else 0.0
        others.append({
            "grb": grb, "h": h, "fraction_below_binding": frac_below,
            "near_co_binding": frac_below <= near,
        })
    return {
        "binding": binding, "h_binding": hmax,
        "near_co_binding_threshold": near,
        "others": others,
    }


def _pct_of_threshold(x: float) -> float:
    return 100.0 * x  # decision threshold is 1


def format_binding_line(bind: dict) -> str:
    """One-line binding summary, derived from computed h_i (not hard-coded names)."""
    bits = [f"binding source at argmin (a=l_P): {bind['binding']} (h = {bind['h_binding']:.6g})"]
    by = {o["grb"]: o for o in bind["others"]}
    for name in ("190114C", "221009A"):
        if name not in by:
            continue
        o = by[name]
        pct = 100 * o["fraction_below_binding"]
        if o["near_co_binding"]:
            bits.append(f"{name} is near-co-binding ({pct:.3g}% lower)")
        elif name == "221009A":
            bits.append(f"{name} is {pct:.1f}% lower (not binding for the minimum over orientations)")
        else:
            bits.append(f"{name} is {pct:.1f}% lower")
    return "; ".join(bits)


def certificate_note(run: dict) -> dict:
    """Describe whether the Lipschitz certificate is informative at this grid.

    Generated from the computed grid_min / margin of this run; not a bound on a/l_P.
    """
    if run.get("status") != "evaluated":
        return {"informative": False, "text": "not evaluated"}
    per = run["per_automaton"]
    n = run["grid"]["n"]
    # branches are (a=l_P, a=sqrt(3) l_P) in that order (A_SETTINGS)
    gm = {aut: {b["setting"]: b for b in p["branches"]} for aut, p in per.items()}
    m1 = per["A+"]["margin_at_a_eq_lP"]
    informative = all(b["lower_bound"] > 0 for p in per.values() for b in p["branches"])
    ap_1 = gm["A+"]["a = l_P"]["grid_min"]
    am_1 = gm["A-"]["a = l_P"]["grid_min"]
    ap_s = gm["A+"]["a = sqrt(3) l_P"]["grid_min"]
    am_s = gm["A-"]["a = sqrt(3) l_P"]["grid_min"]
    m_s = gm["A+"]["a = sqrt(3) l_P"]["margin"]
    text = (
        f"At n={n} the Lipschitz certificate is not informative: the margin "
        f"({m1:.6g} at a = l_P, {m_s:.6g} at a = sqrt(3) l_P) is much larger than "
        f"grid_min, so there is no positive certified lower bound. "
        f"At a = l_P, grid_min is {ap_1:.6g} (A+) / {am_1:.6g} (A-), "
        f"{_pct_of_threshold(ap_1):.2f}% / {_pct_of_threshold(am_1):.2f}% of the "
        f"decision threshold 1 (~{round(_pct_of_threshold(ap_1))}%). "
        f"At a = sqrt(3) l_P, grid_min is {ap_s:.6g} (A+) / {am_s:.6g} (A-), "
        f"{_pct_of_threshold(ap_s):.2f}% / {_pct_of_threshold(am_s):.2f}% "
        f"(~{round(_pct_of_threshold(ap_s))}%). "
        f"The verdict 'onbeslist' remains rigorously supported because the grid "
        f"minimum is an upper bound on the true min_R h(R) and lies far below 1. "
        f"No bound on a/l_P is claimed."
    )
    if informative:
        text = (f"At n={n} the Lipschitz certificate is informative "
                f"(certified lower bound > 0 on at least the reported branches).")
    return {
        "informative": informative,
        "n_grid": n,
        "grid_min": {
            "a = l_P": {"A+": ap_1, "A-": am_1,
                        "pct_of_threshold": {"A+": _pct_of_threshold(ap_1), "A-": _pct_of_threshold(am_1)}},
            "a = sqrt(3) l_P": {"A+": ap_s, "A-": am_s,
                                "pct_of_threshold": {"A+": _pct_of_threshold(ap_s), "A-": _pct_of_threshold(am_s)}},
        },
        "margin": {"a = l_P": m1, "a = sqrt(3) l_P": m_s},
        "text": text,
    }


SOURCE_SETS = ("both", "main", "r26")  # r26 = sensitivity set (221009A: R25 -> R26)


def run_all(n_grid: int = N_GRID, csv_path: Path = D.BOUNDS_CSV, source_set: str = "both") -> dict:
    """Run the main set (R25), the R26 sensitivity set, or both (default; unchanged output)."""
    if source_set not in SOURCE_SETS:
        raise ValueError(f"source_set must be one of {SOURCE_SETS}, got {source_set!r}")
    rows = D.read_rows(csv_path)
    roles = {}
    if source_set in ("both", "main"):
        roles["main"] = {"row_label_221009A": D.LABEL_MAIN_221009A,
                         **run_sources(D.main_sources(rows), n_grid)}
    if source_set in ("both", "r26"):
        roles["sensitivity"] = {"row_label_221009A": D.LABEL_SENS_221009A,
                                **run_sources(D.sensitivity_sources(rows), n_grid)}
    res = {
        "harness": "modea", "spec": "hopper/MODE-A-SPEC.md (sha256 d34fe08d...a641)",
        "harness_source_sha256": source_digest(),
        "input_csv": "review/noether/grb_to_qca_bounds.csv", "input_csv_sha256": D.sha256_file(csv_path),
        "disclosure": DISCLOSURE,
        "per_sign_221009A": per_sign_221009A(rows),
        **roles,
    }
    if source_set != "both":
        res["source_set"] = source_set
    # Lift the certificate note of the first evaluated set (main if present, else R26).
    for role in ("main", "sensitivity"):
        if role in roles and "certificate_note" in roles[role]:
            res["certificate_note"] = roles[role]["certificate_note"]
            break
    return res


def render_text(res: dict) -> str:
    L = ["Mode (a) GRB harness (code output, not a registration)",
         f"input {res['input_csv']} sha256 {res['input_csv_sha256']}",
         f"harness source sha256 {res['harness_source_sha256']}", "", "Disclosure:"]
    L += [f"  {k}: {v}" for k, v in res["disclosure"].items()]
    L += ["", "GRB 221009A per sign (only-if caps on a/l_P at |zeta| = zeta_max; 2 s.f. in brackets)."]
    L.append("  Scope: these caps and the phrase 'onbeslist op de rand' / 'undecided at the edge' "
             "apply only to this one source's only-if cap, not to the multi-source minimum over "
             "orientations; 221009A is not binding for that minimum.")
    for role, p in res["per_sign_221009A"].items():
        L.append(f"  [{role}] {p['row_label']} ({p['row_id']}): sub {p['only_if_cap_alP_sub']:.10g} "
                 f"(~{p['only_if_cap_2sf']['sub']}), sup {p['only_if_cap_alP_sup']:.10g} "
                 f"(~{p['only_if_cap_2sf']['sup']}); this cell is 'onbeslist op de rand' "
                 f"(undecided at the edge) as a single-source only-if cap.")
        for aut in ("A+", "A-"):
            L.append(f"      {aut}: f>0 uses {p[aut]['f>0'][0]} (cap {p[aut]['f>0'][1]:.4f}); "
                     f"f<0 uses {p[aut]['f<0'][0]} (cap {p[aut]['f<0'][1]:.4f})")
    if "certificate_note" in res:
        L += ["", "Certificate:", "  " + res["certificate_note"]["text"]]
    for role in ("main", "sensitivity"):
        if role not in res:
            continue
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
            bind = p["binding_at_argmin"]
            L.append("      " + format_binding_line(bind))
            L.append("      h_i at argmin (a=l_P): " + ", ".join(
                f"{k} {v:.4g}" for k, v in p["h_at_argmin_a_eq_lP"].items()))
            # The a/l_P crossing of this grid's minimum is indicative of the grid only.
            L.append(f"      indicative only, not a bound on a: this grid's min reaches 1 at "
                     f"a/l_P = {p['a_over_lP_where_grid_min_reaches_1']:.6g}")
            if p["a_over_lP_above_which_certified_valt_af"] is None:
                L.append("      on this grid the certified lower bound cannot exceed 1 at any "
                         "a/l_P (grid_min <= margin); this is not a bound on a")
    return "\n".join(L) + "\n"
