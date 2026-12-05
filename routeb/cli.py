"""``python -m routeb {calibrate,verify,compare}`` (lattice units, local only)."""

from __future__ import annotations

import argparse
import importlib
import json
import sys

from . import fixtures
from .dispersion import BlochModel, DispersionError
from .prereg import (LOCK_NAME, RECORD_NAME, PreregError, compare_species, make_prediction,
                     verify_record, write_record)
from .tolerance import Settings

EXIT_REFUSED = 2


def parse_species(spec: str) -> BlochModel:
    """``fixture:NAME[:k=v,...]`` (code-check fixtures) or ``py:pkg.mod:factory[:k=v,...]``.

    The ``py:`` form imports and calls a user factory returning a BlochModel; it executes
    that code, so use it only on your own modules.
    """
    parts = spec.split(":")
    scheme = parts[0]
    kwargs = {}
    if scheme == "fixture" and len(parts) in (2, 3):
        factory = fixtures.REGISTRY.get(parts[1])
        if factory is None:
            raise ValueError(f"unknown fixture {parts[1]!r}; known: {sorted(fixtures.REGISTRY)}")
        argstr = parts[2] if len(parts) == 3 else ""
    elif scheme == "py" and len(parts) in (3, 4):
        factory = getattr(importlib.import_module(parts[1]), parts[2])
        argstr = parts[3] if len(parts) == 4 else ""
    else:
        raise ValueError(f"bad species spec {spec!r}")
    for item in filter(None, argstr.split(",")):
        key, _, val = item.partition("=")
        kwargs[key] = float(val)
    model = factory(**kwargs)
    if not isinstance(model, BlochModel):
        raise TypeError("species factory must return a routeb.dispersion.BlochModel")
    return model


def _csv_floats(s):
    return tuple(float(x) for x in s.split(","))


def build_parser():
    p = argparse.ArgumentParser(prog="python -m routeb", description=__doc__)
    sub = p.add_subparsers(dest="cmd", required=True)
    pc = sub.add_parser("calibrate", help="calibrate delta on ONE model; write record + sha256 lock")
    pc.add_argument("--species", required=True, help="exactly one species spec")
    pc.add_argument("--out-dir", required=True)
    d = Settings()
    pc.add_argument("--k-max", type=float, default=d.k_max)
    pc.add_argument("--window-factors", type=_csv_floats, default=d.window_factors)
    pc.add_argument("--n-values", type=lambda s: tuple(int(x) for x in s.split(",")),
                   default=d.n_values)
    pc.add_argument("--coverage-factor", type=float, default=d.coverage_factor)
    pc.add_argument("--separation-factor", type=float, default=d.separation_factor,
                    help="compare needs the relative separation |alt - r| / (0.5 (alt + r)) > factor * delta "
                         "(default 2, must be >= 1)")
    pc.add_argument("--model-family", default=None,
                    help="pre-registered model family (leave unset until Daniel has chosen a rule)")
    pc.add_argument("--rule-id", default=None, help="pre-registered rule id (e.g. chosen by Daniel)")
    pc.add_argument("--predicted-v0-ratio", type=float, default=None,
                    help="pre-registered analytic prediction v0_a/v0_b (dimensionless)")
    pc.add_argument("--alternative-rule-id", default=None,
                    help="pre-registered competing rule id (must differ from --rule-id)")
    pc.add_argument("--alternative-v0-ratio", type=float, default=None,
                    help="pre-registered analytic v0_a/v0_b of the competing rule")
    for name in ("verify", "compare"):
        q = sub.add_parser(name, help="check record + lock" if name == "verify"
                           else "compare two species; requires a valid record")
        q.add_argument("--record", default=RECORD_NAME)
        q.add_argument("--lock", default=LOCK_NAME)
        if name == "compare":
            q.add_argument("--species-a", required=True)
            q.add_argument("--species-b", required=True)
    return p


def main(argv=None) -> int:
    args = build_parser().parse_args(argv)
    try:
        if args.cmd == "calibrate":
            st = Settings(k_max=args.k_max, window_factors=tuple(args.window_factors),
                          n_values=tuple(args.n_values), coverage_factor=args.coverage_factor,
                          separation_factor=args.separation_factor)
            pred = make_prediction(args.model_family, args.rule_id, args.predicted_v0_ratio,
                                   args.alternative_rule_id, args.alternative_v0_ratio)
            rec, lock, cal = write_record(parse_species(args.species), args.out_dir, st, pred)
            print(json.dumps({"record": str(rec), "lock": str(lock), "delta": cal.delta,
                              "components_relative": cal.components, "v0_ref": cal.v0_ref}, indent=2))
        elif args.cmd == "verify":
            rec, digest = verify_record(args.record, args.lock)
            pred = rec["preregistered_prediction"]
            print(json.dumps({"status": "ok", "record_sha256": digest,
                              "prediction_registered": all(v is not None for v in pred.values()),
                              "preregistered_prediction": pred}))
        else:
            # Record/lock/digest gate first, so a missing record wins over a bad species spec (exit 2).
            verify_record(args.record, args.lock)
            out = compare_species(parse_species(args.species_a), parse_species(args.species_b),
                                  args.record, args.lock)
            print(json.dumps(out, indent=2, sort_keys=True))
    except PreregError as exc:
        print(f"REFUSED ({type(exc).__name__}): {exc}", file=sys.stderr)
        return EXIT_REFUSED
    except (DispersionError, ValueError, TypeError, ImportError, AttributeError) as exc:
        print(f"ERROR ({type(exc).__name__}): {exc}", file=sys.stderr)
        return 1
    return 0
