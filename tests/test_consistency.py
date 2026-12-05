"""Tests that must FAIL if the algebra the technical note / framework rely on changes.

TN-04: substituting nu_ML/I_max into T_proc >= T_cross gives a LOWER bound on v.
Planck: l_P / t_P == c.   Bremermann: 2 m c^2/(pi hbar) over m c^2/h is exactly 4.
"""

import math

import pytest

from routea import bounds, model

C, PI, LN2 = model.C, model.PI, model.LN2


# --- TN-04 -----------------------------------------------------------------------------------
@pytest.mark.parametrize("L,E", [(1.0, 100.0), (1e-6, 1e-3), (10.0, 1e6), (0.37, 5.0)])
def test_TN04_substitution_gives_lower_bound_c_ln2_over_pi2(L, E):
    """T_proc = I_max/nu_ML (assumption A4), T_cross = L/v. T_proc >= T_cross  <=>  v >= L/T_proc."""
    t_proc = model.I_max(L, E) / model.nu_ML(E)
    v_lower = L / t_proc
    assert v_lower == pytest.approx(C * LN2 / PI**2, rel=1e-12)
    assert v_lower / C == pytest.approx(LN2 / PI**2, rel=1e-12)
    assert 0.0702 < v_lower / C < 0.0703  # ~ 0.0702 c

    def satisfied(v):
        return t_proc >= L / v  # the inequality as written (v = v_max)

    assert satisfied(v_lower * (1 + 1e-9))      # above the bound: holds
    assert satisfied(C)                          # v = c holds
    assert satisfied(1e30 * C)                   # arbitrarily large v holds: it is a LOWER bound,
    assert satisfied(math.inf)                   # so it cannot force a finite v
    assert not satisfied(v_lower * (1 - 1e-9))   # below the bound: violated


def test_TN04_is_not_an_upper_bound():
    t_proc = model.I_max(1.0, 100.0) / model.nu_ML(100.0)
    assert t_proc >= 1.0 / math.inf  # holds for infinite v (T_cross = 0): no finiteness follows


# --- Planck: l_P / t_P = c -------------------------------------------------------------------
def test_planck_length_over_time_equals_c():
    ratio = bounds.planck_length() / bounds.planck_time()
    assert ratio == pytest.approx(C, rel=1e-12)


def test_planck_ratio_equals_c_for_any_hbar_G():
    for hbar in (bounds.HBAR_EXACT, model.HBAR, 3.3e-34):
        for G in (bounds.G, 1.0, 2.5e-9):
            assert bounds.planck_length(hbar, G) / bounds.planck_time(hbar, G) == pytest.approx(C, rel=1e-12)


def test_planck_ratio_with_codata_tabulated_values():
    # tabulated 7-digit values: limited by their own rounding (1e-6), not by the algebra
    ratio = bounds.PLANCK_LENGTH_CODATA / bounds.PLANCK_TIME_CODATA
    assert ratio == pytest.approx(C, rel=1e-6)


def test_planck_ratio_detects_a_wrong_exponent():
    wrong_tp = math.sqrt(bounds.HBAR_EXACT * bounds.G / C**4)  # c^4 instead of c^5
    assert bounds.planck_length() / wrong_tp != pytest.approx(C, rel=1e-6)


# --- Bremermann factor 4 ---------------------------------------------------------------------
@pytest.mark.parametrize("m", [1.0, 1e-3, 5.972e24])
def test_bremermann_ml_form_over_h_form_is_exactly_four(m):
    factor = bounds.nu_B_ML_form(m) / bounds.nu_B_h_form(m)
    assert factor == pytest.approx(4.0, rel=4e-16)  # within 2 ulp of 4 (float rounding only)
    assert bounds.bremermann_factor(m) == pytest.approx(4.0, rel=4e-16)


def test_bremermann_factor_is_four_because_h_equals_2pi_hbar():
    # algebra: (2 m c^2/(pi hbar)) / (m c^2/h) = 2h/(pi hbar) = 4  iff  h = 2 pi hbar
    for h in (bounds.H, 1.0, 7.3e-34):
        assert bounds.bremermann_factor(h=h, hbar=h / (2 * PI)) == pytest.approx(4.0, rel=4e-16)


def test_bremermann_factor_with_rounded_repo_hbar_is_not_exactly_four():
    # documents the 6.13e-10 effect of the rounded hbar in the toy script; this is why the
    # exact value h/(2 pi) is used for this identity
    f = bounds.bremermann_factor(hbar=model.HBAR)
    assert f != pytest.approx(4.0, rel=1e-12)
    assert f == pytest.approx(4.0, rel=2e-9)
