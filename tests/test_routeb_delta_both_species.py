"""0023: the locked delta must account for BOTH species; label invariance; edge cases of the guard and verdict.

Analytic fixtures and dummy labels only: code checks, not species, not physics. The 1D Dirac QCA below
(cos(omega) = cos(theta) cos(k)) has the exact low-k speed v0^2 = theta cot(theta) (Marie Curie's
derivation as used in Emmy's note; here it only serves as a known correct ratio).
"""

import json
import math
from types import SimpleNamespace

import numpy as np
import pytest

from routeb import cli, fixtures as F, prereg as P
from routeb.dispersion import BlochModel
from routeb.tolerance import Settings, calibrate, ratio_delta

SET = Settings(n_values=(128, 192, 256))


def dirac_qca_1d(theta):
    def u(k):
        c, s, kk = math.cos(theta), math.sin(theta), float(k[0])
        return np.array([[np.exp(-1j * kk) * c, -1j * s], [-1j * s, np.exp(1j * kk) * c]])
    return BlochModel(f"code-check:dirac_qca_1d(theta={theta})", 1, "unitary", u)


def v0sq(theta):
    return theta / math.tan(theta)


A_QCA, B_QCA = dirac_qca_1d(0.5), dirac_qca_1d(0.1)
R_QCA = math.sqrt(v0sq(0.5) / v0sq(0.1))              # known correct low-k ratio
ALT_QCA = math.cos(0.5) / math.cos(0.1)               # ratio of maximum group velocities (a different quantity)


def write(tmp_path, calibration_model, r, alt, settings=SET, factor=None):
    pred = {"model_family": "code-check-family", "rule_id": "R", "predicted_v0_ratio": r,
            "alternative_rule_id": "ALT", "alternative_v0_ratio": alt}
    P.write_record(calibration_model, tmp_path, settings, pred)
    return tmp_path / P.RECORD_NAME, tmp_path / P.LOCK_NAME


def test_light_calibration_is_refused_for_the_heavy_species(tmp_path):
    """delta from theta = 0.1 alone (about 4e-6) is far below the extraction noise of theta = 0.5
    (about 9e-5). Without the compare-time check the CORRECT prediction ends as exceeds_delta (found by Edsger)."""
    cal_a, cal_b = calibrate(A_QCA, SET), calibrate(B_QCA, SET)
    assert cal_b.delta_raw < 1e-5 < 5e-5 < cal_a.delta_raw   # the premise
    rec, lock = write(tmp_path, B_QCA, R_QCA, ALT_QCA)
    with pytest.raises(P.DeltaTooSmall, match="does not account for both species"):
        P.compare_species(A_QCA, B_QCA, rec, lock)


def test_heavy_calibration_accounts_for_both_and_the_correct_prediction_passes(tmp_path):
    rec, lock = write(tmp_path, A_QCA, R_QCA, ALT_QCA)
    out = P.compare_species(A_QCA, B_QCA, rec, lock)
    assert out["verdict"] == "within_delta"                # no false exceeds_delta
    assert out["statistic"] < 1e-3
    assert out["delta"] >= out["delta_both_species"]
    # the other candidate, a ratio of maximum group velocities, is rejected by the same data
    rec2, lock2 = write(tmp_path / "alt", A_QCA, ALT_QCA, R_QCA)
    assert P.compare_species(A_QCA, B_QCA, rec2, lock2)["verdict"] == "exceeds_delta"


def test_delta_check_is_independent_of_the_measured_ratio(tmp_path):
    """The refusal depends on single-species calibrations only: same refusal for any registered ratio."""
    for i, (r, alt) in enumerate([(R_QCA, ALT_QCA), (ALT_QCA, R_QCA), (1.0, 3.0)]):
        rec, lock = write(tmp_path / str(i), B_QCA, r, alt)
        with pytest.raises(P.DeltaTooSmall):
            P.compare_species(A_QCA, B_QCA, rec, lock)


def test_ratio_delta_is_quadrature_and_calibration_value_is_sqrt2_raw():
    ca, cb = calibrate(A_QCA, SET), calibrate(B_QCA, SET)
    raw, delta = ratio_delta(ca, cb)
    assert raw == pytest.approx(math.hypot(ca.delta_raw, cb.delta_raw))
    assert delta >= raw > max(ca.delta_raw, cb.delta_raw)
    # calibrating on the noisier species always suffices for the pair; on the quieter one it does not
    assert ca.delta_ratio >= delta > cb.delta_ratio
    assert ca.delta_ratio_raw == pytest.approx(math.sqrt(2) * ca.delta_raw)


def test_record_locks_the_ratio_delta_and_its_rule(tmp_path):
    rec, _ = write(tmp_path, A_QCA, R_QCA, ALT_QCA)
    d = json.loads(rec.read_text())["delta"]
    cal = calibrate(A_QCA, SET)
    assert d["value"] == cal.delta_ratio and d["single_species_value"] == cal.delta
    assert d["ratio_delta_rule"] == P.RATIO_DELTA_CHECK
    assert "quadrature" in d["ratio_delta_rule"] and "sqrt(2)" in d["ratio_delta_rule"]


def test_0023_text_is_locked_old_record_without_ratio_delta_rule_is_outdated(tmp_path):
    rec, lock = write(tmp_path, A_QCA, R_QCA, ALT_QCA)
    d = json.loads(rec.read_text())
    d["delta"].pop("ratio_delta_rule")
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    with pytest.raises(P.RecordOutdated):
        P.verify_record(rec, lock)


# ---- ChatGPT / Edsger counterexamples through compare (exit 2) ---------------------------------

def _settings_for_delta(target):
    """coverage_factor such that the locked ratio delta is about ``target`` for the dirac_3d fixture."""
    u = calibrate(F.dirac_3d(1.0, 0.3), Settings(n_values=(128, 192), coverage_factor=1.0)).delta_raw
    return Settings(n_values=(128, 192), coverage_factor=target / (math.sqrt(2) * u))


def _ratio_species(ratio):
    ja, jb = (ratio, 1.0) if ratio >= 1.0 else (1.0, 1.0 / ratio)
    return F.dirac_3d(ja, 0.3), F.dirac_3d(jb, 0.3)


def test_edsger_case_10_10p05_at_delta_0p01_is_refused(tmp_path, capsys):
    st = _settings_for_delta(0.01)
    rec, lock = write(tmp_path, F.dirac_3d(1.0, 0.3), 10.0, 10.05, st)
    delta = json.loads(rec.read_text())["delta"]["value"]
    assert delta == pytest.approx(0.01, abs=2e-4)
    assert abs(10.05 - 10.0) > 2 * delta                  # the 0022a guard accepted this
    with pytest.raises(P.HypothesesNotResolvable):
        P.compare_species(*_ratio_species(10.05), rec, lock)
    args = ["compare", "--species-a", "fixture:dirac_3d:J=10.05,M=0.3",
            "--species-b", "fixture:dirac_3d:J=1,M=0.3", "--record", str(rec), "--lock", str(lock)]
    assert cli.main(args) == cli.EXIT_REFUSED == 2
    assert "REFUSED (HypothesesNotResolvable)" in capsys.readouterr().err


def test_edsger_case_10_10p03_at_default_calibration_is_refused(tmp_path):
    rec, lock = write(tmp_path, F.dirac_3d(1.0, 0.3), 10.0, 10.03, Settings(n_values=(128, 192)))
    with pytest.raises(P.HypothesesNotResolvable):
        P.compare_species(*_ratio_species(10.03), rec, lock)


# ---- label invariance (swap a <-> b: r -> 1/r, alt -> 1/alt) -----------------------------------

@pytest.mark.parametrize("r,alt", [(10.0, 10.03), (0.004, 0.006), (1.0, 1.01), (3.0, 3.5), (7.0, 2.0)])
@pytest.mark.parametrize("sep_over_delta", [0.5, 1.99, 2.01, 5.0])
def test_label_swap_gives_the_same_guard_decision(r, alt, sep_over_delta):
    """The guard statistic is symmetric in (r, alt) and invariant under r -> 1/r, alt -> 1/alt."""
    sep = sep_over_delta * 0.00389
    alt2 = r * (1 + sep / 2) / (1 - sep / 2) if alt > r else r * (1 - sep / 2) / (1 + sep / 2)
    s1 = P.separation_statistic(r, alt2)
    s2 = P.separation_statistic(1.0 / r, 1.0 / alt2)
    assert s1 == pytest.approx(s2, rel=1e-12) and s1 == pytest.approx(sep, rel=1e-9)
    required = 2 * 0.00389
    assert (s1 > required) == (s2 > required)


def test_label_swap_end_to_end(tmp_path):
    """Swapping the species and inverting both registered ratios gives the same accept/refuse and verdict."""
    r, alt = 1.0, 1.0 + 3 * 0.0055
    alt = r * (1 + 3 * 0.0055 / 2) / (1 - 3 * 0.0055 / 2)
    out = []
    for i, (rr, aa, a, b) in enumerate([(r, alt, *_ratio_species(alt)), (1 / r, 1 / alt, *reversed(_ratio_species(alt)))]):
        rec, lock = write(tmp_path / str(i), F.dirac_3d(1.0, 0.3), rr, aa, Settings(n_values=(128, 192)))
        res = P.compare_species(a, b, rec, lock)
        out.append((res["verdict"], res["statistic"]))
    assert out[0][0] == out[1][0] == "exceeds_delta"
    assert out[0][1] == pytest.approx(out[1][1], rel=1e-9)


# ---- edges of the verdict and the guard (dyadic values) ----------------------------------------

def fake_extract(v0):
    return SimpleNamespace(model="fake", v0=v0, leading_n=2, n_matches_spec=True, v0_by_direction={}, sign="negative",
                           sign_by_direction={})


def test_verdict_edge_stat_equal_delta_is_within_delta(tmp_path, monkeypatch):
    """stat == delta exactly -> within_delta (verdict uses <=), while the guard needs sep > factor * delta.

    Locked values are rewritten to exact dyadic numbers (delta 1, factor 1, r = 1, alt = 7): va = 3, vb = 1
    give stat = |3 - 1| / (0.5 * 4) = 1 exactly; the separation 6 / 4 = 1.5 > 1.
    """
    rec, lock = write(tmp_path, A_QCA, 1.0, 7.0)
    d = json.loads(rec.read_text())
    d["delta"]["value"], d["delta"]["separation_factor"] = 1.0, 1.0
    data = P.record_bytes(d)
    rec.write_bytes(data)
    lock.write_text(f"{P.sha256_bytes(data)}  {rec.name}\n")
    vals = iter([3.0, 1.0])
    monkeypatch.setattr(P, "extract", lambda *a, **k: fake_extract(next(vals)))
    out = P.compare_species(A_QCA, B_QCA, rec, lock)
    assert out["statistic"] == 1.0 == out["delta"] and out["verdict"] == "within_delta"
    assert out["separation"] == 1.5 > out["separation_required"] == 1.0


def test_guard_edge_just_above_proceeds_just_below_refuses_in_both_orientations(tmp_path):
    cal = calibrate(F.dirac_3d(1.0, 0.3), Settings(n_values=(128, 192)))
    delta = cal.delta_ratio
    for name, sep, ok in [("lo", 2 * delta * 0.9999, False), ("hi", 2 * delta * 1.0001, True)]:
        for i, (r, alt) in enumerate([(1.0, (1 + sep / 2) / (1 - sep / 2)), ((1 - sep / 2) / (1 + sep / 2), 1.0)]):
            rec, lock = write(tmp_path / f"{name}{i}", F.dirac_3d(1.0, 0.3), r, alt, Settings(n_values=(128, 192)))
            if ok:
                P.compare_species(F.dirac_3d(1.0, 0.2), F.dirac_3d(1.0, 0.5), rec, lock)
            else:
                with pytest.raises(P.HypothesesNotResolvable):
                    P.compare_species(F.dirac_3d(1.0, 0.2), F.dirac_3d(1.0, 0.5), rec, lock)
