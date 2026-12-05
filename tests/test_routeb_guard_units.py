"""0023: the separating-power guard and the verdict use the SAME (relative) statistic.

Negative control for ChatGPT's round-3 counterexample (review-round3/answer-chatgpt.md, section c):
with the absolute guard of 0022/0022a, ratios r = 10 and r_alt = 10.05 at delta = 0.01 pass the guard
(0.05 > 0.02), but data exactly at r_alt give a verdict statistic of 0.005 < delta, so they also
"confirm" r. Dummy labels and analytic fixtures only: code checks, not physics.
"""

import json

import pytest

from routeb import cli, fixtures as F, prereg as P
from routeb.tolerance import Settings, calibrate

SMALL = Settings(n_values=(128, 192))
CAL = F.dirac_3d(1.0, 0.3)
DELTA = calibrate(CAL, SMALL).delta_ratio
M = 0.3


def verdict_stat(va_over_vb, r):
    """The verdict statistic of compare_species for data with v0_a / v0_b = va_over_vb."""
    return abs(va_over_vb - r) / (0.5 * (va_over_vb + r))


def species_with_ratio(ratio):
    """Two fixtures whose fitted v0 ratio is ``ratio``: v0 = J * const exactly (E^2 = M^2 + J^2 s(k))."""
    ja, jb = (ratio, 1.0) if ratio >= 1.0 else (1.0, 1.0 / ratio)
    return F.dirac_3d(ja, M), F.dirac_3d(jb, M)


def write(tmp_path, r, alt, settings=SMALL):
    pred = {"model_family": "code-check-family", "rule_id": "CODE-CHECK-NOT-A-RULE",
            "predicted_v0_ratio": r, "alternative_rule_id": "CODE-CHECK-ALTERNATIVE",
            "alternative_v0_ratio": alt}
    P.write_record(CAL, tmp_path, settings, pred)
    return tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME


def test_chatgpt_counterexample_is_refused(tmp_path):
    """r = 10, alternative just above 2 delta in ABSOLUTE terms: must be refused (not resolvable)."""
    r = 10.0
    alt = r + 2.1 * DELTA  # absolute gap 2.1 delta > 2 delta: the 0022a guard let this through
    assert abs(alt - r) > 2 * DELTA                      # premise: the absolute guard passes
    assert verdict_stat(alt, r) <= DELTA                 # premise: data exactly at alt pass r
    with pytest.raises(P.HypothesesNotResolvable, match="not resolvable at this delta"):
        P.compare_species(*species_with_ratio(alt), *write(tmp_path, r, alt))


def test_chatgpt_counterexample_numbers_as_given():
    """The algebra from the review: r = 10, alt = 10.05, delta = 0.01, factor 2."""
    r, alt, delta = 10.0, 10.05, 0.01
    assert abs(alt - r) > 2 * delta                      # absolute guard: passes
    assert verdict_stat(alt, r) == pytest.approx(0.00499, abs=1e-5)
    assert verdict_stat(alt, r) < delta                  # relative verdict: alt data pass r
    assert P.separation_statistic(r, alt) == pytest.approx(verdict_stat(alt, r))
    assert P.separation_statistic(r, alt) <= 2 * delta   # the new guard refuses


@pytest.mark.parametrize("r", [0.01, 0.2, 1.0, 10.0, 100.0])
@pytest.mark.parametrize("sep_over_delta", [1.5, 1.99, 2.01, 3.0, 10.0])
def test_end_to_end_alternative_data_never_pass_the_prediction(tmp_path, r, sep_over_delta):
    """Whenever compare proceeds, data exactly at the alternative must exceed delta (and data at the
    prediction must pass). Whenever it refuses, the alternative really was inside 2 delta."""
    sep = sep_over_delta * DELTA
    alt = r * (1.0 + sep / 2.0) / (1.0 - sep / 2.0)      # relative separation == sep
    rec, lock = write(tmp_path, r, alt)
    if sep_over_delta <= 2:
        with pytest.raises(P.HypothesesNotResolvable):
            P.compare_species(*species_with_ratio(alt), rec, lock)
        return
    at_alt = P.compare_species(*species_with_ratio(alt), rec, lock)
    assert at_alt["verdict"] == "exceeds_delta"
    assert at_alt["statistic"] > DELTA
    at_pred = P.compare_species(*species_with_ratio(r), rec, lock)
    assert at_pred["verdict"] == "within_delta"
    assert at_pred["separation"] == pytest.approx(sep, rel=1e-9)  # reported in the verdict's unit
    # and the other way round: a record that predicts alt must reject data exactly at r
    swapped = write(tmp_path / "swapped", alt, r)
    assert P.compare_species(*species_with_ratio(r), *swapped)["verdict"] == "exceeds_delta"


def test_small_ratios_are_not_over_refused(tmp_path):
    """The absolute guard also refused well separated small ratios: 0.004 vs 0.006 differ by 40 %."""
    r, alt = 0.004, 0.006
    assert abs(alt - r) <= 2 * DELTA                     # the 0022a guard refused this
    out = P.compare_species(*species_with_ratio(alt), *write(tmp_path, r, alt))
    assert out["verdict"] == "exceeds_delta"


def test_separation_statistic_properties():
    for a, b in [(1.0, 1.1), (0.004, 0.006), (10.0, 10.05)]:
        assert P.separation_statistic(a, b) == P.separation_statistic(b, a)
        assert P.separation_statistic(a, b) == pytest.approx(P.separation_statistic(7 * a, 7 * b))
    assert P.separation_statistic(2.0, 2.0) == 0.0


def _relock(rec, lock, d):
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")


def _outdated_cli(rec, lock):
    return cli.main(["compare", "--species-a", "fixture:dirac_3d:J=1,M=0.2",
                     "--species-b", "fixture:dirac_3d:J=1,M=0.5",
                     "--record", str(rec), "--lock", str(lock)])


def test_0022a_shaped_record_is_outdated(tmp_path, capsys):
    """A record written by 0022/0022a (absolute rule text, no separation_statistic) is refused with
    RecordOutdated, exit 2, even when it is correctly locked."""
    rec, lock = write(tmp_path, 1.0, 1.0 + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["delta"].pop("separation_statistic")
    d["delta"]["separation_rule"] = ("compare refuses unless |predicted_v0_ratio - alternative_v0_ratio| "
                                     "> separation_factor * value, and rule_id != alternative_rule_id")
    _relock(rec, lock, d)
    with pytest.raises(P.RecordOutdated, match="relative separating-power guard"):
        P.verify_record(rec, lock)
    with pytest.raises(P.RecordOutdated):
        P.compare_species(*species_with_ratio(1.0), rec, lock)
    assert _outdated_cli(rec, lock) == cli.EXIT_REFUSED == 2
    err = capsys.readouterr().err
    assert "REFUSED (RecordOutdated)" in err and "must be recalibrated" in err


@pytest.mark.parametrize("field", ["separation_statistic", "separation_rule"])
def test_record_with_other_separation_text_is_outdated(tmp_path, field):
    """The locked text must be the text of this code: any other wording means other semantics."""
    rec, lock = write(tmp_path, 1.0, 1.0 + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["delta"][field] = "|a - b| > factor * value"
    _relock(rec, lock, d)
    with pytest.raises(P.RecordOutdated):
        P.verify_record(rec, lock)


def test_0021_message_is_unchanged(tmp_path):
    rec, lock = write(tmp_path, 1.0, 1.0 + 3 * DELTA)
    d = json.loads(rec.read_text())
    d["delta"].pop("separation_factor")
    _relock(rec, lock, d)
    with pytest.raises(P.RecordOutdated, match="record predates the separating-power guard and must be recalibrated"):
        P.verify_record(rec, lock)


def test_separation_factor_still_at_least_one_default_two():
    assert Settings().separation_factor == 2.0
    Settings(separation_factor=1.0).validate()
    with pytest.raises(ValueError):
        Settings(separation_factor=0.999).validate()


def test_guard_text_and_code_agree(tmp_path):
    """Locked statistic text names the same expression the code evaluates."""
    rec, _ = write(tmp_path, 1.0, 1.0 + 3 * DELTA)
    d = json.loads(rec.read_text())["delta"]
    assert d["separation_statistic"] == P.SEPARATION_STATISTIC
    assert d["statistic"].startswith("|v0_a - r*v0_b| / (0.5*(v0_a + r*v0_b))")
    assert "0.5*(alternative_v0_ratio + r)" in d["separation_statistic"]
