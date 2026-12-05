"""Command line interface: ``python -m routea <command>``."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path

from . import artifacts, extended, plot, regime, sweep

REPO_ROOT = Path(__file__).resolve().parent.parent
ORIG_CSV = REPO_ROOT / "formalization" / "ops_per_bit.csv"
ORIG_PNG = REPO_ROOT / "formalization" / "ops_per_bit_plot.png"
DEFAULT_RTOL = 1e-12
DEFAULT_ATOL = 0.0


def _sha256(path: Path) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def _grid(args):
    E = tuple(args.E) if args.E else sweep.DEFAULT_E
    R = tuple(args.R) if args.R else sweep.DEFAULT_R
    if args.E_logspace:
        lo, hi, n = args.E_logspace
        E = sweep.logspace(lo, hi, int(n))
    if args.R_logspace:
        lo, hi, n = args.R_logspace
        R = sweep.logspace(lo, hi, int(n))
    return E, R


def _add_grid_args(p):
    p.add_argument("--E", type=float, nargs="+", metavar="JOULE",
                   help="energies in J (default: the 4 values of the original CSV)")
    p.add_argument("--R", type=float, nargs="+", metavar="METRE",
                   help="radii in m (default: the 5 values of the original CSV)")
    p.add_argument("--E-logspace", type=float, nargs=3, metavar=("LO_EXP", "HI_EXP", "N"),
                   help="energies 10**e, e linearly spaced; overrides --E")
    p.add_argument("--R-logspace", type=float, nargs=3, metavar=("LO_EXP", "HI_EXP", "N"),
                   help="radii 10**e, e linearly spaced; overrides --R")


def cmd_sweep(args) -> int:
    E, R = _grid(args)
    rows = sweep.sweep(E, R)
    if args.csv:
        sweep.write_csv(rows, args.csv)
        print(f"wrote {args.csv} ({len(rows)} rows)")
    if args.png or args.pdf:
        plot.save(rows, png=args.png, pdf=args.pdf, units=args.units)
        for p in (args.png, args.pdf):
            if p:
                print(f"wrote {p}")
    if not (args.csv or args.png or args.pdf):
        sys.stdout.write(sweep.format_csv(rows))
    return 0


def cmd_reproduce(args) -> int:
    outdir = Path(args.outdir)
    rows = sweep.sweep()
    csv_path = outdir / "ops_per_bit.csv"
    png_path = outdir / "ops_per_bit_plot.png"
    sweep.write_csv(rows, csv_path)
    plot.save(rows, png=png_path, pdf=(outdir / "ops_per_bit_plot.pdf") if args.pdf else None)
    plot.save(rows, png=outdir / "ops_per_bit_plot_units.png", units=True)
    (outdir / "ops_per_bit.units.json").write_text(sweep.format_units_sidecar())
    (outdir / "ops_per_bit_extended.csv").write_text(extended.format_extended_csv())
    (outdir / "constants.csv").write_text(extended.format_constants_csv())
    extended.write_metadata(outdir / "metadata.json", REPO_ROOT)
    stable = [p.name for p in outdir.iterdir() if p.name not in ("metadata.json", "SHA256SUMS")]
    extended.write_sha256sums(outdir, stable)
    cmp_ = sweep.compare(sweep.read_csv(csv_path), sweep.read_csv(ORIG_CSV), args.rtol, args.atol)
    csv_identical = csv_path.read_bytes() == ORIG_CSV.read_bytes()
    png_identical = png_path.read_bytes() == ORIG_PNG.read_bytes()
    print(f"csv:  {csv_path}  sha256={_sha256(csv_path)}")
    print(f"png:  {png_path}  sha256={_sha256(png_path)}")
    print(f"rows compared:        {cmp_.n_rows}")
    print(f"max abs error:        {cmp_.max_abs_err:.3e}")
    print(f"max rel error:        {cmp_.max_rel_err:.3e}")
    print(f"tolerance:            rtol={cmp_.rtol:g} atol={cmp_.atol:g}  -> {'OK' if cmp_.ok else 'FAIL'}")
    print(f"csv byte-identical:   {csv_identical}")
    print(f"png byte-identical:   {png_identical}  (informational; depends on matplotlib version)")
    if not cmp_.ok:
        return 1
    if args.strict:
        errors = artifacts.strict_errors(csv_path, png_path)
        for msg in errors:
            print(f"strict: {msg}", file=sys.stderr)
        if errors:
            return 1
    return 0


def cmd_compare(args) -> int:
    c = sweep.compare(sweep.read_csv(args.new), sweep.read_csv(args.reference), args.rtol, args.atol)
    print(f"rows={c.n_rows} max_abs={c.max_abs_err:.3e} max_rel={c.max_rel_err:.3e} "
          f"rtol={c.rtol:g} atol={c.atol:g} -> {'OK' if c.ok else 'FAIL'}")
    return 0 if c.ok else 1


def cmd_regime(args) -> int:
    E, R = _grid(args)
    sys.stdout.write(regime.format_table(sweep.sweep(E, R)))
    return 0


def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="routea", description=__doc__)
    sub = p.add_subparsers(dest="command", required=True)

    s = sub.add_parser("sweep", help="evaluate the toy model on an (E, R) grid")
    _add_grid_args(s)
    s.add_argument("--csv", help="write CSV here (default: print to stdout)")
    s.add_argument("--png", help="write PNG plot here")
    s.add_argument("--pdf", help="write PDF plot here")
    s.add_argument("--units", action="store_true", help="put units in the plot axis labels")
    s.set_defaults(func=cmd_sweep)

    r = sub.add_parser("reproduce", help="regenerate the committed CSV/PNG and compare")
    r.add_argument("--outdir", default="output")
    r.add_argument("--rtol", type=float, default=DEFAULT_RTOL)
    r.add_argument("--atol", type=float, default=DEFAULT_ATOL)
    r.add_argument("--pdf", action="store_true", help="also write a PDF")
    r.add_argument("--strict", action="store_true",
                   help="also require a byte-identical CSV and the pinned PNG sha256 "
                        "(64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4)")
    r.set_defaults(func=cmd_reproduce)

    c = sub.add_parser("compare", help="compare two CSV files within a tolerance")
    c.add_argument("new")
    c.add_argument("reference")
    c.add_argument("--rtol", type=float, default=DEFAULT_RTOL)
    c.add_argument("--atol", type=float, default=DEFAULT_ATOL)
    c.set_defaults(func=cmd_compare)

    g = sub.add_parser("regime", help="ADVISORY validity diagnostics for a grid (see routea/regime.py)")
    _add_grid_args(g)
    g.set_defaults(func=cmd_regime)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    return args.func(args)


if __name__ == "__main__":
    sys.exit(main())
