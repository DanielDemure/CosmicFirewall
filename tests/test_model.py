"""ML/Bekenstein ratio checked against closed forms, and parity with the original script."""

import importlib.util
import math
import random

import pytest

from routea import model

from conftest import ATOL, RTOL, SKELETON

C, HBAR, PI, LN2 = model.C, model.HBAR, math.pi, math.log(2)


def _load_skeleton():
    spec = importlib.util.spec_from_file_location("python_toy_skeleton", SKELETON)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)  # guarded by __main__, so only defines names
    return mod


def test_ratio_equals_closed_form_on_default_point():
    R, E = 1.0, 1e2
    ratio = model.margolus_levitin_ops(E) / model.bekenstein_bits(R, E)
    assert ratio == pytest.approx(C * LN2 / (PI**2 * R), rel=RTOL, abs=ATOL)


def test_ratio_equals_closed_form_random_points_fixed_seed():
    rng = random.Random(20261205)  # fixed seed: the test is deterministic
    for _ in range(500):
        E = 10 ** rng.uniform(-6, 12)
        R = 10 ** rng.uniform(-9, 3)
        got = model.ops_per_bit(R, E)
        want = model.ops_per_bit_closed_form(R)
        assert got == pytest.approx(want, rel=RTOL, abs=ATOL), (E, R)


def test_ratio_is_independent_of_energy():
    R = 0.37
    values = [model.ops_per_bit(R, E) for E in (1e-9, 1e-3, 1.0, 1e3, 1e9)]
    for v in values:
        assert v == pytest.approx(values[0], rel=RTOL, abs=ATOL)


def test_ratio_scales_as_inverse_radius():
    E = 5.0
    for R in (1e-6, 1e-3, 1.0, 40.0):
        assert model.ops_per_bit(10 * R, E) * 10 == pytest.approx(model.ops_per_bit(R, E), rel=RTOL)


def test_ratio_times_radius_is_a_fixed_speed():
    # ops_per_bit * R = c ln2 / pi^2 ~= 0.0702 c  (a speed; see docs/route-a-findings.md F2)
    v = model.ops_per_bit(2.5, 3.0) * 2.5
    assert v == pytest.approx(C * LN2 / PI**2, rel=RTOL)
    assert v / C == pytest.approx(0.07023, abs=1e-5)


def test_process_time_over_cross_time_identity():
    # docs/2026-07-31 section 2: T_process = I_max / R_ops = 1 / ops_per_bit = pi^2 R / (c ln2)
    R, E = 0.8, 12.0
    t_process = model.bekenstein_bits(R, E) / model.margolus_levitin_ops(E)
    assert t_process == pytest.approx(PI**2 * R / (C * LN2), rel=RTOL)
    assert t_process * model.ops_per_bit(R, E) == pytest.approx(1.0, rel=RTOL)
    # T_process >= R / v_max  <=>  v_max >= c ln2 / pi^2  (a LOWER bound on v_max)
    v_min = R / t_process
    assert v_min == pytest.approx(C * LN2 / PI**2, rel=RTOL)


def test_individual_bounds_closed_form():
    E, R = 7.0, 0.25
    assert model.margolus_levitin_ops(E) == pytest.approx(2 * E / (PI * HBAR), rel=RTOL)
    assert model.bekenstein_bits(R, E) == pytest.approx(2 * PI * R * E / (HBAR * C * LN2), rel=RTOL)


def test_constants_match_skeleton():
    sk = _load_skeleton()
    assert model.HBAR == sk.hbar
    assert model.PI == sk.pi
    assert model.LN2 == sk.ln2


@pytest.mark.parametrize("R,E", [(1.0, 1e2), (1e-6, 1e-3), (10.0, 1e6), (0.01, 1.0)])
def test_bit_identical_to_original_skeleton(R, E):
    sk = _load_skeleton()
    assert model.margolus_levitin_ops(E) == sk.margolus_levitin_ops(E)
    assert model.bekenstein_bits(R, E) == sk.bekenstein_bits(R, E)
    ops, bits = sk.margolus_levitin_ops(E), sk.bekenstein_bits(R, E)
    assert model.ops_per_bit(R, E) == ops / bits


def test_zero_energy_guard_matches_skeleton():
    # skeleton: `ops/bits if bits>0 else inf`
    assert model.ops_per_bit(1.0, 0.0) == math.inf


def test_csv_ops_per_bit_equals_c_ln2_over_pi2_R_independent_of_E():
    """Algebraic check on the committed numbers: ops_per_bit == c*ln2/(pi^2*R) for every
    (E, R) row of ops_per_bit.csv, whatever E is.

    Circularity note: c is not derived here. It enters through the Bekenstein bound
    (2 pi R E / (hbar c ln2)); the ML bound has no c. The ratio therefore just returns c
    (times ln2/pi^2 / R), which is why the E curves in the plot coincide.
    """
    from routea import sweep

    from conftest import ORIG_CSV

    rows = sweep.read_csv(ORIG_CSV)
    assert len({r.E for r in rows}) == 4
    for r in rows:
        assert r.ops_per_bit == pytest.approx(C * LN2 / (PI**2 * r.R), rel=RTOL, abs=ATOL), (r.E, r.R)
    # E-independence: for each R, all E rows agree
    for R in {r.R for r in rows}:
        vals = [r.ops_per_bit for r in rows if r.R == R]
        assert max(vals) == pytest.approx(min(vals), rel=1e-12)


def test_changing_c_changes_the_ratio_proportionally():
    """c enters only through the Bekenstein bound: scaling c by k scales bits by 1/k and the
    ratio by k (circularity: the 'result' is the input c)."""
    R, E = 1.0, 1e2
    base = model.margolus_levitin_ops(E) / model.bekenstein_bits(R, E)
    for k in (0.5, 2.0, 10.0):
        scaled = model.margolus_levitin_ops(E) / model.bekenstein_bits(R, E, c=model.C * k)
        assert scaled == pytest.approx(base * k, rel=RTOL)
    # ML ops do not depend on c at all
    assert model.margolus_levitin_ops(E) == 2 * E / (PI * HBAR)


def test_csv_has_exactly_five_unique_ops_per_bit_values_one_per_R():
    """For each R, ops_per_bit is the same for all 4 energies (within float tolerance), so the
    20-row CSV carries exactly 5 distinct values (one per radius)."""
    from routea import sweep

    from conftest import ORIG_CSV

    rows = sweep.read_csv(ORIG_CSV)
    Rs = sorted({r.R for r in rows})
    assert len(Rs) == 5
    reps = []
    for R in Rs:
        vals = [r.ops_per_bit for r in rows if r.R == R]
        assert len(vals) == 4
        for v in vals:
            assert v == pytest.approx(vals[0], rel=RTOL, abs=ATOL), R
        reps.append(vals[0])
    # distinct across R: collapse values equal within tolerance -> exactly 5 clusters
    clusters = []
    for v in sorted(r.ops_per_bit for r in rows):
        if not clusters or v != pytest.approx(clusters[-1], rel=1e-9):
            clusters.append(v)
    assert len(clusters) == 5
    # and the exact-float view: more than 5 raw strings is expected (last-digit noise), never fewer
    assert len({r.ops_per_bit for r in rows}) >= 5
