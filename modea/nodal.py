"""Nodal-plane pre-check: can one rotation put every source exactly on a nodal plane?

If yes, h(R) = 0 at that rotation and the test cannot fail: the harness refuses
("rotation found"). If the fixed search finds nothing, the outcome is "no rotation found"
(never "none exists": the search is numerical, not a proof).

Method, number of starts and tolerance are fixed here, in advance (SEARCH_SETTINGS):
Levenberg-Marquardt on the residuals r_i(R) = f(R^T k_i), with the right-multiplicative
update R <- R Exp(omega). Then u_i <- Exp(-omega) u_i, so dr_i/d omega = grad f(u_i) x u_i
(analytic Jacobian). Starts are Haar-random rotations from a fixed seed. A rotation is
"found" when max_i |f(R^T k_i)| <= delta.
"""

from __future__ import annotations

from dataclasses import asdict, dataclass

import numpy as np

from . import geometry as G

MIN_SOURCES = 4


@dataclass(frozen=True)
class SearchSettings:
    method: str = ("Levenberg-Marquardt on r_i = f(R^T k_i), update R <- R Exp(omega), "
                   "analytic Jacobian grad f(u_i) x u_i")
    n_starts: int = 64
    max_iter: int = 200
    delta: float = 1e-10  # tolerance on max_i |f(R^T k_i)|
    seed: int = 20261206
    lambda0: float = 1e-3

    def as_dict(self):
        return asdict(self)


SEARCH_SETTINGS = SearchSettings()

OUTCOME_FOUND = "rotation found"
OUTCOME_NOT_FOUND = "no rotation found"


@dataclass(frozen=True)
class NodalResult:
    outcome: str
    best_max_abs_f: float
    best_rotation: tuple[tuple[float, ...], ...]
    starts_converged: int
    settings: dict

    @property
    def refused(self) -> bool:
        return self.outcome == OUTCOME_FOUND


def _residuals(r, k):
    u = k @ r  # rows: (R^T k_i)^T = k_i^T R
    return u, G.f_zeta(u)


def _jacobian(u):
    grad = np.stack([u[:, 1] * u[:, 2], u[:, 0] * u[:, 2], u[:, 0] * u[:, 1]], axis=1)
    return np.cross(grad, u)


def _lm(r, k, s: SearchSettings):
    lam = s.lambda0
    u, res = _residuals(r, k)
    cost = float(res @ res)
    for _ in range(s.max_iter):
        if np.max(np.abs(res)) <= s.delta * 1e-3:
            break
        J = _jacobian(u)
        A = J.T @ J
        g = J.T @ res
        step = np.linalg.solve(A + lam * (np.diag(np.diag(A)) + 1e-12 * np.eye(3)), -g)
        r_new = r @ G.rotvec_to_matrix(step)
        u_new, res_new = _residuals(r_new, k)
        c_new = float(res_new @ res_new)
        if c_new < cost:
            r, u, res, cost = r_new, u_new, res_new, c_new
            lam = max(lam / 3.0, 1e-12)
        else:
            lam *= 4.0
            if lam > 1e12:
                break
    return r, float(np.max(np.abs(res)))


def find_nodal_rotation(k_hat, settings: SearchSettings = SEARCH_SETTINGS) -> NodalResult:
    """Fixed-start search for R with every f(R^T k_i) = 0 (within settings.delta)."""
    k = np.asarray(k_hat, dtype=float)
    rng = np.random.default_rng(settings.seed)
    starts = G.random_rotations(rng, settings.n_starts)
    best, best_r, conv = np.inf, None, 0
    for r0 in starts:
        r, m = _lm(r0, k, settings)
        if m <= settings.delta:
            conv += 1
        if m < best:
            best, best_r = m, r
    outcome = OUTCOME_FOUND if best <= settings.delta else OUTCOME_NOT_FOUND
    return NodalResult(outcome, float(best), tuple(tuple(float(x) for x in row) for row in best_r),
                       conv, settings.as_dict())
