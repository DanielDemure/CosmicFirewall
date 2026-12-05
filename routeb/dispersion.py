"""Dispersion extraction for a translation-invariant lattice model (lattice units).

A model is given by a Bloch matrix function: a Hermitian H(k) (energies are its
eigenvalues) or a one-step unitary U(k) = exp(-i eps) (quasi-energies eps, with
tick tau = 1). No physics is built in; ``routeb.fixtures`` has analytic examples.

Units: everything is dimensionless lattice units (a = 1, hbar = 1, tick tau = 1);
v0 is in units of a per unit time. This module contains no SI constant and
never imports ``routeb.si_calibration`` (enforced by tests/test_routeb_units.py).

Conventions
-----------
* Samples: k = 2*pi*n*d/N along an integer direction d (axis, face diagonal,
  body diagonal), n = 0, 1, 2, ..., on a lattice of linear size N. kappa = |k|.
* Branch: the non-negative band connected to k = 0. At k = 0 the lowest
  eigenvalue >= 0 is taken; it is then tracked along the path by continuity
  (nearest candidate to a linear extrapolation), NOT by sorting at each k.
* Doubler exclusion: a sample is excluded (here: refused) when any folded
  component |k_i| exceeds DOUBLER_GUARD = pi/2. Modes with |k_i| near pi are
  the naive-discretisation doublers; beyond pi/2 the band turns back, so the
  low-k expansion no longer describes it. Equivalently k_max <= pi/2.
* Fit: E^2 = M^2 + v0^2 kappa^2 + b kappa^(n+2), linear in (M^2, v0^2, b), with
  n = 2 as specified; v0 is the kappa -> 0 limit of the effective speed
  sqrt((E^2 - M^2)/kappa^2) = sqrt(v0^2 + b kappa^2 + ...). The leading
  correction order n is diagnosed by comparing n in (1, 2, 3, 4).
"""

from __future__ import annotations

import math
from dataclasses import dataclass, field
from typing import Callable

import numpy as np

TWO_PI = 2.0 * math.pi
DOUBLER_GUARD = math.pi / 2.0
NONNEG_TOL = 1e-9
DISTINCT_TOL = 1e-9
MIN_POINTS = 5
N_CANDIDATES = (1, 2, 3, 4)
SPEC_N = 2  # correction order of the specified fit model
SIGN_ZERO_REL = 1e-9  # |b| below this fraction of v0^2 is reported as "zero"


class DispersionError(Exception):
    """Base class for harness numerics errors."""


class DoublerExclusionError(DispersionError):
    """A requested window or sample reaches the doubler region."""


class BranchTrackingError(DispersionError):
    """The branch connected to k = 0 cannot be followed unambiguously."""


class FitError(DispersionError):
    """The fit is under-determined or gives a non-physical v0^2 <= 0."""


@dataclass(frozen=True)
class BlochModel:
    """A single species given by its Bloch matrix function."""

    name: str
    dim: int
    kind: str  # "hamiltonian" or "unitary"
    matrix: Callable[[np.ndarray], np.ndarray]

    def __post_init__(self):
        if self.kind not in ("hamiltonian", "unitary"):
            raise ValueError(f"kind must be 'hamiltonian' or 'unitary', not {self.kind!r}")
        if self.dim < 1:
            raise ValueError("dim must be >= 1")


def _wrap(x):
    """Wrap an angle (array) to [-pi, pi)."""
    return (np.asarray(x) + math.pi) % TWO_PI - math.pi


def band_candidates(model: BlochModel, k, all_bands: bool = False) -> np.ndarray:
    """Sorted non-negative energies (or quasi-energies) of the model at k.

    With ``all_bands`` return every eigenvalue (used only for the energy scale).
    """
    raw = np.asarray(model.matrix(np.asarray(k, dtype=float)))
    if raw.dtype.kind not in "fiuc" or raw.ndim != 2 or raw.shape[0] != raw.shape[1]:
        raise TypeError("Bloch matrix must be a square plain numeric array "
                        "(dimensionless lattice units)")
    mat = raw.astype(complex)
    if not np.all(np.isfinite(mat)):
        raise ValueError("Bloch matrix contains non-finite entries")
    if model.kind == "hamiltonian":
        if not np.allclose(mat, mat.conj().T, atol=1e-10, rtol=0.0):
            raise ValueError("H(k) is not Hermitian")
        w = np.linalg.eigvalsh(mat)
    else:
        if not np.allclose(mat.conj().T @ mat, np.eye(mat.shape[0]), atol=1e-10, rtol=0.0):
            raise ValueError("U(k) is not unitary")
        w = -np.angle(np.linalg.eigvals(mat))  # U = exp(-i eps), tau = 1
    if all_bands:
        return np.sort(w)
    cand = np.sort(w[w >= -NONNEG_TOL])
    if cand.size == 0:
        raise BranchTrackingError("no non-negative band at this k")
    cand = np.clip(cand, 0.0, None) if cand[0] < 0 else cand
    return cand


def energy_scale(model: BlochModel) -> float:
    """max(1, max |eigenvalue|) over the corners/centre of the doubler-free window
    k_i in {0, +-pi/2}: the energy scale that makes the branch-jump tolerance relative."""
    top = 1.0
    for corner in np.ndindex(*([3] * model.dim)):
        k = np.array([(0.0, DOUBLER_GUARD, -DOUBLER_GUARD)[i] for i in corner])
        top = max(top, float(np.max(np.abs(band_candidates(model, k, all_bands=True)))))
    return top


@dataclass
class Branch:
    energy: np.ndarray
    min_gap: float  # min distance to any other distinct non-negative candidate


def track_branch(model: BlochModel, kvecs, jump_tol: float = 0.05) -> Branch:
    """Follow the non-negative branch connected to k = 0 along an ordered path.

    ``kvecs[0]`` must be k = 0. Each next value is the candidate nearest to the
    linear extrapolation of the two previous values (the previous value for the
    first step). From the third point on, a prediction miss above
    ``jump_tol * energy_scale(model)`` (``jump_tol`` is dimensionless, relative to the
    energy scale) raises BranchTrackingError (fail closed, no silent switch).
    """
    kvecs = [np.asarray(k, dtype=float) for k in kvecs]
    if not np.allclose(kvecs[0], 0.0):
        raise ValueError("path must start at k = 0")
    unitary = model.kind == "unitary"

    def dist(a, b):
        d = np.asarray(a) - b
        return np.abs(_wrap(d)) if unitary else np.abs(d)

    scale = energy_scale(model)
    energy = []
    min_gap = math.inf
    for j, k in enumerate(kvecs):
        cand = band_candidates(model, k)
        if j == 0:
            e = float(cand[0])
        else:
            prev = energy[-1]
            pred = prev if j == 1 else 2.0 * energy[-1] - energy[-2]
            d = dist(cand, pred)
            i = int(np.argmin(d))
            if j >= 2 and d[i] > jump_tol * scale:
                raise BranchTrackingError(
                    f"branch lost at step {j}: prediction miss {d[i]:.3g} > "
                    f"jump_tol {jump_tol} * scale {scale:.3g}")
            step = float(_wrap(cand[i] - prev)) if unitary else float(cand[i] - prev)
            e = prev + step
        others = cand[dist(cand, e) > DISTINCT_TOL]
        if others.size:
            min_gap = min(min_gap, float(np.min(dist(others, e))))
        energy.append(e)
    return Branch(np.array(energy), min_gap)


def directions(dim: int):
    """Default sampling directions: axis, face diagonal, body diagonal (as available)."""
    out = [("axis", tuple([1] + [0] * (dim - 1)))]
    if dim >= 2:
        out.append(("face_diagonal", tuple([1, 1] + [0] * (dim - 2))))
    if dim >= 3:
        out.append(("body_diagonal", tuple([1] * 3 + [0] * (dim - 3))))
    return out


@dataclass
class DirectionSamples:
    name: str
    direction: tuple
    N: int
    n: np.ndarray
    k: np.ndarray  # (m, dim)
    kappa: np.ndarray
    energy: np.ndarray
    min_gap: float


def _fold(k):
    return np.abs(_wrap(k))


def check_window(k_max: float) -> None:
    if not (0.0 < k_max <= DOUBLER_GUARD):
        raise DoublerExclusionError(
            f"k_max = {k_max} outside (0, pi/2]: the window would reach doubler modes near k_i = pi")


def sample_direction(model: BlochModel, name: str, direction, N: int, k_max: float,
                     jump_tol: float = 0.05) -> DirectionSamples:
    """Sample the tracked branch along one direction for kappa <= k_max on size N."""
    check_window(k_max)
    if int(N) != N or N < 4:
        raise ValueError("N must be an integer >= 4")
    d = np.asarray(direction, dtype=float)
    if d.size != model.dim:
        raise ValueError(f"direction has {d.size} components, model dim is {model.dim}")
    step = TWO_PI * np.linalg.norm(d) / N
    n_max = int(math.floor(k_max / step + 1e-9))
    if n_max + 1 < MIN_POINTS:
        raise FitError(f"window too small: {n_max + 1} points on direction {name} "
                       f"(N={N}, k_max={k_max}); need >= {MIN_POINTS}")
    n = np.arange(n_max + 1)
    k = TWO_PI * n[:, None] * d[None, :] / N
    if np.any(_fold(k) > DOUBLER_GUARD + 1e-12):  # explicit guard, independent of check_window
        raise DoublerExclusionError("sample with a component beyond the doubler guard")
    br = track_branch(model, list(k), jump_tol)
    return DirectionSamples(name, tuple(direction), int(N), n, k, np.linalg.norm(k, axis=1),
                            br.energy, br.min_gap)


@dataclass
class Fit:
    n_order: int
    m2: float
    v0sq: float
    b: np.ndarray  # one entry per group (direction)
    rms: float
    npoints: int
    v0sq_weights: np.ndarray  # v0sq = weights @ e2 (linear estimator, for the fp bound)

    @property
    def v0(self) -> float:
        if not self.v0sq > 0.0:
            raise FitError(f"fitted v0^2 = {self.v0sq:.3g} <= 0")
        return math.sqrt(self.v0sq)


def fit_e2(kappa, e2, groups, n_order: int = SPEC_N) -> Fit:
    """Linear least squares E^2 = M^2 + v0^2 kappa^2 + b_g kappa^(n+2).

    ``groups[i]`` is the direction index of sample i, or -1 for the shared k = 0
    point. One b per group; a single group gives the per-direction fit.
    """
    kappa = np.asarray(kappa, float)
    e2 = np.asarray(e2, float)
    groups = np.asarray(groups, int)
    ng = int(groups.max()) + 1
    cols = [np.ones_like(kappa), kappa ** 2]
    for g in range(ng):
        cols.append(np.where(groups == g, kappa ** (n_order + 2), 0.0))
    A = np.stack(cols, axis=1)
    if A.shape[0] < A.shape[1] + 1:
        raise FitError("not enough points for the fit")
    scale = np.max(np.abs(A), axis=0)
    scale[scale == 0] = 1.0
    P = np.linalg.pinv(A / scale)
    coef = (P @ e2) / scale
    resid = e2 - A @ coef
    return Fit(n_order, float(coef[0]), float(coef[1]), coef[2:].copy(),
               float(math.sqrt(np.mean(resid ** 2))), int(kappa.size), P[1] / scale[1])


def _sign(b: float, v0sq: float) -> str:
    if abs(b) <= SIGN_ZERO_REL * abs(v0sq):
        return "zero"
    return "positive" if b > 0 else "negative"


@dataclass
class Extraction:
    model: str
    N: int
    k_max: float
    samples: list
    per_direction: dict  # name -> Fit (n = SPEC_N)
    combined: Fit
    v0: float  # combined, kappa -> 0
    v0_by_direction: dict
    leading_n: int
    n_matches_spec: bool
    rms_by_n: dict
    sign_by_direction: dict
    sign: str
    min_gap: float
    e2: np.ndarray = field(repr=False, default=None)


def _stack(samples):
    kappa = [np.array([0.0])]
    e2 = [np.array([samples[0].energy[0] ** 2])]
    groups = [np.array([-1])]
    for g, s in enumerate(samples):
        kappa.append(s.kappa[1:])
        e2.append(s.energy[1:] ** 2)
        groups.append(np.full(s.kappa.size - 1, g))
    return np.concatenate(kappa), np.concatenate(e2), np.concatenate(groups)


def extract(model: BlochModel, N: int, k_max: float, dirs=None, jump_tol: float = 0.05) -> Extraction:
    """Extract v0 (combined and per direction), leading n and sign on a size-N lattice."""
    dirs = directions(model.dim) if dirs is None else dirs
    samples = [sample_direction(model, nm, d, N, k_max, jump_tol) for nm, d in dirs]
    per = {}
    for s in samples:
        per[s.name] = fit_e2(s.kappa, s.energy ** 2, np.zeros(s.kappa.size, int), SPEC_N)
    kappa, e2, groups = _stack(samples)
    fits = {n: fit_e2(kappa, e2, groups, n) for n in N_CANDIDATES}
    rms_by_n = {n: f.rms for n, f in fits.items()}
    leading_n = min(N_CANDIDATES, key=lambda n: (rms_by_n[n], n))
    best = fits[leading_n]
    sign_by_dir = {s.name: _sign(float(best.b[g]), best.v0sq) for g, s in enumerate(samples)}
    signs = set(sign_by_dir.values())
    sign = signs.pop() if len(signs) == 1 else "mixed"
    comb = fits[SPEC_N]
    return Extraction(
        model=model.name, N=int(N), k_max=float(k_max), samples=samples, per_direction=per,
        combined=comb, v0=comb.v0, v0_by_direction={k: f.v0 for k, f in per.items()},
        leading_n=int(leading_n), n_matches_spec=(leading_n == SPEC_N), rms_by_n=rms_by_n,
        sign_by_direction=sign_by_dir, sign=sign,
        min_gap=min(s.min_gap for s in samples), e2=e2)
