"""Pre-registration gate: method/tolerance record + sha256 lock, fail closed.

Order of operations (Edsger's condition, confirmed by Mario):
  1. ``write_record`` runs a calibration on ONE model and writes
     ``o3_record.json`` plus ``o3_record.sha256`` (sha256sum format).
  2. ``compare_species`` refuses to do anything unless the record exists, the
     lock exists, the locked record carries a non-null analytic prediction (model_family,
     rule_id, predicted_v0_ratio), sha256(record bytes) equals the lock, the record parses with
     the expected schema, it states calibration_only with single-species
     inputs, and the harness source digest equals the one in the record.
  3. Each species is then calibrated on its own (single-species runs) and compare refuses unless the
     locked delta accounts for both species (0023, ``DeltaTooSmall``).
  4. Only then are the two species extracted with the record's settings.

What this does and does not guarantee: the API cannot take two species into a
calibration, the record attests it, and the hash binds the record. It cannot
prove that nobody edited the record before locking; commit record and lock
before the first real run and let the git history show the order.
"""

from __future__ import annotations

import hashlib
import json
import math
import platform
from pathlib import Path

import numpy as np

from . import __version__
from .dispersion import DOUBLER_GUARD, N_CANDIDATES, BlochModel, directions, extract
from .tolerance import (DELTA_FORMULA, EXTRAPOLATION, FIT_MODEL, RATIO_DELTA_RULE, Calibration,
                        Settings, calibrate, plain_float, ratio_delta)

SCHEMA = "routeb-o3-prereg/1"
RECORD_NAME = "o3_record.json"
LOCK_NAME = "o3_record.sha256"
PKG_DIR = Path(__file__).resolve().parent


class PreregError(Exception):
    """Base class: the comparison is refused."""


class RecordMissing(PreregError):
    pass


class LockMissing(PreregError):
    pass


class HashMismatch(PreregError):
    pass


class RecordInvalid(PreregError):
    pass


class CodeVersionMismatch(PreregError):
    pass


class RecordExists(PreregError):
    pass


class PredictionNotRegistered(PreregError):
    """model_family, rule_id or predicted_v0_ratio is null in the locked record."""


# The guard uses the SAME statistic as the verdict, evaluated at the hypotheses themselves:
# data whose ratio v0_a/v0_b equals the alternative give stat = |alt - r| / (0.5 (alt + r)).
SEPARATION_STATISTIC = "|alternative_v0_ratio - r| / (0.5*(alternative_v0_ratio + r)), r = predicted_v0_ratio"
SEPARATION_RULE = ("compare refuses unless separation > separation_factor * value, with separation = "
                   + SEPARATION_STATISTIC + " (the verdict statistic for data exactly at the alternative), "
                   "and rule_id != alternative_rule_id")
OUTDATED_0021 = "record predates the separating-power guard and must be recalibrated"
RATIO_DELTA_CHECK = ("compare refuses unless value >= delta_ratio of the two species: " + RATIO_DELTA_RULE)
OUTDATED_ABSOLUTE = ("record predates the relative separating-power guard (0023: the guard now uses the "
                     "verdict statistic, not an absolute difference of ratios, and the locked delta must "
                     "account for both species) and must be recalibrated")

PREDICTION_KEYS = ("model_family", "rule_id", "predicted_v0_ratio",
                   "alternative_rule_id", "alternative_v0_ratio")


class HypothesesIdentical(PreregError):
    """rule_id equals alternative_rule_id: there is no competing hypothesis."""


class HypothesesNotResolvable(PreregError):
    """Relative separation of the two predicted ratios <= separation_factor * delta (equality refuses)."""


class DeltaTooSmall(PreregError):
    """The locked delta is smaller than the numerical uncertainty of the two species together."""


class RecordOutdated(PreregError):
    """Record predates the current separating-power guard and must be recalibrated."""


def _opt_label(value, name):
    if value is not None and not (isinstance(value, str) and value.strip()):
        raise ValueError(f"{name} must be a non-empty string or None")


def _opt_ratio(value, name):
    if value is None:
        return None
    if plain_float(value, name) <= 0:
        raise ValueError(f"{name} must be positive")
    return float(value)


def separation_statistic(predicted: float, alternative: float) -> float:
    """Relative separation of two positive ratios, in the units of the verdict statistic.

    Equals the verdict statistic |v0_a - r v0_b| / (0.5 (v0_a + r v0_b)) for data with
    v0_a / v0_b = ``alternative`` (independent of v0_b), so it is directly comparable with delta.
    """
    return abs(alternative - predicted) / (0.5 * (alternative + predicted))


def make_prediction(model_family=None, rule_id=None, predicted_v0_ratio=None,
                    alternative_rule_id=None, alternative_v0_ratio=None) -> dict:
    """The pre-registered analytic prediction block (N3) with its competing hypothesis.

    All five fields may be None (the default); compare_species then refuses.
    ``predicted_v0_ratio`` and ``alternative_v0_ratio`` are v0 of species a divided by v0 of
    species b (lattice units, dimensionless), derived analytically BEFORE the run from the
    chosen rule and from the competing rule. This harness chooses no rule and fills in nothing.
    """
    _opt_label(model_family, "model_family")
    _opt_label(rule_id, "rule_id")
    _opt_label(alternative_rule_id, "alternative_rule_id")
    return {"model_family": model_family, "rule_id": rule_id,
            "predicted_v0_ratio": _opt_ratio(predicted_v0_ratio, "predicted_v0_ratio"),
            "alternative_rule_id": alternative_rule_id,
            "alternative_v0_ratio": _opt_ratio(alternative_v0_ratio, "alternative_v0_ratio")}


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def code_digest():
    """sha256 over the harness sources (sorted names and bytes of routeb/*.py)."""
    files = sorted(p.name for p in PKG_DIR.glob("*.py"))
    hasher = hashlib.sha256()
    for name in files:
        hasher.update(name.encode() + b"\0" + (PKG_DIR / name).read_bytes() + b"\0")
    return hasher.hexdigest(), files


def build_record(cal: Calibration, prediction: dict | None = None) -> dict:
    s = cal.settings
    prediction = make_prediction() if prediction is None else make_prediction(**prediction)
    digest, files = code_digest()
    return {
        "schema": SCHEMA,
        "kind": "calibration_record",
        "created_by": "routeb.prereg.write_record",
        "calibration_only": True,
        "calibration_inputs": [{"label": cal.model, "n_species": 1, "dim": cal.dim,
                                "kind": cal.kind}],
        "method": {
            "fit_model": FIT_MODEL,
            "extrapolation": EXTRAPOLATION,
            "k_max": s.k_max,
            "window_factors": list(s.window_factors),
            "directions": [nm for nm, _ in directions(cal.dim)],
            "n_values": list(s.n_values),
            "n_ref": s.n_ref,
            "dim": cal.dim,
            "kind": cal.kind,
            "doubler_guard": DOUBLER_GUARD,
            "doubler_criterion": "refuse any window with k_max > pi/2 or a sample with |k_i| > pi/2",
            "leading_n_candidates": list(N_CANDIDATES),
            "jump_tol": s.jump_tol,
            "fp_constant": s.fp_constant,
        },
        "delta": {
            "value": cal.delta_ratio,
            "single_species_value": cal.delta,
            "formula": DELTA_FORMULA,
            "coverage_factor": s.coverage_factor,
            "separation_factor": s.separation_factor,
            "separation_rule": SEPARATION_RULE,
            "separation_statistic": SEPARATION_STATISTIC,
            "ratio_delta_rule": RATIO_DELTA_CHECK,
            "raw": float(f"{cal.delta_ratio_raw:.6g}"),
            "raw_single_species": float(f"{cal.delta_raw:.6g}"),
            "components_relative": {k: float(f"{v:.6g}") for k, v in cal.components.items()},
            "statistic": "|v0_a - r*v0_b| / (0.5*(v0_a + r*v0_b)), r = preregistered_prediction.predicted_v0_ratio",
        },
        "preregistered_prediction": prediction,
        "units": "dimensionless lattice units (a = 1, tick = 1, action unit = 1); no SI quantity enters",
        "code": {"package": "routeb", "version": __version__, "digest_sha256": digest,
                 "files": files},
        "environment_info": {"python": platform.python_version(), "numpy": np.__version__,
                             "note": "informational, not enforced"},
    }


def record_bytes(record: dict) -> bytes:
    return (json.dumps(record, indent=2, sort_keys=True, ensure_ascii=True) + "\n").encode()


def write_record(model: BlochModel, out_dir, settings: Settings = Settings(),
                 prediction: dict | None = None):
    """Calibrate on one model, write record + lock. Never overwrites.

    ``prediction`` is the pre-registered analytic prediction block (see make_prediction);
    None leaves all three fields null, which makes compare_species refuse.
    """
    out = Path(out_dir)
    rec_path, lock_path = out / RECORD_NAME, out / LOCK_NAME
    if rec_path.exists() or lock_path.exists():
        raise RecordExists(f"{rec_path} or {lock_path} already exists; records are immutable")
    cal = calibrate(model, settings)
    data = record_bytes(build_record(cal, prediction))
    out.mkdir(parents=True, exist_ok=True)
    rec_path.write_bytes(data)
    lock_path.write_text(f"{sha256_bytes(data)}  {RECORD_NAME}\n")
    return rec_path, lock_path, cal


def _predates_separation_guard(rec) -> bool:
    """True for a 0021-shaped record: no separation_factor and/or no alternative fields."""
    if not isinstance(rec, dict):
        return False
    delta = rec.get("delta")
    pred = rec.get("preregistered_prediction")
    if isinstance(delta, dict) and "separation_factor" not in delta:
        return True
    if isinstance(pred, dict) and (
            "alternative_rule_id" not in pred or "alternative_v0_ratio" not in pred):
        return True
    return False


def _uses_absolute_separation(rec) -> bool:
    """True for a 0022/0022a-shaped record, or any record whose locked rule texts differ from this code.

    0022/0022a compared an ABSOLUTE difference of the ratios and did not require delta to account for both
    species; their records have no ``delta.separation_statistic`` / ``delta.ratio_delta_rule``.
    A record whose locked text is not the one this code implements has other semantics and is
    refused the same way.
    """
    delta = rec.get("delta") if isinstance(rec, dict) else None
    if not isinstance(delta, dict):
        return False
    return (delta.get("separation_statistic") != SEPARATION_STATISTIC
            or delta.get("separation_rule") != SEPARATION_RULE
            or delta.get("ratio_delta_rule") != RATIO_DELTA_CHECK)


def _settings_from_record(rec) -> Settings:
    m, d = rec["method"], rec["delta"]
    return Settings(k_max=m["k_max"], window_factors=tuple(m["window_factors"]),
                    n_values=tuple(m["n_values"]), coverage_factor=d["coverage_factor"],
                    separation_factor=d["separation_factor"], fp_constant=m["fp_constant"],
                    jump_tol=m["jump_tol"])


def verify_record(record_path, lock_path) -> tuple:
    """Return (record dict, sha256) or raise a PreregError. Fail closed."""
    rec_path, lock_path = Path(record_path), Path(lock_path)
    if not rec_path.is_file():
        raise RecordMissing(f"record not found: {rec_path}")
    if not lock_path.is_file():
        raise LockMissing(f"lock not found: {lock_path}")
    data = rec_path.read_bytes()
    actual = sha256_bytes(data)
    parts = lock_path.read_text().split()
    if len(parts) != 2 or len(parts[0]) != 64 or parts[1].lstrip("*") != rec_path.name:
        raise HashMismatch("lock file is malformed (expected '<sha256>  <record file name>')")
    if parts[0].lower() != actual:
        raise HashMismatch(f"record sha256 {actual} does not match lock {parts[0]}")
    try:
        rec = json.loads(data)
        if rec["schema"] != SCHEMA or rec["kind"] != "calibration_record":
            raise RecordInvalid("unexpected schema/kind")
        if _predates_separation_guard(rec):
            raise RecordOutdated(OUTDATED_0021)
        if _uses_absolute_separation(rec):
            raise RecordOutdated(OUTDATED_ABSOLUTE)
        if rec["calibration_only"] is not True:
            raise RecordInvalid("record is not marked calibration_only")
        ins = rec["calibration_inputs"]
        if len(ins) != 1 or any(i.get("n_species") != 1 for i in ins):
            raise RecordInvalid("calibration must consist of single-species inputs")
        delta = rec["delta"]["value"]
        if not (isinstance(delta, (int, float)) and math.isfinite(delta) and delta > 0):
            raise RecordInvalid("delta must be a positive finite number")
        m = rec["method"]
        _settings_from_record(rec).validate()
        pred = rec["preregistered_prediction"]
        if not isinstance(pred, dict) or set(pred) != set(PREDICTION_KEYS):
            raise RecordInvalid(f"preregistered_prediction must have exactly the keys {PREDICTION_KEYS}")
        make_prediction(**pred)  # type/range check; nulls allowed here
        rec["code"]["digest_sha256"], m["dim"], m["kind"], m["n_ref"]
    except (RecordInvalid, RecordOutdated):
        raise
    except (KeyError, TypeError, ValueError, json.JSONDecodeError) as exc:
        raise RecordInvalid(f"record is malformed: {exc!r}") from exc
    if rec["code"]["digest_sha256"] != code_digest()[0]:
        raise CodeVersionMismatch("harness sources changed since the record was written; "
                                  "calibrate again before any real run")
    return rec, actual


def compare_species(model_a: BlochModel, model_b: BlochModel, record_path, lock_path) -> dict:
    """Compare v0 of two species with the locked method, delta and prediction (fail closed).

    Refuses unless the record verifies AND its preregistered_prediction has a non-null
    model_family, rule_id, predicted_v0_ratio r (= v0_a / v0_b), alternative_rule_id
    and alternative_v0_ratio, the two rule ids differ, and
    the relative separation |alt - r| / (0.5 (alt + r)) > separation_factor * delta (equality
    refuses; same statistic and units as the verdict). The prediction
    can not be passed in as an argument: it is read from the locked record only.
    Statistic: |v0_a - r v0_b| / (0.5 (v0_a + r v0_b)). It also refuses (DeltaTooSmall) unless the
    locked delta >= ceil_3sig(sqrt(raw_a^2 + raw_b^2)) from single-species calibrations of both species.
    """
    rec, digest = verify_record(record_path, lock_path)
    pred = rec["preregistered_prediction"]
    missing = [k for k in PREDICTION_KEYS if pred[k] is None]
    if missing:
        raise PredictionNotRegistered(
            f"locked record has null {missing}: an analytic prediction (model family, rule, "
            "predicted v0 ratio) and the competing hypothesis (alternative rule and ratio) must be "
            "pre-registered before a two-species comparison")
    delta = rec["delta"]["value"]
    if pred["rule_id"] == pred["alternative_rule_id"]:
        raise HypothesesIdentical(
            f"rule_id and alternative_rule_id are both {pred['rule_id']!r}: no competing hypothesis")
    separation = separation_statistic(pred["predicted_v0_ratio"], pred["alternative_v0_ratio"])
    required = rec["delta"]["separation_factor"] * delta
    if separation <= required:
        raise HypothesesNotResolvable(
            f"hypotheses not resolvable at this delta: relative separation "
            f"|alternative - predicted| / mean = {separation:.6g} "
            f"<= {rec['delta']['separation_factor']:g} * delta = {required:.6g}")
    m = rec["method"]
    for mod in (model_a, model_b):
        if mod.dim != m["dim"] or mod.kind != m["kind"]:
            raise RecordInvalid(f"model {mod.name!r} (dim={mod.dim}, kind={mod.kind}) does not match "
                                f"the record (dim={m['dim']}, kind={m['kind']})")
    # The locked delta must account for BOTH species. Each species is calibrated on its own (single-species
    # runs, as in write_record); nothing here compares v0_a with v0_b, so this cannot see the outcome.
    st = _settings_from_record(rec)
    cal = {"a": calibrate(model_a, st), "b": calibrate(model_b, st)}
    raw_both, delta_both = ratio_delta(cal["a"], cal["b"])
    if delta < delta_both:
        raise DeltaTooSmall(
            f"locked delta {delta:.6g} does not account for both species: single-species calibrations give "
            f"delta_raw_a = {cal['a'].delta_raw:.6g}, delta_raw_b = {cal['b'].delta_raw:.6g}, so delta_ratio = "
            f"{delta_both:.6g} (quadrature). Recalibrate before the lock on the noisier species (larger "
            f"delta_raw); a refused comparison is not a result")
    r = pred["predicted_v0_ratio"]
    ex = {}
    for key, mod in (("a", model_a), ("b", model_b)):
        ex[key] = extract(mod, m["n_ref"], m["k_max"], jump_tol=m["jump_tol"])
    va, vb = ex["a"].v0, ex["b"].v0
    stat = abs(va - r * vb) / (0.5 * (va + r * vb))
    warnings = [f"species {k}: leading n = {e.leading_n}, not the specified n = 2"
                for k, e in ex.items() if not e.n_matches_spec]
    return {
        "record_sha256": digest,
        "delta": delta,
        "preregistered_prediction": pred,
        "separation": separation,
        "separation_required": required,
        "delta_both_species": delta_both,
        "delta_raw_by_species": {"a": cal["a"].delta_raw, "b": cal["b"].delta_raw},
        "measured_ratio_a_over_b": va / vb,
        "statistic": stat,
        "verdict": "within_delta" if stat <= delta else "exceeds_delta",
        "species": {k: {"name": e.model, "v0": e.v0, "v0_by_direction": e.v0_by_direction,
                        "leading_n": e.leading_n, "sign": e.sign,
                        "sign_by_direction": e.sign_by_direction}
                    for k, e in ex.items()},
        "warnings": warnings,
        "units": "dimensionless lattice units",
        "note": "tolerance outcome for this model and this rule only; says nothing about nature",
    }
