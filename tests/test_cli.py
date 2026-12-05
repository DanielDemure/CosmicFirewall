"""CLI smoke tests (in-process via main(), plus one subprocess for ``python -m``)."""

import subprocess
import sys

import pytest

from routea import cli

from conftest import ORIG_CSV, REPO_ROOT


def test_reproduce_ok(tmp_path, capsys):
    rc = cli.main(["reproduce", "--outdir", str(tmp_path), "--strict"])
    out = capsys.readouterr().out
    assert rc == 0
    assert "max abs error:        0.000e+00" in out
    assert "-> OK" in out
    assert (tmp_path / "ops_per_bit.csv").read_bytes() == ORIG_CSV.read_bytes()
    assert (tmp_path / "ops_per_bit_plot.png").stat().st_size > 10_000


def test_sweep_custom_grid_writes_files(tmp_path):
    csv_p, png_p = tmp_path / "s.csv", tmp_path / "s.png"
    rc = cli.main(["sweep", "--E", "1", "10", "--R-logspace", "-3", "0", "4", "--csv", str(csv_p), "--png", str(png_p)])
    assert rc == 0
    lines = csv_p.read_text().splitlines()
    assert len(lines) == 1 + 2 * 4
    assert png_p.exists()


def test_sweep_prints_csv_to_stdout(capsys):
    assert cli.main(["sweep", "--E", "1.0", "--R", "1.0"]) == 0
    assert capsys.readouterr().out.startswith("E,R,ops,bits,ops_per_bit\n1.0,1.0,")


def test_compare_exit_codes(tmp_path):
    bad = tmp_path / "bad.csv"
    text = ORIG_CSV.read_text().replace("21054572.054873835", "21054573.054873835", 1)
    bad.write_text(text)
    assert cli.main(["compare", str(ORIG_CSV), str(ORIG_CSV)]) == 0
    assert cli.main(["compare", str(bad), str(ORIG_CSV)]) == 1
    assert cli.main(["compare", str(bad), str(ORIG_CSV), "--rtol", "1e-6"]) == 0


def test_regime_table(capsys):
    assert cli.main(["regime"]) == 0
    lines = capsys.readouterr().out.splitlines()
    assert lines[0].startswith("E_J,R_m,bits")
    assert len(lines) == 21


def test_no_command_is_an_error():
    with pytest.raises(SystemExit):
        cli.main([])


def test_python_dash_m_entry_point(tmp_path):
    p = subprocess.run(
        [sys.executable, "-m", "routea", "reproduce", "--outdir", str(tmp_path)],
        cwd=REPO_ROOT, capture_output=True, text=True,
    )
    assert p.returncode == 0, p.stderr
    assert "-> OK" in p.stdout
