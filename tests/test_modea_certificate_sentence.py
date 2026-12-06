"""Fast guard for the certificate sentence (not marked slow).

The harness reports that the Lipschitz certificate is "not informative" at n=128
(margin > grid_min, so no positive certified lower bound). Before this file that exact
phrase was only guarded by the slow n=128 pin; inverting or deleting it left the fast
suite green. These tests check:

* a real (cheap, n=8) run: JSON note and text report contain the "not informative"
  sentence and "no positive certified lower bound", and never "is informative";
* the render/note function on a fixture, in both directions: margin > grid_min
  (lower bound <= 0) gives the "not informative" sentence, and every lower bound > 0
  gives the "is informative" sentence without "not informative";
* the switch is exactly "all lower bounds > 0" (a bound of exactly 0 is not informative;
  one non-positive branch is enough to stay not informative).
"""

import copy
import json

import pytest

from modea import harness as H
from modea.cli import main as cli_main

NOT_INFORMATIVE = "the Lipschitz certificate is not informative"
INFORMATIVE = "the Lipschitz certificate is informative"
NO_LB = "no positive certified lower bound"
# Literal on purpose (not S.VERDICT_UNDECIDED): a changed verdict string must fail here.
VERDICT_SENTENCE = "The verdict 'onbeslist' remains rigorously supported"
RULED_OUT = "valt af"


def _branch(setting, grid_min, margin):
    return {"setting": setting, "grid_min": grid_min, "margin": margin,
            "lower_bound": grid_min - margin}


def _fixture_run(*, margin=(0.08, 0.14), grid_min=(0.009, 0.016)):
    """Minimal evaluated run with the keys certificate_note reads (A+, A-; both a settings)."""
    def per(g1, g3):
        return {"margin_at_a_eq_lP": margin[0],
                "branches": [_branch("a = l_P", g1, margin[0]),
                             _branch("a = sqrt(3) l_P", g3, margin[1])]}
    return {"status": "evaluated", "grid": {"n": 128},
            "per_automaton": {"A+": per(grid_min[0], grid_min[1]),
                              "A-": per(grid_min[0] * 0.99, grid_min[1] * 0.99)}}


def test_fixture_margin_above_grid_min_is_not_informative():
    note = H.certificate_note(_fixture_run())
    assert note["informative"] is False
    assert NOT_INFORMATIVE in note["text"]
    assert NO_LB in note["text"]
    assert INFORMATIVE not in note["text"]
    assert "No bound on a/l_P is claimed." in note["text"]
    assert VERDICT_SENTENCE in note["text"]
    assert RULED_OUT not in note["text"]


def test_fixture_informative_when_all_lower_bounds_positive():
    note = H.certificate_note(_fixture_run(margin=(0.001, 0.002), grid_min=(0.5, 0.9)))
    assert note["informative"] is True
    assert note["text"].startswith("At n=128 the Lipschitz certificate is informative")
    assert "not informative" not in note["text"]
    assert NO_LB not in note["text"]


def test_fixture_switch_is_exactly_all_lower_bounds_positive():
    run = _fixture_run(margin=(0.001, 0.002), grid_min=(0.5, 0.9))
    assert H.certificate_note(run)["informative"] is True
    for aut in ("A+", "A-"):
        for i in (0, 1):
            bad = copy.deepcopy(run)
            b = bad["per_automaton"][aut]["branches"][i]
            b["lower_bound"] = 0.0          # exactly 0 is not "> 0"
            note = H.certificate_note(bad)
            assert note["informative"] is False
            assert NOT_INFORMATIVE in note["text"]
            b["lower_bound"] = -1e-9
            assert H.certificate_note(bad)["informative"] is False


def test_refused_run_is_not_informative():
    note = H.certificate_note({"status": "refused"})
    assert note["informative"] is False and note["text"] == "not evaluated"


@pytest.mark.parametrize("source_set", ["both", "main", "r26"])
def test_cheap_real_run_json_and_report_carry_sentence(tmp_path, source_set):
    assert cli_main(["run", "--outdir", str(tmp_path), "--n-grid", "8",
                     "--source-set", source_set]) == 0
    res = json.loads((tmp_path / "mode_a_result.json").read_text())
    txt = (tmp_path / "mode_a_report.txt").read_text()
    note = res["certificate_note"]
    assert note["informative"] is False
    assert NOT_INFORMATIVE in note["text"] and NO_LB in note["text"]
    assert INFORMATIVE not in note["text"]
    assert note["text"] in txt                      # report prints the same sentence
    assert "Certificate:" in txt and NOT_INFORMATIVE in txt
    assert "is informative" not in txt
    assert VERDICT_SENTENCE in note["text"] and VERDICT_SENTENCE in txt
    assert RULED_OUT not in note["text"]
    # JSON and report agree with the per-branch numbers (margin > grid_min everywhere)
    for role in [r for r in ("main", "sensitivity") if r in res]:
        for p in res[role]["per_automaton"].values():
            for b in p["branches"]:
                assert b["lower_bound"] <= 0 and b["margin"] > b["grid_min"]
