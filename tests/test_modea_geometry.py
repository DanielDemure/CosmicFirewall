"""Mode (a) harness: geometry, f, and the proven SO(3) covering radius."""

import math

import numpy as np
import pytest

from modea import geometry as G


def test_zeta_max_and_body_diagonal():
    u = np.ones(3) / math.sqrt(3)
    assert G.f_zeta(u) == pytest.approx(G.ZETA_MAX, rel=1e-15)
    assert math.sqrt(3) / G.ZETA_MAX == pytest.approx(9.0, rel=1e-15)


def test_f_bounded_and_zero_on_nodal_planes():
    rng = np.random.default_rng(1)
    u = rng.normal(size=(20000, 3))
    u /= np.linalg.norm(u, axis=1, keepdims=True)
    assert np.all(np.abs(G.f_zeta(u)) <= G.ZETA_MAX + 1e-15)
    u[:, 1] = 0.0
    assert np.all(G.f_zeta(u) == 0.0)


def test_quat_matrix_is_rotation():
    rng = np.random.default_rng(2)
    r = G.random_rotations(rng, 500)
    eye = np.einsum("mji,mjk->mik", r, r)
    assert np.allclose(eye, np.eye(3), atol=1e-13)
    assert np.allclose(np.linalg.det(r), 1.0, atol=1e-13)


def test_rotation_moves_unit_vector_at_most_angle():
    rng = np.random.default_rng(3)
    r1, r2 = G.random_rotations(rng, 2000), G.random_rotations(rng, 2000)
    k = rng.normal(size=(1, 3)); k /= np.linalg.norm(k)
    u1 = G.lattice_components(r1, k)[:, 0]
    u2 = G.lattice_components(r2, k)[:, 0]
    ang = np.arccos(np.clip(np.sum(u1 * u2, axis=1), -1, 1))
    assert np.all(ang <= G.rotation_angle(r1, r2) + 1e-12)


def test_proven_lipschitz_of_f():
    rng = np.random.default_rng(4)
    u = rng.normal(size=(20000, 3)); u /= np.linalg.norm(u, axis=1, keepdims=True)
    v = u + 0.05 * rng.normal(size=u.shape); v /= np.linalg.norm(v, axis=1, keepdims=True)
    geo = np.arccos(np.clip(np.sum(u * v, axis=1), -1, 1))
    assert np.all(np.abs(G.f_zeta(u) - G.f_zeta(v)) <= G.L_PROVEN * geo + 1e-15)
    assert G.L_PROVEN == pytest.approx(1 / math.sqrt(3), rel=1e-15)


def test_grid_size_and_formula():
    n = 4
    qs = np.concatenate(list(G.grid_quaternions(n, chunk=37)))
    assert qs.shape == (G.grid_size(n), 4)
    assert G.covering_radius_rad(8) == pytest.approx(4 * math.asin(math.sqrt(3) / 16), rel=1e-15)
    assert G.covering_radius_rad(1) == math.pi


@pytest.mark.parametrize("n", [3, 6])
def test_covering_radius_holds_empirically(n):
    """Every random rotation is within covering_radius_rad(n) of some grid rotation."""
    rng = np.random.default_rng(10 + n)
    grid = G.quat_to_matrix(np.concatenate(list(G.grid_quaternions(n))))
    probes = G.random_rotations(rng, 300)
    worst = 0.0
    for p in probes:
        worst = max(worst, float(G.rotation_angle(grid, p[None]).min()))
    assert worst <= G.covering_radius_rad(n)
    # the bound is not absurdly loose
    assert worst > 0.25 * G.covering_radius_rad(n)
