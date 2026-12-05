"""Pre-registration gate: fail closed. Fixtures are code checks, not species or physics."""

import json

import pytest

from routeb import cli, fixtures as F, prereg as P
from routeb.dispersion import BlochModel
from routeb.tolerance import Settings

# Dummy prediction block, for code verification of the gate only. NOT a rule.
CODE_CHECK_PRED = {"model_family": "code-check-family", "rule_id": "CODE-CHECK-NOT-A-RULE",
                   "predicted_v0_ratio": 1.0, "alternative_rule_id": "CODE-CHECK-ALTERNATIVE",
                   "alternative_v0_ratio": 1.5}
SMALL = Settings(n_values=(128, 192))


@pytest.fixture()
def rec(tmp_path):
    P.write_record(F.dirac_3d(1.0, 0.3), tmp_path, SMALL, CODE_CHECK_PRED)
    return tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME


def relock(record_path, lock_path, mutate):
    d = json.loads(record_path.read_text())
    mutate(d)
    data = P.record_bytes(d)
    record_path.write_bytes(data)
    lock_path.write_text(f"{P.sha256_bytes(data)}  {record_path.name}\n")


A, B = F.dirac_3d(1.0, 0.2), F.dirac_3d(1.0, 0.5)


def test_record_contents_and_roundtrip(rec):
    r = json.loads(rec[0].read_text())
    assert r["calibration_only"] is True and r["calibration_inputs"][0]["n_species"] == 1
    assert set(r["preregistered_prediction"]) == set(P.PREDICTION_KEYS)
    for key in ("k_max", "window_factors", "directions", "n_values", "n_ref"):
        assert key in r["method"]
    assert r["delta"]["value"] > 0 and r["delta"]["formula"] and r["code"]["digest_sha256"]
    assert rec[1].read_text() == f"{P.sha256_bytes(rec[0].read_bytes())}  o3_record.json\n"
    out = P.compare_species(A, B, *rec)
    assert out["verdict"] == "within_delta" and out["statistic"] <= out["delta"]


def test_ratio_comes_from_the_locked_record(tmp_path):
    pred = dict(CODE_CHECK_PRED, predicted_v0_ratio=2.0, alternative_v0_ratio=3.0)
    P.write_record(F.dirac_3d(1.0, 0.3), tmp_path, SMALL, pred)
    paths = (tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME)
    assert P.compare_species(F.dirac_3d(2.0, 0.3), F.dirac_3d(1.0, 0.3), *paths)["verdict"] == "within_delta"
    assert P.compare_species(F.dirac_3d(1.0, 0.3), F.dirac_3d(1.0, 0.3), *paths)["verdict"] == "exceeds_delta"
    with pytest.raises(TypeError):
        P.compare_species(A, B, *paths, predicted_ratio=1.0)  # no override argument exists


def test_deterministic_record_bytes(tmp_path):
    m = F.dirac_3d(1.0, 0.3)
    P.write_record(m, tmp_path / "x", SMALL, CODE_CHECK_PRED)
    P.write_record(m, tmp_path / "y", SMALL, CODE_CHECK_PRED)
    assert (tmp_path / "x" / P.RECORD_NAME).read_bytes() == (tmp_path / "y" / P.RECORD_NAME).read_bytes()


def test_missing_record_and_lock(rec):
    record, lock = rec
    with pytest.raises(P.RecordMissing):
        P.compare_species(A, B, record.with_name("nope.json"), lock)
    lock.unlink()
    with pytest.raises(P.LockMissing):
        P.compare_species(A, B, record, lock)
    record.unlink()
    with pytest.raises(P.RecordMissing):
        P.compare_species(A, B, record, lock)


def test_tampered_record_and_lock(rec):
    record, lock = rec
    good_lock = lock.read_text()
    d = json.loads(record.read_text())
    d["delta"]["value"] = 0.5  # widen the tolerance after the fact
    record.write_text(json.dumps(d, indent=2, sort_keys=True) + "\n")
    with pytest.raises(P.HashMismatch):
        P.compare_species(A, B, record, lock)
    with pytest.raises(P.HashMismatch):
        P.verify_record(record, lock)
    lock.write_text(good_lock)  # restored lock still does not match the tampered record
    with pytest.raises(P.HashMismatch):
        P.compare_species(A, B, record, lock)


def test_lock_hash_mismatch_and_malformed(rec):
    record, lock = rec
    lock.write_text("0" * 64 + "  o3_record.json\n")
    with pytest.raises(P.HashMismatch):
        P.verify_record(record, lock)
    lock.write_text("garbage\n")
    with pytest.raises(P.HashMismatch):
        P.verify_record(record, lock)


def test_valid_hash_but_invalid_content(rec):
    record, lock = rec
    original = record.read_text()

    def restore():
        record.write_text(original)

    cases = [lambda d: d.update(calibration_only=False),
             lambda d: d["calibration_inputs"].append(d["calibration_inputs"][0]),
             lambda d: d["calibration_inputs"][0].update(n_species=2),
             lambda d: d["delta"].update(value=0.0),
             lambda d: d["delta"].update(value=float("nan")),
             lambda d: d.update(schema="other/1"),
             lambda d: d.pop("preregistered_prediction"),
             lambda d: d["preregistered_prediction"].pop("rule_id"),
             lambda d: d["preregistered_prediction"].update(extra=1),
             lambda d: d["preregistered_prediction"].update(predicted_v0_ratio=-1.0),
             lambda d: d["method"].update(window_factors=[0.5]),
             lambda d: d["method"].pop("k_max")]
    for mutate in cases:
        restore()
        relock(record, lock, mutate)
        with pytest.raises(P.RecordInvalid):
            P.compare_species(A, B, record, lock)
    restore()
    record.write_text("not json")
    lock.write_text(f"{P.sha256_bytes(record.read_bytes())}  o3_record.json\n")
    with pytest.raises(P.RecordInvalid):
        P.verify_record(record, lock)


@pytest.mark.parametrize("key", P.PREDICTION_KEYS)
def test_null_prediction_refuses_each_field(rec, key):
    relock(*rec, lambda d: d["preregistered_prediction"].update({key: None}))
    P.verify_record(*rec)  # the record itself is valid and locked
    with pytest.raises(P.PredictionNotRegistered):
        P.compare_species(A, B, *rec)


def test_default_record_has_null_prediction_and_compare_refuses(tmp_path):
    P.write_record(F.dirac_3d(1.0, 0.3), tmp_path, SMALL)  # no prediction given
    r = json.loads((tmp_path / P.RECORD_NAME).read_text())
    assert r["preregistered_prediction"] == dict.fromkeys(P.PREDICTION_KEYS)
    with pytest.raises(P.PredictionNotRegistered):
        P.compare_species(A, B, tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME)


def test_prediction_validation():
    with pytest.raises(ValueError):
        P.make_prediction("fam", "rule", 0.0)
    with pytest.raises(ValueError):
        P.make_prediction("", None, None)
    with pytest.raises(TypeError):
        P.make_prediction("fam", "rule", "1.0")
    assert P.make_prediction() == dict.fromkeys(P.PREDICTION_KEYS)


def test_code_change_after_calibration_is_refused(rec, monkeypatch):
    monkeypatch.setattr(P, "code_digest", lambda: ("f" * 64, []))
    with pytest.raises(P.CodeVersionMismatch):
        P.compare_species(A, B, *rec)


def test_model_mismatch_and_no_overwrite(rec, tmp_path):
    with pytest.raises(P.RecordInvalid):
        P.compare_species(F.dirac_2d(1, 0.2), F.dirac_2d(1, 0.3), *rec)
    with pytest.raises(P.RecordExists):
        P.write_record(F.dirac_3d(), rec[0].parent, SMALL, CODE_CHECK_PRED)


def test_calibration_cannot_take_two_species(tmp_path):
    with pytest.raises(TypeError):
        P.write_record([A, B], tmp_path, SMALL, CODE_CHECK_PRED)
    assert not (tmp_path / P.RECORD_NAME).exists()


def test_cli_roundtrip_and_refusals(tmp_path, capsys):
    out = tmp_path / "o"
    args = ["calibrate", "--species", "fixture:dirac_3d:J=1,M=0.3", "--out-dir", str(out),
            "--n-values", "128,192"]
    assert cli.main(args) == 0  # no prediction: record written with nulls
    rp, lp = str(out / P.RECORD_NAME), str(out / P.LOCK_NAME)
    cmp_args = ["compare", "--species-a", "fixture:dirac_3d:J=1,M=0.2",
                "--species-b", "fixture:dirac_3d:J=1,M=0.5", "--record", rp, "--lock", lp]
    capsys.readouterr()
    assert cli.main(["verify", "--record", rp, "--lock", lp]) == 0
    assert '"prediction_registered": false' in capsys.readouterr().out
    assert cli.main(cmp_args) == cli.EXIT_REFUSED  # null prediction
    out2 = tmp_path / "o2"
    assert cli.main(args[:3] + ["--out-dir", str(out2), "--n-values", "128,192",
                                "--model-family", "code-check-family",
                                "--rule-id", "CODE-CHECK-NOT-A-RULE",
                                "--predicted-v0-ratio", "1.0",
                                "--alternative-rule-id", "CODE-CHECK-ALTERNATIVE",
                                "--alternative-v0-ratio", "1.5"]) == 0
    rp2, lp2 = str(out2 / P.RECORD_NAME), str(out2 / P.LOCK_NAME)
    ok = cmp_args[:-4] + ["--record", rp2, "--lock", lp2]
    capsys.readouterr()
    assert cli.main(ok) == 0
    assert json.loads(capsys.readouterr().out)["verdict"] == "within_delta"
    assert cli.main(cmp_args[:-4] + ["--record", str(out2 / "missing.json"), "--lock", lp2]) == cli.EXIT_REFUSED
    (out2 / P.RECORD_NAME).write_text((out2 / P.RECORD_NAME).read_text() + " ")
    assert cli.main(ok) == cli.EXIT_REFUSED  # tampered
    assert cli.main(["calibrate", "--species", "fixture:nope", "--out-dir", str(tmp_path / "z")]) == 1
