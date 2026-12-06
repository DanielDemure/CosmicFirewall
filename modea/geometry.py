"""Rotations, the angular factor f = n_x n_y n_z, and an SO(3) grid with proven covering radius.

Conventions (grb-to-qca-conversion.md section 6): R in SO(3) maps lattice axes into J2000
equatorial axes, so the lattice components of a propagation direction k_hat are R^T k_hat.
zeta = f(R^T k_hat) with f(n) = n_x n_y n_z.

Grid and covering radius (proof, rotation-angle metric of SO(3)):

* Grid G_n: unit quaternions g/|g| for g on the four cube faces {x_k = +1} of [-1, 1]^4,
  with the other three coordinates in {-1 + 2j/n : j = 0..n}. Size 4 (n+1)^3 (duplicates
  on shared edges are harmless).
* Any rotation has a unit quaternion q; choose the sign and the index k with |q_k| maximal
  so that q_k > 0. Then p = q / q_k lies on face x_k = +1 and each other coordinate is in
  [-1, 1]. The nearest grid node g on that face differs by at most 1/n per coordinate, so
  |p - g| <= sqrt(3)/n.
* |p| >= 1 and |g| >= 1. The metric projection onto the closed unit ball is 1-Lipschitz and
  equals v -> v/|v| outside the ball, hence |q - g/|g|| <= sqrt(3)/n.
* The S^3 angle is phi = 2 asin(chord/2) <= 2 asin(sqrt(3)/(2n)); the rotation angle between
  the two rotations is 2 acos(|<q, g_hat>|) <= 2 phi.

Therefore covering_radius_rad(n) = 4 asin(sqrt(3) / (2 n)). It is an upper bound, which is
the safe direction for the certificate (a larger radius only enlarges the margin).
"""

from __future__ import annotations

import math

import numpy as np

# |f| maximum on the unit sphere (AM-GM): body diagonals. Same value as grb_to_qca.ZETA_MAX.
ZETA_MAX = 1.0 / (3.0 * math.sqrt(3.0))
# Proven Lipschitz constant of f on the sphere, per radian (formalisation note v0.3.5 4.5;
# |grad f| <= 1/sqrt(3)). The numerical 1/2 is NOT proven and is deliberately not used.
L_PROVEN = 1.0 / math.sqrt(3.0)


def f_zeta(u: np.ndarray) -> np.ndarray:
    """f(n) = n_x n_y n_z along the last axis."""
    u = np.asarray(u, dtype=float)
    return u[..., 0] * u[..., 1] * u[..., 2]


def quat_to_matrix(q: np.ndarray) -> np.ndarray:
    """Unit quaternion(s) (w, x, y, z) -> rotation matrix/matrices (..., 3, 3)."""
    q = np.asarray(q, dtype=float)
    q = q / np.linalg.norm(q, axis=-1, keepdims=True)
    w, x, y, z = q[..., 0], q[..., 1], q[..., 2], q[..., 3]
    r = np.empty(q.shape[:-1] + (3, 3))
    r[..., 0, 0] = 1 - 2 * (y * y + z * z)
    r[..., 0, 1] = 2 * (x * y - w * z)
    r[..., 0, 2] = 2 * (x * z + w * y)
    r[..., 1, 0] = 2 * (x * y + w * z)
    r[..., 1, 1] = 1 - 2 * (x * x + z * z)
    r[..., 1, 2] = 2 * (y * z - w * x)
    r[..., 2, 0] = 2 * (x * z - w * y)
    r[..., 2, 1] = 2 * (y * z + w * x)
    r[..., 2, 2] = 1 - 2 * (x * x + y * y)
    return r


def rotvec_to_matrix(w: np.ndarray) -> np.ndarray:
    """Rodrigues: rotation vector (3,) -> matrix (3, 3)."""
    w = np.asarray(w, dtype=float)
    th = float(np.linalg.norm(w))
    if th == 0.0:
        return np.eye(3)
    k = w / th
    kx = np.array([[0, -k[2], k[1]], [k[2], 0, -k[0]], [-k[1], k[0], 0]])
    return np.eye(3) + math.sin(th) * kx + (1 - math.cos(th)) * (kx @ kx)


def rotation_angle(r1: np.ndarray, r2: np.ndarray) -> np.ndarray:
    """Rotation-angle (geodesic) distance on SO(3): angle of r1^T r2, in [0, pi]."""
    m = np.einsum("...ji,...jk->...ik", r1, r2)
    tr = np.trace(m, axis1=-2, axis2=-1)
    return np.arccos(np.clip((tr - 1.0) / 2.0, -1.0, 1.0))


def random_rotations(rng: np.random.Generator, m: int) -> np.ndarray:
    """m Haar-random rotation matrices (normalised Gaussian quaternions)."""
    return quat_to_matrix(rng.normal(size=(m, 4)))


def lattice_components(r: np.ndarray, k_hat: np.ndarray) -> np.ndarray:
    """R^T k for rotations r (..., 3, 3) and directions k_hat (N, 3) -> (..., N, 3)."""
    return np.einsum("...ji,nj->...ni", r, np.asarray(k_hat, dtype=float))


def covering_radius_rad(n: int) -> float:
    """Proven covering radius of grid_quaternions(n) in the SO(3) rotation-angle metric."""
    if n < 1:
        raise ValueError("n must be >= 1")
    c = math.sqrt(3.0) / (2.0 * n)
    if c >= 1.0:
        return math.pi
    return min(math.pi, 4.0 * math.asin(c))


def grid_size(n: int) -> int:
    return 4 * (n + 1) ** 3


def grid_quaternions(n: int, chunk: int = 1 << 18):
    """Yield chunks (M, 4) of unnormalised grid quaternions of G_n (see module docstring)."""
    t = -1.0 + 2.0 * np.arange(n + 1) / n
    a, b, c = np.meshgrid(t, t, t, indexing="ij")
    free = np.stack([a.ravel(), b.ravel(), c.ravel()], axis=1)
    for k in range(4):
        idx = [j for j in range(4) if j != k]
        for s in range(0, free.shape[0], chunk):
            blk = free[s:s + chunk]
            q = np.empty((blk.shape[0], 4))
            q[:, k] = 1.0
            q[:, idx] = blk
            yield q
