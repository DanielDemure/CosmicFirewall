"""Mode (a) harness: sign-matched statistic, margin, certified lower bound, verdict."""

import math

import numpy as np
import pytest

from modea import geometry as G
from modea import statistic as S


def fib(n, upper_only=False):
    i = np.arange(n) + 0.5
    phi = np.arccos(1 - 2 * i / n)
    th = math.pi * (1 + 5 ** 0.5) * i
    k = np.stack([np.cos(th) * np.sin(phi), np.sin(th) * np.sin(phi), np.cos(phi)], 1)
    return k[k[:, 2] > 0] if upper_only else k


def srcs(k, b_sub=1.0, b_sup=1.0):
    return [S.Source(f"S{i}", f"T{i}", "test", tuple(float(x) for x in v), b_sub, b_sup)
            for i, v in enumerate(k)]


def body_diag_rotation_to(k):
    """A rotation R with R^T k = (1,1,1)/sqrt(3)  (so f = +zeta_max)."""
    d = np.ones(3) / math.sqrt(3)
    k = np.asarray(k, float)
    v = np.cross(d, k)
    s, c = np.linalg.norm(v), float(d @ k)
    return G.rotvec_to_matrix(v / s * math.atan2(s, c))  # R d = k


def test_sign_matching_per_automaton():
    k = np.array([[0.3, -0.5, 0.8]]); k /= np.linalg.norm(k)
    src = srcs(k, b_sub=0.2, b_sup=0.5)
    r = body_diag_rotation_to(k[0])[None]          # f = +zeta_max
    assert G.f_zeta(G.lattice_components(r, k))[0, 0] == pytest.approx(G.ZETA_MAX)
    # A+: f > 0 subluminal -> b_sub; A-: f > 0 superluminal -> b_sup
    assert S.h_per_source(r, src, "A+")[0, 0] == pytest.approx(G.ZETA_MAX / (math.sqrt(3) * 0.2))
    assert S.h_per_source(r, src, "A-")[0, 0] == pytest.approx(G.ZETA_MAX / (math.sqrt(3) * 0.5))
    # f < 0: flip the direction seen by the lattice (rotate by pi about the (1,1,1)-perpendicular)
    r2 = r @ G.rotvec_to_matrix(np.array([1.0, -1.0, 0.0]) / math.sqrt(2) * math.pi)
    assert G.f_zeta(G.lattice_components(r2, k))[0, 0] == pytest.approx(-G.ZETA_MAX)
    assert S.h_per_source(r2, src, "A+")[0, 0] == pytest.approx(G.ZETA_MAX / (math.sqrt(3) * 0.5))
    assert S.h_per_source(r2, src, "A-")[0, 0] == pytest.approx(G.ZETA_MAX / (math.sqrt(3) * 0.2))
    with pytest.raises(ValueError):
        S.h_per_source(r, src, "A0")


def test_h_linear_in_a_over_lp():
    rng = np.random.default_rng(5)
    k = rng.normal(size=(4, 3)); k /= np.linalg.norm(k, axis=1, keepdims=True)
    src = srcs(k, 0.3, 0.7)
    r = G.random_rotations(rng, 50)
    assert np.allclose(S.h_stat(r, src, "A+", math.sqrt(3)), math.sqrt(3) * S.h_stat(r, src, "A+", 1.0))


def test_source_validation():
    with pytest.raises(ValueError):
        S.Source("x", "R", "l", (1.0, 0.0, 0.0), 0.0, 1.0)
    with pytest.raises(ValueError):
        S.Source("x", "R", "l", (1.0, 1.0, 0.0), 1.0, 1.0)


def test_h_i_lipschitz_with_min_bound_including_sign_flips():
    """|h_i(R1) - h_i(R2)| <= (a/l_P) L / (sqrt3 min b) * angle(R1, R2), across nodal planes."""
    rng = np.random.default_rng(6)
    k = rng.normal(size=(5, 3)); k /= np.linalg.norm(k, axis=1, keepdims=True)
    src = [S.Source(f"S{i}", "T", "t", tuple(v), float(bs), float(bp))
           for i, (v, bs, bp) in enumerate(zip(k, rng.uniform(0.05, 1, 5), rng.uniform(0.05, 1, 5)))]
    r1 = G.random_rotations(rng, 5000)
    w = rng.normal(size=(5000, 3)) * 0.05
    r2 = np.einsum("mij,mjk->mik", r1, np.array([G.rotvec_to_matrix(x) for x in w]))
    ang = G.rotation_angle(r1, r2)
    for a in (1.0, math.sqrt(3)):
        d = np.abs(S.h_per_source(r1, src, "A+", a) - S.h_per_source(r2, src, "A+", a)).max(axis=1)
        assert np.all(d <= S.lipschitz_constant(src, a) * ang + 1e-14)
        fz1 = G.f_zeta(G.lattice_components(r1, k)); fz2 = G.f_zeta(G.lattice_components(r2, k))
        assert np.any(np.sign(fz1) != np.sign(fz2))  # the sample does cross nodal planes


def test_margin_uses_min_bound_and_proven_L():
    k = np.eye(3)[[0]]
    src = srcs(k, b_sub=0.4, b_sup=0.25)
    n = 10
    expect = 2.0 * (1 / math.sqrt(3)) / (math.sqrt(3) * 0.25) * G.covering_radius_rad(n)
    assert S.margin(src, n, a_over_lp=2.0) == pytest.approx(expect, rel=1e-15)


@pytest.mark.parametrize("seed", [11, 12, 13])
def test_lower_bound_is_below_true_minimum(seed):
    """Own test for the lower bound: grid_min - margin (coarse grid) never exceeds h(R)
    anywhere we can evaluate it (a fine grid plus random rotations), so it is <= true min."""
    rng = np.random.default_rng(seed)
    k = rng.normal(size=(5, 3)); k /= np.linalg.norm(k, axis=1, keepdims=True)
    src = [S.Source(f"S{i}", "T", "t", tuple(v), float(bs), float(bp))
           for i, (v, bs, bp) in enumerate(zip(k, rng.uniform(0.02, 0.2, 5), rng.uniform(0.02, 0.2, 5)))]
    for aut in S.AUTOMATA:
        cert = S.certify(src, aut, n_grid=6, a_over_lp=40.0)
        fine = S.grid_min(src, aut, n_grid=24, a_over_lp=40.0).value
        rnd = float(S.h_stat(G.random_rotations(rng, 20000), src, aut, 40.0).min())
        assert cert.lower_bound <= min(fine, rnd)
        assert cert.grid_min >= fine - S.margin(src, 6, 40.0) - 1e-12  # grids agree within margin
        assert cert.lower_bound == pytest.approx(cert.grid_min - cert.margin, rel=1e-15)


def test_verdict_rule():
    assert S.verdict_from_lower_bound(1.0000001) == S.VERDICT_RULED_OUT
    assert S.verdict_from_lower_bound(1.0) == S.VERDICT_UNDECIDED
    assert S.verdict_from_lower_bound(0.5) == S.VERDICT_UNDECIDED


def test_known_minimum_control_just_below_one_is_not_ruled_out():
    """300 near-uniform directions, equal bounds b. For every R, max_i h_i <= (a/l_P) zeta_max /
    (sqrt3 b), so with a/l_P = 0.99 * 9 b the TRUE minimum is <= 0.99 < 1 by construction.
    It must stay 'onbeslist'."""
    k = fib(300)
    src = srcs(k, 1.0, 1.0)
    a = 0.99 * math.sqrt(3) / G.ZETA_MAX  # = 0.99 * 9
    true_min_upper = a * G.ZETA_MAX / math.sqrt(3)
    assert true_min_upper == pytest.approx(0.99, rel=1e-14)
    for aut in S.AUTOMATA:
        for n in (8, 24):
            cert = S.certify(src, aut, n_grid=n, a_over_lp=a)
            assert cert.grid_min <= true_min_upper + 1e-12
            assert cert.grid_min > 0.9  # the minimum is near 0.99 (dense directions)
            assert cert.verdict == S.VERDICT_UNDECIDED
            # a bug that ADDS the margin would rule it out; make sure the test would see it
            assert cert.grid_min + cert.margin > 1.0


def test_positive_control_dense_directions_is_ruled_out():
    """Same 300 directions with a large a/l_P: certified lower bound > 1 -> 'valt af'."""
    src = srcs(fib(300), 1.0, 1.0)
    for aut in S.AUTOMATA:
        cert = S.certify(src, aut, n_grid=24, a_over_lp=40.0)
        assert cert.lower_bound > 1.0 and cert.verdict == S.VERDICT_RULED_OUT


def test_no_min_in_statistic():
    """Edsger: a case where putting min(b_sub, b_sup) in the statistic would give 'valt af',
    while the correct matching-sign bound gives 'onbeslist'. It must stay 'onbeslist'."""
    k = fib(300, upper_only=True)[:40]        # a polar cap of 40 directions, no antipodal pairs
    src = srcs(k, b_sub=1.0, b_sup=3.0)        # superluminal bound 3x weaker
    wrong = [s.with_bounds(min(s.b_sub, s.b_sup), min(s.b_sub, s.b_sup)) for s in src]
    n, a = 24, 40.0
    for aut in S.AUTOMATA:
        right = S.certify(src, aut, n, a)
        bad = S.certify(wrong, aut, n, a)
        assert right.margin == pytest.approx(bad.margin, rel=1e-15)  # margin uses min either way
        assert bad.verdict == S.VERDICT_RULED_OUT, bad
        assert right.verdict == S.VERDICT_UNDECIDED, right
        assert right.grid_min < bad.grid_min


def test_scale_grid_min_matches_recompute():
    rng = np.random.default_rng(7)
    k = rng.normal(size=(4, 3)); k /= np.linalg.norm(k, axis=1, keepdims=True)
    src = srcs(k, 0.3, 0.6)
    g1 = S.grid_min(src, "A-", 5, 1.0)
    g3 = S.grid_min(src, "A-", 5, math.sqrt(3))
    assert S.scale_grid_min(g1, math.sqrt(3)).value == pytest.approx(g3.value, rel=1e-13)
