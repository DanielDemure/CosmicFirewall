"""``python -m modea run --outdir DIR [--n-grid N] [--source-set both|main|r26]`` (local only; writes JSON + text)."""

from __future__ import annotations

import argparse
import json
from pathlib import Path

from . import harness as H


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(prog="modea")
    sub = ap.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run mode (a) on the primary set and the 221009A sensitivity row")
    r.add_argument("--outdir", required=True, type=Path)
    r.add_argument("--n-grid", type=int, default=H.N_GRID)
    r.add_argument("--source-set", choices=H.SOURCE_SETS, default="both",
                   help="both (default): main set and R26 sensitivity; main: is_primary set only "
                        "(221009A = R25); r26: sensitivity set only (221009A = R26)")
    args = ap.parse_args(argv)
    res = H.run_all(n_grid=args.n_grid, source_set=args.source_set)
    args.outdir.mkdir(parents=True, exist_ok=True)
    (args.outdir / "mode_a_result.json").write_text(json.dumps(res, indent=2, sort_keys=True) + "\n")
    txt = H.render_text(res)
    (args.outdir / "mode_a_report.txt").write_text(txt)
    print(txt, end="")
    return 0
