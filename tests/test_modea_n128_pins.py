"""Pinned n=128 real-data values (Edsger risk 4).

This test re-runs the official grid (N_GRID = 128, 8_586_756 rotations) on the
primary source set and the 221009A sensitivity row, and checks the recorded
numbers. It is marked ``slow`` (~16 s on this box). It is included in a plain
``pytest`` run; skip it with ``pytest -m "not slow"``.

Tolerance (explicit, documented):
    PIN_RTOL = 1e-12
    PIN_ATOL = 1e-15
applied through ``pytest.approx(..., rel=PIN_RTOL, abs=PIN_ATOL)``.

Rationale: the grid minimum, the margin and the nodal search are deterministic
on a fixed grid, a closed-form Lipschitz constant and a fixed-seed start set.
A relative 1e-12 (with a 1e-15 absolute floor for values near zero) is tight
enough to catch a change of grid, bound, sign convention or search, and loose
enough not to fail on last-bit platform noise in float64. Verdict strings are
compared exactly. The same tolerance is used for every pinned float in this
file.

The pinned numbers are the values produced by commit 18f72180 at n=128 (the
four-commit series Edsger verified). Derived binding labels are checked
against those same computed h_i, not against a hard-coded prose claim.
"""

import pytest

from modea import data as D
from modea import harness as H
from modea import nodal as N
from modea import statistic as S

PIN_RTOL = 1e-12
PIN_ATOL = 1e-15


def pin(value):
    """pytest.approx with the documented pin tolerance."""
    return pytest.approx(value, rel=PIN_RTOL, abs=PIN_ATOL)


# Main-set (and sensitivity-set) values at n=128, a/l_P branches, from 18f72180.
PIN_NODAL_BEST_MAX_ABS_F = 0.05249135562004051
PIN_MARGIN = {
    "a = l_P": 0.08137092438285047,
    "a = sqrt(3) l_P": 0.1409385752899422,
}
PIN_GRID_MIN = {
    "A+": {"a = l_P": 0.009438413354386659, "a = sqrt(3) l_P": 0.016347811472634286},
    "A-": {"a = l_P": 0.009291051610951815, "a = sqrt(3) l_P": 0.016092573445913208},
}
PIN_LOWER_BOUND = {
    "A+": {"a = l_P": -0.07193251102846382, "a = sqrt(3) l_P": -0.12459076381730791},
    "A-": {"a = l_P": -0.07207987277189866, "a = sqrt(3) l_P": -0.12484600184402898},
}
PIN_H_ARGMIN_MAIN = {
    "A+": {"080916C": 0.00818643225279114, "090510": 0.000537813273346684,
           "090902B": 0.009438413354386659, "090926A": 0.002124322105425634,
           "190114C": 0.008738527150725693, "221009A": 0.008275003610621362},
    "A-": {"080916C": 0.008249451107919852, "090510": 0.00268824833633548,
           "090902B": 0.009291051610951815, "090926A": 0.0026500219030426435,
           "190114C": 0.009284386637706947, "221009A": 0.005298651978506237},
}


@pytest.mark.slow
def test_n128_real_data_pins():
    res = H.run_all(n_grid=H.N_GRID)
    assert H.N_GRID == 128

    # Certificate sentence (risk 1): not informative at n=128; per-branch grid_min.
    note = res["certificate_note"]
    assert note["informative"] is False
    assert note["n_grid"] == 128
    assert "not informative" in note["text"]
    assert "no positive certified lower bound" in note["text"]
    assert "At a = l_P, grid_min is" in note["text"]
    assert "At a = sqrt(3) l_P, grid_min is" in note["text"]
    assert "~1%" in note["text"] and "~2%" in note["text"]
    assert "upper bound on the true min_R h(R)" in note["text"]
    assert "far below 1" in note["text"]
    assert "No bound on a/l_P is claimed." in note["text"]
    # do not treat the grid crossing as a bound on a
    assert "n >" not in note["text"] and "1e3" not in note["text"]

    for role in ("main", "sensitivity"):
        r = res[role]
        assert r["status"] == "evaluated"
        assert r["nodal_check"]["outcome"] == N.OUTCOME_NOT_FOUND
        assert r["nodal_check"]["best_max_abs_f"] == pin(PIN_NODAL_BEST_MAX_ABS_F)
        assert r["grid"]["n"] == 128
        for aut in S.AUTOMATA:
            p = r["per_automaton"][aut]
            assert p["margin_at_a_eq_lP"] == pin(PIN_MARGIN["a = l_P"])
            assert p["grid_min_at_a_eq_lP"] == pin(PIN_GRID_MIN[aut]["a = l_P"])
            for b in p["branches"]:
                setting = b["setting"]
                assert b["grid_min"] == pin(PIN_GRID_MIN[aut][setting])
                assert b["margin"] == pin(PIN_MARGIN[setting])
                assert b["lower_bound"] == pin(PIN_LOWER_BOUND[aut][setting])
                assert b["verdict"] == S.VERDICT_UNDECIDED
                assert b["lower_bound"] == pytest.approx(b["grid_min"] - b["margin"],
                                                         rel=PIN_RTOL, abs=PIN_ATOL)
            # Binding source (risk 3), derived from this run's h_i.
            h = p["h_at_argmin_a_eq_lP"]
            if role == "main":
                for grb, val in PIN_H_ARGMIN_MAIN[aut].items():
                    assert h[grb] == pin(val)
            bind = p["binding_at_argmin"]
            assert bind == H.binding_at_argmin(h)
            assert bind["binding"] == "090902B"
            by = {o["grb"]: o for o in bind["others"]}
            if aut == "A+":
                assert by["190114C"]["near_co_binding"] is False
                assert by["190114C"]["fraction_below_binding"] == pin(
                    (h["090902B"] - h["190114C"]) / h["090902B"])
            else:
                assert by["190114C"]["near_co_binding"] is True
            assert by["221009A"]["near_co_binding"] is False

    # 221009A wording stays scoped to that source's only-if cap.
    scope = res["disclosure"]["grb_221009A_status_scope"]
    assert "only to the only-if cap of GRB 221009A" in scope
    assert "not the binding source" in scope
    txt = H.render_text(res)
    assert "this cell is 'onbeslist op de rand' (undecided at the edge) as a single-source only-if cap" in txt
    assert "indicative only, not a bound on a" in txt
    assert res["main"]["row_label_221009A"] == D.LABEL_MAIN_221009A
    assert res["sensitivity"]["row_label_221009A"] == D.LABEL_SENS_221009A
