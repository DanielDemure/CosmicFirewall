"""Mode (a) harness on the real table: inputs, row swap, labels, disclosure, refusals."""

import json
import math
import subprocess
import sys
from dataclasses import replace

import numpy as np
import pytest

from modea import data as D
from modea import harness as H
from modea import nodal as N
from modea import statistic as S
from modea.cli import main as cli_main

N_TEST = 8  # small grid for tests; the real-data run uses H.N_GRID (fixed in advance)


@pytest.fixture(scope="module")
def rows():
    return D.read_rows()


def test_pinned_inputs_unchanged(tmp_path):
    assert D.sha256_file(D.BOUNDS_CSV) == D.BOUNDS_CSV_SHA256
    assert D.sha256_file(D.ROOT / "review" / "curie" / "GRB_LIV_SOURCES.csv") == \
        "cc6755c3d814a94ecd2195e625ddb814f76779c96e74544213d972c8257e673d"
    out = tmp_path / "regen.csv"
    subprocess.run([sys.executable, str(D.ROOT / "review" / "noether" / "grb_to_qca.py"),
                    "--output", str(out)], check=True, capture_output=True)
    assert D.sha256_file(out) == D.BOUNDS_CSV_SHA256


def test_bounds_match_converted_columns(rows):
    for rid in D.primary_row_ids(rows) + [D.ROW_SENS_221009A]:
        s = D.source_from_row(rows[rid])
        r = rows[rid]
        assert math.sqrt(3) * s.b_sub == pytest.approx(float(r["bound_alP_abszeta_Aplus_zeta_pos_sub"]), rel=1e-9)
        assert math.sqrt(3) * s.b_sup == pytest.approx(float(r["bound_alP_abszeta_Aplus_zeta_neg_sup"]), rel=1e-9)
        assert np.linalg.norm(s.k_hat) == pytest.approx(1.0, abs=1e-9)


def test_main_set_and_label(rows):
    src = D.main_sources(rows)
    assert [s.row_id for s in src] == ["R13", "R14", "R15", "R16", "R28", "R25"]
    assert len({s.grb for s in src}) == 6
    lab = [s.row_label for s in src if s.grb == "221009A"]
    assert lab == ["LHAASO Tab. I, ML (MINOS)"]


def test_221009A_caps(rows):
    p = H.per_sign_221009A(rows)
    assert p["main"]["only_if_cap_alP_sub"] == pytest.approx(1.097560976, rel=1e-9)
    assert p["main"]["only_if_cap_alP_sup"] == pytest.approx(0.9977827051, rel=1e-9)
    assert p["main"]["only_if_cap_2sf"] == {"sub": 1.1, "sup": 1.0}
    assert p["sensitivity"]["only_if_cap_2sf"] == {"sub": 1.0, "sup": 1.1}


def test_row_swap_swaps_exactly_the_two_bounds(rows):
    """Edsger: MINOS <-> Calibrated swaps b_sub and b_sup of 221009A and changes nothing else."""
    main, sens = D.main_sources(rows), D.sensitivity_sources(rows)
    assert len(main) == len(sens)
    for m, s in zip(main, sens):
        if m.grb != "221009A":
            assert m == s
            continue
        assert (s.b_sub, s.b_sup) == (m.b_sup, m.b_sub)
        assert s.k_hat == m.k_hat
        assert (m.row_id, s.row_id) == ("R25", "R26")
        assert replace(s, row_id=m.row_id, row_label=m.row_label, b_sub=m.b_sub, b_sup=m.b_sup) == m
    # consequence: A+ on the sensitivity set == A- on the main set for 221009A's own term
    rng = np.random.default_rng(9)
    from modea import geometry as G
    r = G.random_rotations(rng, 2000)
    i = [x.grb for x in main].index("221009A")
    assert np.allclose(S.h_per_source(r, sens, "A+")[:, i], S.h_per_source(r, main, "A-")[:, i])
    assert S.margin(main, N_TEST) == S.margin(sens, N_TEST)  # min(b_sub, b_sup) is swap-invariant


def test_refuse_fewer_than_four_sources(rows):
    out = H.run_sources(D.main_sources(rows)[:3], n_grid=N_TEST)
    assert out["status"] == "refused" and "fewer than 4" in out["reason"]


def test_refuse_when_nodal_rotation_found(rows):
    """Four real directions placed on nodal planes by construction -> refused."""
    from modea import geometry as G
    rng = np.random.default_rng(21)
    r0 = G.random_rotations(rng, 1)[0]
    u = rng.normal(size=(4, 3))
    for j in range(4):
        u[j, j % 3] = 0.0
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    k = u @ r0.T
    src = [S.Source(f"P{j}", "T", "t", tuple(float(x) for x in k[j]), 0.1, 0.1) for j in range(4)]
    out = H.run_sources(src, n_grid=N_TEST)
    assert out["status"] == "refused" and out["nodal_check"]["outcome"] == N.OUTCOME_FOUND


def test_run_all_structure_and_disclosure(tmp_path):
    assert cli_main(["run", "--outdir", str(tmp_path), "--n-grid", str(N_TEST)]) == 0
    res = json.loads((tmp_path / "mode_a_result.json").read_text())
    txt = (tmp_path / "mode_a_report.txt").read_text()
    d = res["disclosure"]
    assert d["row_221009A_main"] == "LHAASO Tab. I, ML (MINOS)"
    assert d["row_221009A_sensitivity"] == "LHAASO Tab. I, ML (Calibrated)"
    assert d["row_chosen_after_both_rows_known"] is True
    assert d["significant_figures_of_221009A_limits"] == 2
    assert "onbeslist op de rand" in d["grb_221009A_status"]
    assert "only-if cap of GRB 221009A" in d["grb_221009A_status_scope"]
    assert "not the binding source" in d["grb_221009A_status_scope"]
    assert res["main"]["row_label_221009A"] == "LHAASO Tab. I, ML (MINOS)"
    assert "LHAASO Tab. I, ML (MINOS)" in txt
    assert "apply only to this one source's only-if cap" in txt
    assert "Certificate:" in txt
    assert "not a bound on a" in txt
    assert "No bound on a/l_P is claimed." in txt
    for bad in ("just ruled out", "just allowed", "net uitgesloten", "net toegestaan"):
        assert bad not in txt.lower()
    for role in ("main", "sensitivity"):
        r = res[role]
        assert r["status"] == "evaluated"
        assert r["nodal_check"]["outcome"] == N.OUTCOME_NOT_FOUND
        for aut in S.AUTOMATA:
            for b in r["per_automaton"][aut]["branches"]:
                assert b["verdict"] in (S.VERDICT_RULED_OUT, S.VERDICT_UNDECIDED)
                assert (b["verdict"] == S.VERDICT_RULED_OUT) == (b["lower_bound"] > 1.0)
                assert b["lower_bound"] == pytest.approx(b["grid_min"] - b["margin"], rel=1e-12)


def test_output_is_deterministic(tmp_path):
    a, b = tmp_path / "a", tmp_path / "b"
    cli_main(["run", "--outdir", str(a), "--n-grid", "4"])
    cli_main(["run", "--outdir", str(b), "--n-grid", "4"])
    for name in ("mode_a_result.json", "mode_a_report.txt"):
        assert (a / name).read_bytes() == (b / name).read_bytes()

# Recorded h_i at the n=128 argmin of the main set (a = l_P). Used only to test
# that binding_at_argmin is derived from the values; the slow test re-checks
# that a fresh n=128 run still produces these h_i.
H_ARGMIN_N128_MAIN = {
    "A+": {"080916C": 0.00818643225279114, "090510": 0.000537813273346684,
           "090902B": 0.009438413354386659, "090926A": 0.002124322105425634,
           "190114C": 0.008738527150725693, "221009A": 0.008275003610621362},
    "A-": {"080916C": 0.008249451107919852, "090510": 0.00268824833633548,
           "090902B": 0.009291051610951815, "090926A": 0.0026500219030426435,
           "190114C": 0.009284386637706947, "221009A": 0.005298651978506237},
}


def test_binding_derived_from_h_i():
    """090902B is binding for both automata; 190114C is near-co-binding only for A-."""
    ap = H.binding_at_argmin(H_ARGMIN_N128_MAIN["A+"])
    am = H.binding_at_argmin(H_ARGMIN_N128_MAIN["A-"])
    assert ap["binding"] == am["binding"] == "090902B"
    by_ap = {o["grb"]: o for o in ap["others"]}
    by_am = {o["grb"]: o for o in am["others"]}
    assert by_ap["190114C"]["fraction_below_binding"] == pytest.approx(0.074153, rel=1e-4)
    assert by_ap["190114C"]["near_co_binding"] is False
    assert by_am["190114C"]["fraction_below_binding"] == pytest.approx(7.1735e-4, rel=1e-3)
    assert by_am["190114C"]["near_co_binding"] is True
    assert by_ap["221009A"]["near_co_binding"] is False
    assert by_am["221009A"]["near_co_binding"] is False
    line_ap = H.format_binding_line(ap)
    line_am = H.format_binding_line(am)
    assert "binding source at argmin (a=l_P): 090902B" in line_ap
    assert "190114C is 7.4% lower" in line_ap
    assert "221009A" in line_ap and "not binding for the minimum over orientations" in line_ap
    assert "190114C is near-co-binding" in line_am
    assert "not binding for the minimum over orientations" in line_am


def test_certificate_note_scoped_and_per_branch(tmp_path):
    """The certificate sentence reports grid_min per a/l_P branch; 221009A wording is scoped."""
    assert cli_main(["run", "--outdir", str(tmp_path), "--n-grid", str(N_TEST)]) == 0
    res = json.loads((tmp_path / "mode_a_result.json").read_text())
    txt = (tmp_path / "mode_a_report.txt").read_text()
    note = res["certificate_note"]
    assert note["informative"] is False
    assert "no positive certified lower bound" in note["text"]
    assert "At a = l_P, grid_min is" in note["text"]
    assert "At a = sqrt(3) l_P, grid_min is" in note["text"]
    assert "No bound on a/l_P is claimed." in note["text"]
    assert note["text"] in txt
    # the edge phrase appears only as a 221009A only-if-cap statement
    assert "this cell is 'onbeslist op de rand' (undecided at the edge) as a single-source only-if cap" in txt
    # multi-source verdicts are plain 'onbeslist', never 'onbeslist op de rand'
    for role in ("main", "sensitivity"):
        for aut in S.AUTOMATA:
            for b in res[role]["per_automaton"][aut]["branches"]:
                assert b["verdict"] == S.VERDICT_UNDECIDED
    assert txt.count("op de rand") == txt.lower().count("undecided at the edge")
