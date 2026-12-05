"""Separating-power guard (code checks). Dummy labels only: no rule, no prediction, no physics."""

import json

import pytest

from routeb import cli, fixtures as F, prereg as P
from routeb.tolerance import Settings, calibrate

SMALL = Settings(n_values=(128, 192))
CAL = F.dirac_3d(1.0, 0.3)
DELTA = calibrate(CAL, SMALL).delta_ratio  # deterministic: the delta the record will carry
A, B = F.dirac_3d(1.0, 0.2), F.dirac_3d(1.0, 0.5)
PRED = 1.0


def alt_at(sep, pred=PRED):
    """Alternative ratio whose RELATIVE separation |alt - pred| / mean(alt, pred) is exactly ``sep``
    (alt > pred). The guard and the verdict are relative (0023), so tests are written in that unit."""
    return pred * (1.0 + sep / 2.0) / (1.0 - sep / 2.0)


def write(tmp_path, alt_ratio, alt_id="CODE-CHECK-ALTERNATIVE", rule_id="CODE-CHECK-NOT-A-RULE",
          settings=SMALL):
    pred = {"model_family": "code-check-family", "rule_id": rule_id, "predicted_v0_ratio": PRED,
            "alternative_rule_id": alt_id, "alternative_v0_ratio": alt_ratio}
    P.write_record(CAL, tmp_path, settings, pred)
    return tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME


def test_record_has_the_new_fields(tmp_path):
    rec, _ = write(tmp_path, PRED + 3 * DELTA)
    r = json.loads(rec.read_text())
    assert set(r["preregistered_prediction"]) == {
        "model_family", "rule_id", "predicted_v0_ratio", "alternative_rule_id", "alternative_v0_ratio"}
    assert r["delta"]["separation_factor"] == 2.0
    assert r["delta"]["separation_rule"] == P.SEPARATION_RULE
    assert r["delta"]["separation_statistic"] == P.SEPARATION_STATISTIC
    assert "0.5*(alternative_v0_ratio + r)" in r["delta"]["separation_rule"]
    assert "|predicted_v0_ratio - alternative_v0_ratio|" not in r["delta"]["separation_rule"]


@pytest.mark.parametrize("key", ["alternative_rule_id", "alternative_v0_ratio"])
def test_null_alternative_refuses(tmp_path, key):
    rec, lock = write(tmp_path, PRED + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["preregistered_prediction"][key] = None
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    with pytest.raises(P.PredictionNotRegistered):
        P.compare_species(A, B, rec, lock)


def test_separation_just_below_two_delta_refuses_just_above_proceeds(tmp_path):
    below = write(tmp_path / "lo", alt_at(2 * DELTA * 0.999))
    with pytest.raises(P.HypothesesNotResolvable, match="not resolvable at this delta"):
        P.compare_species(A, B, *below)
    above = write(tmp_path / "hi", alt_at(2 * DELTA * 1.001))
    out = P.compare_species(A, B, *above)
    assert out["verdict"] == "within_delta"
    assert out["separation"] > out["separation_required"] == pytest.approx(2 * DELTA)
    # direction of the difference does not matter
    P.compare_species(A, B, *write(tmp_path / "neg", alt_at(-2 * DELTA * 1.001)))


def test_exact_boundary_refuses(tmp_path):
    """separation == separation_factor * delta must refuse; only a strictly larger gap proceeds."""
    rec, lock = write(tmp_path / "eq", PRED + 3 * DELTA)
    d = json.loads(rec.read_text())
    # predicted = 1, alternative = 3 gives relative separation |3 - 1| / 2 = 1 bitwise exactly;
    # with the (re-locked) value 0.5 and factor 2 the requirement is 2 * 0.5 = 1: equality.
    # These numbers are used only to test the guard; they are not a physical prediction.
    d["delta"]["value"] = 0.5
    d["preregistered_prediction"]["predicted_v0_ratio"] = 1.0
    d["preregistered_prediction"]["alternative_v0_ratio"] = 3.0
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    d = json.loads(rec.read_text())
    pred = d["preregistered_prediction"]["predicted_v0_ratio"]
    alt = d["preregistered_prediction"]["alternative_v0_ratio"]
    required = d["delta"]["separation_factor"] * d["delta"]["value"]
    assert P.separation_statistic(pred, alt) == required == 1.0
    with pytest.raises(P.HypothesesNotResolvable, match="not resolvable at this delta"):
        P.compare_species(A, B, rec, lock)


def test_identical_rule_ids_refuse_even_with_large_separation(tmp_path):
    paths = write(tmp_path, PRED + 10 * DELTA, alt_id="CODE-CHECK-NOT-A-RULE")
    with pytest.raises(P.HypothesesIdentical):
        P.compare_species(A, B, *paths)


def test_equal_ratios_with_different_ids_refuse(tmp_path):
    with pytest.raises(P.HypothesesNotResolvable):
        P.compare_species(A, B, *write(tmp_path, PRED))


def test_tampering_locked_separating_fields_refuses(tmp_path):
    """alternative fields, both rule ids and the separation factor share one lock hash."""
    rec, lock = write(tmp_path, PRED + 3 * DELTA)
    original = rec.read_text()
    edits = [
        ("preregistered_prediction", "alternative_v0_ratio", PRED + 0.5 * DELTA),
        ("preregistered_prediction", "alternative_rule_id", "OTHER"),
        ("preregistered_prediction", "rule_id", "OTHER-RULE"),
        ("preregistered_prediction", "predicted_v0_ratio", 1.1),
        ("delta", "separation_factor", 0.1),
    ]
    for section, key, val in edits:
        d = json.loads(original)
        d[section][key] = val
        rec.write_text(json.dumps(d, indent=2, sort_keys=True) + "\n")
        with pytest.raises(P.HashMismatch):
            P.compare_species(A, B, rec, lock)
        rec.write_text(original)


def test_weakened_factor_is_refused_even_if_relocked(tmp_path):
    rec, lock = write(tmp_path, PRED + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["delta"]["separation_factor"] = 0.5
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    with pytest.raises(P.RecordInvalid):
        P.verify_record(rec, lock)
    with pytest.raises(ValueError):
        Settings(separation_factor=0.5).validate()


def test_separation_factor_is_a_recorded_convention(tmp_path):
    st = Settings(n_values=(128, 192), separation_factor=3.0)
    delta = calibrate(CAL, st).delta_ratio  # same delta: the factor does not enter delta
    assert delta == DELTA
    refused = write(tmp_path / "r", PRED + 2.5 * DELTA, settings=st)  # ok for 2, not for 3
    with pytest.raises(P.HypothesesNotResolvable):
        P.compare_species(A, B, *refused)
    P.compare_species(A, B, *write(tmp_path / "ok", PRED + 3.1 * DELTA, settings=st))


def test_values_validated():
    with pytest.raises(ValueError):
        P.make_prediction("f", "r", 1.0, "", 2.0)
    with pytest.raises(ValueError):
        P.make_prediction("f", "r", 1.0, "alt", -2.0)
    with pytest.raises(TypeError):
        P.make_prediction("f", "r", 1.0, "alt", "2.0")


def test_no_override_argument():
    with pytest.raises(TypeError):
        P.compare_species(A, B, "r", "l", alternative_v0_ratio=9.0)
    parser = cli.build_parser()
    cmp_help = parser._subparsers._group_actions[0].choices["compare"].format_help()
    for word in ("alternative", "predicted", "separation"):
        assert word not in cmp_help


def test_cli_exit_codes(tmp_path, capsys):
    def calibrate_args(out, alt_id, alt_ratio):
        a = ["calibrate", "--species", "fixture:dirac_3d:J=1,M=0.3", "--out-dir", str(out),
             "--n-values", "128,192", "--model-family", "code-check-family",
             "--rule-id", "CODE-CHECK-NOT-A-RULE", "--predicted-v0-ratio", "1.0"]
        if alt_id:
            a += ["--alternative-rule-id", alt_id]
        if alt_ratio:
            a += ["--alternative-v0-ratio", str(alt_ratio)]
        return a

    def compare(out):
        return cli.main(["compare", "--species-a", "fixture:dirac_3d:J=1,M=0.2",
                         "--species-b", "fixture:dirac_3d:J=1,M=0.5",
                         "--record", str(out / P.RECORD_NAME), "--lock", str(out / P.LOCK_NAME)])

    cases = {"null": (None, None, cli.EXIT_REFUSED),
             "same_id": ("CODE-CHECK-NOT-A-RULE", 2.0, cli.EXIT_REFUSED),
             "below": ("CODE-CHECK-ALTERNATIVE", alt_at(2 * DELTA * 0.999), cli.EXIT_REFUSED),
             "above": ("CODE-CHECK-ALTERNATIVE", alt_at(2 * DELTA * 1.001), 0)}
    for name, (alt_id, ratio, code) in cases.items():
        out = tmp_path / name
        assert cli.main(calibrate_args(out, alt_id, ratio)) == 0
        capsys.readouterr()
        assert compare(out) == code, name
        err = capsys.readouterr().err
        if name == "below":
            assert "hypotheses not resolvable at this delta" in err
    out = tmp_path / "above"
    (out / P.RECORD_NAME).write_text((out / P.RECORD_NAME).read_text().replace(
        "CODE-CHECK-ALTERNATIVE", "CODE-CHECK-ALTERNATIVf"))
    assert compare(out) == cli.EXIT_REFUSED  # tampered after lock

def test_compare_checks_record_before_parsing_species(tmp_path, capsys):
    """A missing record plus a bad species spec must be exit 2 (gate), not 1 (parse error)."""
    missing = ["compare", "--species-a", "fixture:nope", "--species-b", "fixture:also-nope",
               "--record", str(tmp_path / "missing.json"), "--lock", str(tmp_path / "missing.sha256")]
    assert cli.main(missing) == cli.EXIT_REFUSED
    err = capsys.readouterr().err
    assert "REFUSED" in err and "RecordMissing" in err
    # once the record is valid, a bad spec is still an error (exit 1), after the gate
    write(tmp_path, PRED + 3 * DELTA)
    bad = ["compare", "--species-a", "fixture:nope", "--species-b", "fixture:dirac_3d:J=1,M=0.5",
           "--record", str(tmp_path / P.RECORD_NAME), "--lock", str(tmp_path / P.LOCK_NAME)]
    assert cli.main(bad) == 1
    assert "ERROR" in capsys.readouterr().err


def test_0021_shaped_record_is_outdated(tmp_path, capsys):
    """A record written by 0021 (no separation_factor / alternative fields) is RecordOutdated."""
    rec, lock = write(tmp_path, PRED + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["preregistered_prediction"].pop("alternative_rule_id")
    d["preregistered_prediction"].pop("alternative_v0_ratio")
    d["delta"].pop("separation_factor")
    d["delta"].pop("separation_rule")
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    msg = "record predates the separating-power guard and must be recalibrated"
    with pytest.raises(P.RecordOutdated, match=msg):
        P.verify_record(rec, lock)
    with pytest.raises(P.RecordOutdated, match=msg):
        P.compare_species(A, B, rec, lock)
    assert cli.main(["compare", "--species-a", "fixture:dirac_3d:J=1,M=0.2",
                     "--species-b", "fixture:dirac_3d:J=1,M=0.5",
                     "--record", str(rec), "--lock", str(lock)]) == cli.EXIT_REFUSED
    err = capsys.readouterr().err
    assert "REFUSED (RecordOutdated)" in err and msg in err
