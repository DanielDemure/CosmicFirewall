"""Pinned n=128 values for the R26 sensitivity set (221009A = LHAASO Tab. I, ML (Calibrated)).

One run of the official grid (N_GRID = 128) with ``source_set="r26"`` (~8 s). Marked
``slow``; skip with ``pytest -m "not slow"``.

Tolerance, the same as tests/test_modea_n128_pins.py:
    PIN_RTOL = 1e-12, PIN_ATOL = 1e-15 via pytest.approx(rel=, abs=).
Verdict strings are compared exactly.

The pinned values were computed on this commit's parent (9c1f495f) code by
``python -m modea run --source-set r26 --n-grid 128``; they were not assumed equal to
the main set's. Result: grid_min, margin, lower bounds and the argmin are bit-identical
to the main set (090902B binds for both automata), and only the 221009A h_i differ.
"""

import pytest

from modea import data as D
from modea import harness as H
from modea import nodal as N
from modea import statistic as S

PIN_RTOL = 1e-12
PIN_ATOL = 1e-15


def pin(value):
    return pytest.approx(value, rel=PIN_RTOL, abs=PIN_ATOL)


PIN_NODAL_BEST_MAX_ABS_F = 0.05249135562004051
PIN_MARGIN = {"a = l_P": 0.08137092438285047, "a = sqrt(3) l_P": 0.1409385752899422}
PIN_GRID_MIN = {
    "A+": {"a = l_P": 0.009438413354386659, "a = sqrt(3) l_P": 0.016347811472634286},
    "A-": {"a = l_P": 0.009291051610951815, "a = sqrt(3) l_P": 0.016092573445913208},
}
PIN_LOWER_BOUND = {
    "A+": {"a = l_P": -0.07193251102846382, "a = sqrt(3) l_P": -0.12459076381730791},
    "A-": {"a = l_P": -0.07207987277189866, "a = sqrt(3) l_P": -0.12484600184402898},
}
# h_i at the argmin (a = l_P) for R26. Only the 221009A entry differs from the main set.
PIN_H_ARGMIN_R26 = {
    "A+": {"080916C": 0.00818643225279114, "090510": 0.000537813273346684,
           "090902B": 0.009438413354386659, "090926A": 0.002124322105425634,
           "190114C": 0.008738527150725693, "221009A": 0.0075227305551103275},
    "A-": {"080916C": 0.008249451107919852, "090510": 0.00268824833633548,
           "090902B": 0.009291051610951815, "090926A": 0.0026500219030426435,
           "190114C": 0.009284386637706947, "221009A": 0.004816956344096578},
}
PIN_ARGMIN_QUATERNION = {
    "A+": [0.9490077213769493, -0.08896947387908899, 0.29656491293029663, 0.05931298258605933],
    "A-": [-0.6073925116857339, 0.7334551084506976, -0.17190354104313224, -0.2521251935299273],
}
MAIN_221009A_H = {"A+": 0.008275003610621362, "A-": 0.005298651978506237}


@pytest.mark.slow
def test_n128_r26_sensitivity_pins():
    res = H.run_all(n_grid=H.N_GRID, source_set="r26")
    assert H.N_GRID == 128
    assert "main" not in res and res["source_set"] == "r26"
    r = res["sensitivity"]
    assert r["row_label_221009A"] == D.LABEL_SENS_221009A
    ids = [s["row_id"] for s in r["sources"]]
    assert "R26" in ids and "R25" not in ids
    assert r["status"] == "evaluated"
    assert r["grid"]["n"] == 128 and r["grid"]["size"] == 8_586_756
    assert r["nodal_check"]["outcome"] == N.OUTCOME_NOT_FOUND
    assert r["nodal_check"]["best_max_abs_f"] == pin(PIN_NODAL_BEST_MAX_ABS_F)

    note = res["certificate_note"]
    assert note["informative"] is False
    assert "not informative" in note["text"] and "no positive certified lower bound" in note["text"]

    for aut in S.AUTOMATA:
        p = r["per_automaton"][aut]
        assert p["grid_min_at_a_eq_lP"] == pin(PIN_GRID_MIN[aut]["a = l_P"])
        assert p["margin_at_a_eq_lP"] == pin(PIN_MARGIN["a = l_P"])
        assert p["argmin_quaternion"] == pytest.approx(PIN_ARGMIN_QUATERNION[aut],
                                                       rel=PIN_RTOL, abs=PIN_ATOL)
        assert p["a_over_lP_above_which_certified_valt_af"] is None
        assert p["a_over_lP_where_grid_min_reaches_1"] == pin(1.0 / PIN_GRID_MIN[aut]["a = l_P"])
        assert [b["setting"] for b in p["branches"]] == ["a = l_P", "a = sqrt(3) l_P"]
        for b in p["branches"]:
            st = b["setting"]
            assert b["grid_min"] == pin(PIN_GRID_MIN[aut][st])
            assert b["margin"] == pin(PIN_MARGIN[st])
            assert b["lower_bound"] == pin(PIN_LOWER_BOUND[aut][st])
            assert b["verdict"] == "onbeslist"                  # exact literal string
        h = p["h_at_argmin_a_eq_lP"]
        assert set(h) == set(PIN_H_ARGMIN_R26[aut])
        for grb, val in PIN_H_ARGMIN_R26[aut].items():
            assert h[grb] == pin(val)
        # Binding source from this run's own h_i.
        bind = p["binding_at_argmin"]
        assert bind == H.binding_at_argmin(h)
        assert bind["binding"] == "090902B"
        by = {o["grb"]: o for o in bind["others"]}
        assert by["190114C"]["near_co_binding"] is (aut == "A-")
        assert by["221009A"]["near_co_binding"] is False
        # R26 changes only the 221009A h_i relative to the main set (R25).
        assert h["221009A"] < MAIN_221009A_H[aut]
