"""Two independent runs (fresh processes, different cwd/TZ/locale/env) give identical files."""

import hashlib
import os
import subprocess
import sys

from conftest import REPO_ROOT


def _run(outdir, cwd, extra_env):
    env = {k: v for k, v in os.environ.items() if k not in ("PYTHONHASHSEED",)}
    env.update(extra_env)
    env["PYTHONPATH"] = str(REPO_ROOT)
    subprocess.run(
        [sys.executable, "-m", "routea", "reproduce", "--outdir", str(outdir), "--pdf"],
        cwd=cwd, env=env, check=True, capture_output=True, text=True,
    )
    # metadata.json holds git HEAD / argv / platform and is deliberately not hash-stable
    return {p.name: hashlib.sha256(p.read_bytes()).hexdigest()
            for p in sorted(outdir.iterdir()) if p.name != "metadata.json"}


def test_two_runs_identical_across_environments(tmp_path):
    a = _run(tmp_path / "a", tmp_path, {"TZ": "UTC", "PYTHONHASHSEED": "1", "LC_ALL": "C", "SOURCE_DATE_EPOCH": "0"})
    other = tmp_path / "elsewhere"
    other.mkdir()
    b = _run(tmp_path / "b", other, {"TZ": "Asia/Tokyo", "LC_ALL": "C.UTF-8", "SOURCE_DATE_EPOCH": "1700000000"})
    assert set(a) == {"ops_per_bit.csv", "ops_per_bit_plot.png", "ops_per_bit_plot.pdf",
                      "ops_per_bit_plot_units.png", "ops_per_bit.units.json",
                      "ops_per_bit_extended.csv", "constants.csv", "SHA256SUMS"}
    assert a == b


def test_in_process_runs_identical(tmp_path):
    from routea import plot, sweep

    hashes = []
    for i in range(2):
        rows = sweep.sweep()
        d = tmp_path / str(i)
        sweep.write_csv(rows, d / "x.csv")
        plot.save(rows, png=d / "x.png", pdf=d / "x.pdf")
        hashes.append({p.name: hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(d.iterdir())})
    assert hashes[0] == hashes[1]


def test_pdf_has_no_creation_date(tmp_path):
    from routea import plot, sweep

    pdf = tmp_path / "x.pdf"
    plot.save(sweep.sweep(), pdf=pdf)
    assert b"/CreationDate" not in pdf.read_bytes()
