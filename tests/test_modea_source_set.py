"""Fast tests for ``--source-set`` (R26 sensitivity selectable from the CLI)."""

import json

import pytest

from modea import data as D
from modea import harness as H
from modea.cli import main as cli_main


def _run(tmp_path, n, source_set):
    assert cli_main(["run", "--outdir", str(tmp_path), "--n-grid", str(n),
                     "--source-set", source_set]) == 0
    return (json.loads((tmp_path / "mode_a_result.json").read_text()),
            (tmp_path / "mode_a_report.txt").read_text())


def test_r26_only_has_only_sensitivity_with_r26_row(tmp_path):
    res, txt = _run(tmp_path, 8, "r26")
    assert "main" not in res and res["source_set"] == "r26"
    ids = [s["row_id"] for s in res["sensitivity"]["sources"]]
    assert "R26" in ids and "R25" not in ids
    assert res["sensitivity"]["row_label_221009A"] == D.LABEL_SENS_221009A
    # (the per-sign 221009A caps section always lists both rows; the evaluated blocks do not)
    assert "\n[sensitivity] 221009A row:" in txt and "\n[main] 221009A row:" not in txt
    assert "221009A (R26)" in txt


def test_main_only_has_only_main_with_r25_row(tmp_path):
    res, txt = _run(tmp_path, 8, "main")
    assert "sensitivity" not in res and res["source_set"] == "main"
    ids = [s["row_id"] for s in res["main"]["sources"]]
    assert "R25" in ids and "R26" not in ids
    assert "\n[main] 221009A row:" in txt and "\n[sensitivity] 221009A row:" not in txt


def test_both_is_default_and_equals_union_of_single_runs(tmp_path):
    both = H.run_all(n_grid=8)
    assert "source_set" not in both
    main = H.run_all(n_grid=8, source_set="main")
    r26 = H.run_all(n_grid=8, source_set="r26")
    assert both["main"] == main["main"]
    assert both["sensitivity"] == r26["sensitivity"]
    # the two sets differ only in the 221009A row
    ids_m = [s["row_id"] for s in both["main"]["sources"]]
    ids_s = [s["row_id"] for s in both["sensitivity"]["sources"]]
    assert [a for a, b in zip(ids_m, ids_s) if a != b] == ["R25"]


def test_bad_source_set_rejected():
    with pytest.raises(ValueError):
        H.run_all(n_grid=4, source_set="nonsense")
