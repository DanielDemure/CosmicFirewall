"""Sign-matched decision statistic, Lipschitz margin, certified lower bound and verdict.

Definitions (formalisation note v0.3.5 section 4.5; grb-to-qca-conversion.md sections 4-5):

* b_i(sign) = E_P / E_QG,1^lim for the phenomenological sign (sub- or superluminal).
* Model: eta_1 = +/- (a/l_P) f / sqrt(3), upper sign A+ (d+ = ccc + sss).
  A+: f > 0 subluminal, f < 0 superluminal.  A-: the mirror.
* h_i(R) = (a/l_P) |f(R^T k_i)| / (sqrt(3) b_i(sign)),  h(R) = max_i h_i(R)
  -- each pred_i(R) is divided by the bound with the MATCHING sign.  min(b_sub, b_sup)
  never enters h; it only enters the margin:
* margin = max_i[(a/l_P) L / (sqrt(3) min(b_i_sub, b_i_sup))] * covering_radius_rad,
  L = 1/sqrt(3) (proven).
* lower_bound = grid_min - margin <= true min_R h(R).
* Verdict "valt af" only when lower_bound > 1, otherwise "onbeslist".
"""

from __future__ import annotations

import math
from dataclasses import dataclass, replace

import numpy as np

from . import geometry as G

AUTOMATA = ("A+", "A-")
VERDICT_RULED_OUT = "valt af"
VERDICT_UNDECIDED = "onbeslist"
SQRT3 = math.sqrt(3.0)


@dataclass(frozen=True)
class Source:
    """One burst: propagation direction k_hat (J2000, source -> observer) and its two bounds.

    b_sub, b_sup are E_P / E_QG,1^lim (bounds on |eta_1|) for the subluminal and
    superluminal sign. ``row_label`` is the analysis label as printed in the CSV.
    """

    grb: str
    row_id: str
    row_label: str
    k_hat: tuple[float, float, float]
    b_sub: float
    b_sup: float

    def __post_init__(self):
        for name in ("b_sub", "b_sup"):
            v = getattr(self, name)
            if not (isinstance(v, float) and math.isfinite(v) and v > 0):
                raise ValueError(f"{self.grb} {self.row_id}: {name} must be a positive finite float")
        if abs(math.sqrt(sum(c * c for c in self.k_hat)) - 1.0) > 1e-9:
            raise ValueError(f"{self.grb}: k_hat is not a unit vector")

    def with_bounds(self, b_sub: float, b_sup: float) -> "Source":
        return replace(self, b_sub=b_sub, b_sup=b_sup)


def bound_for_positive_f(src: Source, automaton: str) -> float:
    """Bound used where f > 0: A+ -> subluminal, A- -> superluminal."""
    if automaton == "A+":
        return src.b_sub
    if automaton == "A-":
        return src.b_sup
    raise ValueError(f"unknown automaton {automaton!r}")


def bound_for_negative_f(src: Source, automaton: str) -> float:
    """Bound used where f < 0: A+ -> superluminal, A- -> subluminal."""
    if automaton == "A+":
        return src.b_sup
    if automaton == "A-":
        return src.b_sub
    raise ValueError(f"unknown automaton {automaton!r}")


def _coeffs(sources, automaton, a_over_lp):
    cpos = np.array([a_over_lp / (SQRT3 * bound_for_positive_f(s, automaton)) for s in sources])
    cneg = np.array([a_over_lp / (SQRT3 * bound_for_negative_f(s, automaton)) for s in sources])
    return cpos, cneg


def h_per_source(r: np.ndarray, sources, automaton: str, a_over_lp: float = 1.0) -> np.ndarray:
    """Sign-matched h_i(R) for rotations r (..., 3, 3) -> (..., N)."""
    k = np.array([s.k_hat for s in sources])
    fz = G.f_zeta(G.lattice_components(r, k))
    cpos, cneg = _coeffs(sources, automaton, a_over_lp)
    return np.where(fz > 0, cpos, cneg) * np.abs(fz)


def h_stat(r: np.ndarray, sources, automaton: str, a_over_lp: float = 1.0) -> np.ndarray:
    """h(R) = max_i h_i(R)."""
    return h_per_source(r, sources, automaton, a_over_lp).max(axis=-1)


def lipschitz_constant(sources, a_over_lp: float = 1.0, L: float = G.L_PROVEN) -> float:
    """max_i (a/l_P) L / (sqrt(3) min(b_i_sub, b_i_sup)) -- the ONLY place min(...) is used."""
    return max(a_over_lp * L / (SQRT3 * min(s.b_sub, s.b_sup)) for s in sources)


def margin(sources, n_grid: int, a_over_lp: float = 1.0) -> float:
    return lipschitz_constant(sources, a_over_lp) * G.covering_radius_rad(n_grid)


@dataclass(frozen=True)
class GridMin:
    value: float
    quaternion: tuple[float, float, float, float]
    h_at_min: tuple[float, ...]


def grid_min(sources, automaton: str, n_grid: int, a_over_lp: float = 1.0) -> GridMin:
    """Minimum of h over the grid G_n (an upper bound on the true min over SO(3))."""
    best, best_q, best_h = math.inf, None, None
    for q in G.grid_quaternions(n_grid):
        hi = h_per_source(G.quat_to_matrix(q), sources, automaton, a_over_lp)
        h = hi.max(axis=1)
        j = int(np.argmin(h))
        if h[j] < best:
            best, best_q, best_h = float(h[j]), q[j] / np.linalg.norm(q[j]), hi[j]
    return GridMin(best, tuple(float(x) for x in best_q), tuple(float(x) for x in best_h))


@dataclass(frozen=True)
class Certificate:
    automaton: str
    a_over_lp: float
    n_grid: int
    covering_radius_rad: float
    lipschitz_L: float
    grid_min: float
    margin: float
    lower_bound: float
    verdict: str
    argmin_quaternion: tuple[float, float, float, float]
    h_at_argmin: tuple[float, ...]


def verdict_from_lower_bound(lower_bound: float) -> str:
    return VERDICT_RULED_OUT if lower_bound > 1.0 else VERDICT_UNDECIDED


def certify(sources, automaton: str, n_grid: int, a_over_lp: float = 1.0,
            gm: GridMin | None = None) -> Certificate:
    """Grid minimum, margin, certified lower bound and verdict for one automaton and a/l_P.

    ``gm`` may be a precomputed grid minimum at the same a/l_P (h is linear in a/l_P).
    """
    if gm is None:
        gm = grid_min(sources, automaton, n_grid, a_over_lp)
    m = margin(sources, n_grid, a_over_lp)
    lb = gm.value - m
    return Certificate(automaton, a_over_lp, n_grid, G.covering_radius_rad(n_grid), G.L_PROVEN,
                       gm.value, m, lb, verdict_from_lower_bound(lb), gm.quaternion, gm.h_at_min)


def scale_grid_min(gm: GridMin, factor: float) -> GridMin:
    """h is linear in a/l_P: grid min at a*factor = factor * grid min at a (same argmin)."""
    return GridMin(gm.value * factor, gm.quaternion, tuple(x * factor for x in gm.h_at_min))
