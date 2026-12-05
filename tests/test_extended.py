"""Extended output: toy point, closed form column, constants table, metadata, SHA256SUMS."""

import csv
import io
import json
import subprocess
import sys

import pytest

from routea import bounds, cli, extended, model, sweep

from conftest import ORIG_CSV, REPO_ROOT

RTOL = 1e-12


def _rows():
    return list(csv.DictReader(io.StringIO(extended.format_extended_csv())))


def test_extended_has_20_grid_rows_plus_toy_point():
    rows = _rows()
    assert len(rows) == 21
    assert [r["point"] for r in rows] == ["grid"] * 20 + ["toy"]
    toy = rows[-1]
    assert float(toy["E_J"]) == 100.0 and float(toy["L_m"]) == 1.0
    # the toy point is NOT in the 20-row grid, and must not leak into the byte-compatible CSV
    assert not any(float(r["E_J"]) == 100.0 for r in rows[:20])
    assert not any(r.E == 100.0 for r in sweep.read_csv(ORIG_CSV))


def test_extended_header_and_columns():
    assert tuple(_rows()[0].keys()) == extended.EXTENDED_HEADER


def test_extended_grid_rows_match_reproduced_csv_values():
    ref = sweep.read_csv(ORIG_CSV)
    for row, r in zip(_rows()[:20], ref):
        assert float(row["E_J"]) == r.E and float(row["L_m"]) == r.L
        assert float(row["nu_ML_op_per_s"]) == r.nu_ML
        assert float(row["I_max_bit"]) == r.I_max
        assert float(row["rate_per_bit_op_per_s_per_bit"]) == r.rate_per_bit


def test_quotient_vs_closed_form_per_point():
    for row in _rows():
        q = float(row["nu_ML_op_per_s"]) / float(row["I_max_bit"])
        closed = model.C * model.LN2 / (model.PI**2 * float(row["L_m"]))
        assert q == pytest.approx(closed, rel=RTOL)
        assert float(row["closed_form_c_ln2_over_pi2_L"]) == pytest.approx(closed, rel=RTOL)
        assert float(row["rel_dev"]) <= RTOL
        assert float(row["rel_dev"]) == pytest.approx(abs(q - closed) / closed, abs=1e-15)


def test_toy_point_values():
    toy = _rows()[-1]
    assert float(toy["rate_per_bit_op_per_s_per_bit"]) == pytest.approx(model.C * model.LN2 / model.PI**2, rel=RTOL)
    assert float(toy["nu_ML_op_per_s"]) == pytest.approx(2 * 100.0 / (model.PI * model.HBAR), rel=RTOL)


def test_constants_table_contents():
    rows = list(csv.DictReader(io.StringIO(extended.format_constants_csv())))
    by = {r["symbol"]: r for r in rows}
    assert tuple(rows[0].keys()) == extended.CONSTANTS_HEADER
    assert float(by["c"]["value"]) == 299792458.0 and by["c"]["exact"] == "yes"
    assert float(by["h"]["value"]) == 6.62607015e-34 and by["h"]["exact"] == "yes"
    assert float(by["hbar_repo"]["value"]) == 1.054571817e-34 == model.HBAR
    assert by["hbar_repo"]["exact"] == "no"
    assert "does NOT equal hbar_exact" in by["hbar_repo"]["note"]
    assert float(by["hbar_exact"]["value"]) == pytest.approx(6.62607015e-34 / (2 * model.PI), rel=1e-15)
    rel = float(by["rel_diff_hbar"]["value"])
    assert abs(rel) == pytest.approx(6.127e-10, rel=1e-3)
    assert all(r["source"] for r in rows)


def test_hbar_repo_is_not_the_exact_value():
    rel = abs(model.HBAR - bounds.HBAR_EXACT) / bounds.HBAR_EXACT
    assert 6.1e-10 < rel < 6.2e-10


def test_reproduce_writes_checksums_and_metadata(tmp_path):
    assert cli.main(["reproduce", "--outdir", str(tmp_path), "--pdf", "--strict"]) == 0
    p = subprocess.run(["sha256sum", "-c", "SHA256SUMS"], cwd=tmp_path, capture_output=True, text=True)
    assert p.returncode == 0, p.stdout + p.stderr
    listed = {ln.split("  ")[1] for ln in (tmp_path / "SHA256SUMS").read_text().splitlines()}
    assert "metadata.json" not in listed and "SHA256SUMS" not in listed
    assert {"ops_per_bit.csv", "ops_per_bit_extended.csv", "constants.csv", "ops_per_bit_plot.png"} <= listed
    meta = json.loads((tmp_path / "metadata.json").read_text())
    assert meta["upstream_base"].startswith("9cb0ca3")
    assert meta["matplotlib"] and meta["python"].count(".") == 2
    # inside a git work tree head and tree are 40-hex; outside git they are None
    for k in ("repo_head", "repo_tree"):
        assert meta[k] is None or len(meta[k]) == 40
