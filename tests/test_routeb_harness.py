"""Code verification of the routeb numerics against analytic fixtures.

CODE CHECKS ONLY: the fixtures below have known exact dispersions. Recovering their
v0 shows the extraction code works; it is not a physics result and says nothing
about any species or rule.
"""

import math

import numpy as np
import pytest

from routeb import dispersion as D
from routeb import fixtures as F
from routeb.dispersion import BlochModel
from routeb.tolerance import Settings, calibrate, ceil_sig, fp_relative_bound

KMAX, NREF = 0.8, 256


def one_band(fn, dim=1, name="code-check-1band"):
    return BlochModel(name, dim, "hamiltonian", lambda k: np.array([[fn(k)]]))


@pytest.mark.parametrize("model,v0", [
    (F.dirac_3d(1.7, 0.3), 1.7), (F.dirac_3d(1.0, 0.0), 1.0), (F.dirac_2d(2.0, 0.3), 2.0),
    (F.toy_1d(0.6, 0.2), 0.6), (F.dirac_3d_qca(1.0, 0.4, 0.5), 0.5)])
def test_code_check_recovers_v0_within_delta(model, v0):
    cal = calibrate(model)
    assert abs(cal.v0_ref - v0) / v0 <= cal.delta
    assert cal.delta < 0.02  # sanity: tolerance is small for an exact analytic dispersion
    assert cal.leading_n == 2 and cal.n_matches_spec and cal.sign == "negative"
    ex = D.extract(model, NREF, KMAX)
    for nm, v in ex.v0_by_direction.items():
        assert abs(v - v0) / v0 <= 2 * cal.delta, nm


def test_code_check_quartic_coefficients_by_direction():
    # E^2 = J^2 sum sin^2 k_i  =>  b = -J^2 * sum d_i^4 / (3 |d|^4): -1/3, -1/6, -1/9
    J = 1.3
    ex = D.extract(F.dirac_3d(J, 0.2), NREF, 0.4)
    best = D.fit_e2(*D._stack(ex.samples), D.SPEC_N)
    for b, expect in zip(best.b, (-1 / 3, -1 / 6, -1 / 9)):
        assert b == pytest.approx(expect * J ** 2, rel=0.05)


def test_positive_correction_sign_and_other_order_are_diagnosed():
    pos = one_band(lambda k: math.sqrt(0.04 + k[0] ** 2 + 0.5 * k[0] ** 4))
    ex = D.extract(pos, 128, 0.6)
    assert ex.leading_n == 2 and ex.sign == "positive"
    cub = one_band(lambda k: math.sqrt(0.04 + k[0] ** 2 + 0.3 * abs(k[0]) ** 5))
    ex3 = D.extract(cub, 128, 0.6)
    assert ex3.leading_n == 3 and not ex3.n_matches_spec


def test_doubler_exclusion():
    m = F.dirac_3d(1.0, 0.0)
    with pytest.raises(D.DoublerExclusionError):
        D.sample_direction(m, "axis", (1, 0, 0), 128, 3.0)
    with pytest.raises(D.DoublerExclusionError):
        D.check_window(math.pi / 2 + 1e-6)
    D.check_window(math.pi / 2)
    ex = D.extract(m, 64, math.pi / 2)
    for s in ex.samples:
        assert np.all(np.abs(D._wrap(s.k)) <= D.DOUBLER_GUARD + 1e-12)
    # why the criterion matters: a window reaching the doubler region biases v0
    kappa = np.linspace(0, 3.0, 80)
    e2 = np.sin(kappa) ** 2
    bad = D.fit_e2(kappa, e2, np.zeros(kappa.size, int)).v0sq
    good = D.fit_e2(kappa[kappa <= 0.8], e2[kappa <= 0.8], np.zeros((kappa <= 0.8).sum(), int)).v0sq
    assert abs(good - 1) < 1e-2 < abs(bad - 1)


def test_branch_continuity_follows_the_branch_not_the_sort():
    def mat(k):
        return np.diag([1.0 + 0.2 * k[0] ** 2, 1.5 - 2.0 * k[0]]).astype(complex)
    m = BlochModel("code-check-crossing", 1, "hamiltonian", mat)
    k = [np.array([2 * math.pi * n / 128]) for n in range(16)]
    br = D.track_branch(m, k)
    assert np.allclose(br.energy, [1.0 + 0.2 * x[0] ** 2 for x in k], atol=1e-12)
    naive = [D.band_candidates(m, x)[0] for x in k]
    assert not np.allclose(naive, br.energy, atol=1e-3)  # sorting would switch bands


def test_branch_loss_fails_closed():
    m = one_band(lambda k: 1.0 + (1.0 if k[0] > 0.3 else 0.0))
    with pytest.raises(D.BranchTrackingError):
        D.sample_direction(m, "axis", (1,), 128, 0.8)


def test_bad_inputs_are_refused():
    with pytest.raises(D.FitError):
        D.sample_direction(F.dirac_3d(), "body_diagonal", (1, 1, 1), 32, 0.4)
    nonherm = BlochModel("code-check-bad", 1, "hamiltonian", lambda k: np.array([[0, 1], [0, 0]]))
    with pytest.raises(ValueError):
        D.band_candidates(nonherm, np.zeros(1))
    with pytest.raises(D.FitError):
        D.fit_e2(np.array([0, .1, .2]), np.array([0, .01, .04]), np.zeros(3, int))


def test_determinism_bitwise():
    m = F.dirac_3d(1.0, 0.3)
    a, b = D.extract(m, 128, 0.7), D.extract(m, 128, 0.7)
    assert a.v0 == b.v0 and np.array_equal(a.e2, b.e2)
    ca, cb = calibrate(m), calibrate(m)
    assert (ca.delta_raw, ca.components) == (cb.delta_raw, cb.components)


def test_delta_formula_and_fp_bound():
    m = F.dirac_3d(1.0, 0.3)
    s = Settings()
    cal = calibrate(m, s)
    u = cal.components
    assert cal.delta_raw == pytest.approx(s.coverage_factor * math.sqrt(sum(v * v for v in u.values())))
    assert cal.delta == ceil_sig(cal.delta_raw) >= cal.delta_raw > 0
    # eps-level perturbations of the E^2 samples stay below the u_fp bound
    ex = D.extract(m, s.n_ref, s.k_max)
    kappa, e2, groups = D._stack(ex.samples)
    base = D.fit_e2(kappa, e2, groups).v0
    bound = fp_relative_bound(ex, s.fp_constant)
    rng = np.random.default_rng(0)
    for _ in range(20):
        eps = np.finfo(float).eps
        pert = e2 * (1 + eps * rng.uniform(-4, 4, e2.size))
        assert abs(D.fit_e2(kappa, pert, groups).v0 - base) / base <= bound
    assert u["u_window"] > u["u_fp"] and u["u_N"] > u["u_fp"]


def test_ceil_sig():
    assert ceil_sig(0.001231) == 0.00124 and ceil_sig(0.00123) == 0.00123 and ceil_sig(12.01) == 12.1
    with pytest.raises(ValueError):
        ceil_sig(0.0)


def test_calibrate_takes_one_model_only():
    with pytest.raises(TypeError):
        calibrate([F.dirac_3d(1, 0), F.dirac_3d(2, 0)])
