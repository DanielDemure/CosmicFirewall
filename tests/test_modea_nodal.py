"""Mode (a) harness: nodal-plane pre-check and Edsger's controls."""

import numpy as np
import pytest

from modea import geometry as G
from modea import nodal as N


def unit(rng, m):
    k = rng.normal(size=(m, 3))
    return k / np.linalg.norm(k, axis=1, keepdims=True)


def test_settings_fixed_in_advance():
    s = N.SEARCH_SETTINGS
    assert (s.n_starts, s.max_iter, s.delta, s.seed) == (64, 200, 1e-10, 20261206)
    assert N.MIN_SOURCES == 4


def test_jacobian_matches_finite_difference():
    rng = np.random.default_rng(0)
    k = unit(rng, 5)
    r = G.random_rotations(rng, 1)[0]
    u, res = N._residuals(r, k)
    J = N._jacobian(u)
    h = 1e-7
    for j in range(3):
        w = np.zeros(3); w[j] = h
        _, rp = N._residuals(r @ G.rotvec_to_matrix(w), k)
        assert np.allclose((rp - res) / h, J[:, j], atol=1e-6)


@pytest.mark.parametrize("seed", range(10))
def test_control_three_random_sources_must_refuse(seed):
    """Edsger control 1: 3 random sources -> a nodal rotation exists -> refuse."""
    k = unit(np.random.default_rng(100 + seed), 3)
    res = N.find_nodal_rotation(k)
    assert res.outcome == N.OUTCOME_FOUND and res.refused
    r = np.array(res.best_rotation)
    assert np.max(np.abs(G.f_zeta(k @ r))) <= N.SEARCH_SETTINGS.delta


@pytest.mark.parametrize("seed", range(10))
def test_control_four_planted_nodal_sources_must_be_found(seed):
    """Edsger control 2: 4 sources placed on nodal planes on purpose, then randomly rotated."""
    rng = np.random.default_rng(200 + seed)
    u = unit(rng, 4)
    for i in range(4):
        u[i, i % 3] = 0.0
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    r0 = G.random_rotations(rng, 1)[0]
    k = u @ r0.T  # k_i = R0 u_i, so R0^T k_i = u_i lies on a nodal plane
    assert np.max(np.abs(G.f_zeta(k @ r0))) < 1e-15
    res = N.find_nodal_rotation(k)
    assert res.outcome == N.OUTCOME_FOUND and res.refused


@pytest.mark.parametrize("seed", range(5))
def test_four_random_sources_no_rotation_found(seed):
    """Consistent with the 0/20 numerical check for N = 4 in general position."""
    k = unit(np.random.default_rng(300 + seed), 4)
    res = N.find_nodal_rotation(k)
    assert res.outcome == N.OUTCOME_NOT_FOUND and not res.refused
    assert res.best_max_abs_f > 1e3 * N.SEARCH_SETTINGS.delta
