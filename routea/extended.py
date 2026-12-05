"""Extended output: 20 grid points + the skeleton's toy point, closed form and deviation,
constants table, run metadata and SHA256SUMS. Separate from the byte-compatible
``ops_per_bit.csv``; nothing here changes that file.
"""

from __future__ import annotations

import csv
import hashlib
import io
import json
import platform
import subprocess
import sys
from pathlib import Path

from . import bounds
from .model import C, HBAR, LN2, PI, rate_per_bit_closed_form
from .sweep import Row, sweep

TOY_E = 100.0  # J,  python_toy_skeleton.py __main__ (E = 1e2)
TOY_L = 1.0  # m,  python_toy_skeleton.py __main__ (R = 1.0)

EXTENDED_HEADER = (
    "E_J",
    "L_m",
    "nu_ML_op_per_s",
    "I_max_bit",
    "rate_per_bit_op_per_s_per_bit",
    "closed_form_c_ln2_over_pi2_L",
    "rel_dev",
    "point",
)


def extended_rows() -> list[tuple[Row, float, float, str]]:
    """(row, closed_form, rel_dev, point) for the 20 grid points then the toy point."""
    out = []
    grid = sweep()
    toy = sweep((TOY_E,), (TOY_L,))
    for kind, rows in (("grid", grid), ("toy", toy)):
        for r in rows:
            closed = rate_per_bit_closed_form(r.L)
            out.append((r, closed, abs(r.rate_per_bit - closed) / abs(closed), kind))
    return out


def format_extended_csv() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(EXTENDED_HEADER)
    for r, closed, dev, kind in extended_rows():
        w.writerow([repr(float(v)) for v in (r.E, r.L, r.nu_ML, r.I_max, r.rate_per_bit, closed, dev)] + [kind])
    return buf.getvalue()


CONSTANTS_HEADER = ("name", "symbol", "value", "unit", "exact", "source", "note")


def constants_table() -> list[tuple]:
    rel = (HBAR - bounds.HBAR_EXACT) / bounds.HBAR_EXACT
    return [
        ("speed of light in vacuum", "c", repr(C), "m s^-1", "yes",
         "SI defining constant (SI 2019); same in CODATA 2018 and 2022", "measured invariant speed"),
        ("Planck constant", "h", repr(bounds.H), "J s", "yes",
         "SI defining constant (SI 2019); same in CODATA 2018 and 2022", ""),
        ("reduced Planck constant, exact", "hbar_exact", repr(bounds.HBAR_EXACT), "J s", "yes",
         "derived: h/(2 pi), exact", "CODATA prints 1.054 571 817...e-34"),
        ("reduced Planck constant, as in toy script", "hbar_repo", repr(HBAR), "J s", "no",
         "hard-coded in formalization/python_toy_skeleton.py (cites no year); 10-significant-figure rounding of h/(2 pi)",
         f"does NOT equal hbar_exact; relative difference (hbar_repo - hbar_exact)/hbar_exact = {rel!r}"),
        ("relative difference hbar_repo vs hbar_exact", "rel_diff_hbar", repr(rel), "1", "no",
         "computed", "cancels in nu_ML/I_max; affects nu_ML and I_max individually at the 6e-10 level"),
        ("Newtonian constant of gravitation", "G", repr(bounds.G), "m^3 kg^-1 s^-2", "no",
         "CODATA 2018 and 2022 recommended value 6.67430(15)e-11", "advisory checks only (regime, Planck units)"),
        ("natural logarithm of 2", "ln2", repr(LN2), "1", "n/a", "Python math.log(2)", ""),
        ("pi", "pi", repr(PI), "1", "n/a", "Python math.pi", ""),
    ]


def format_constants_csv() -> str:
    buf = io.StringIO()
    w = csv.writer(buf, lineterminator="\n")
    w.writerow(CONSTANTS_HEADER)
    w.writerows(constants_table())
    return buf.getvalue()


def _git(repo: Path, *args: str) -> str | None:
    try:
        p = subprocess.run(["git", "-C", str(repo), *args], capture_output=True, text=True, check=True)
        return p.stdout.strip()
    except (OSError, subprocess.CalledProcessError):
        return None


def metadata(repo_root: Path) -> dict:
    """Run metadata incl. repo HEAD and tree hash. NOT hash-stable (HEAD changes with every commit
    or ``git am``), therefore excluded from SHA256SUMS."""
    import matplotlib
    import numpy

    status = _git(repo_root, "status", "--porcelain")
    return {
        "repo_head": _git(repo_root, "rev-parse", "HEAD"),
        "repo_tree": _git(repo_root, "rev-parse", "HEAD^{tree}"),
        "repo_dirty": None if status is None else bool(status),
        "upstream_base": "9cb0ca3221d62212c2b5c138f74ee1b3d606469d",
        "python": platform.python_version(),
        "platform": platform.platform(),
        "matplotlib": matplotlib.__version__,
        "numpy": numpy.__version__,
        "argv": sys.argv[1:],
    }


def write_metadata(path: Path, repo_root: Path) -> None:
    Path(path).write_text(json.dumps(metadata(repo_root), indent=2, sort_keys=True) + "\n")


def write_sha256sums(outdir: Path, names: list[str]) -> Path:
    """``sha256sum -c`` compatible file for the given (hash-stable) outputs."""
    outdir = Path(outdir)
    lines = [f"{hashlib.sha256((outdir / n).read_bytes()).hexdigest()}  {n}" for n in sorted(names)]
    path = outdir / "SHA256SUMS"
    path.write_text("\n".join(lines) + "\n")
    return path
