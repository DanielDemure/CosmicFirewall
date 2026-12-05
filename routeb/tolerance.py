"""Tolerance delta from calibration runs of ONE model (lattice units).

"Shared v0" in O3 means |v0_1 - v0_2| / mean(v0) <= delta. This module fixes how
delta is obtained, deterministically, from inputs that cannot contain an O3
signal: repeated extractions on a single model. (A control run with two
identical species would give delta = 0 in a deterministic simulation and is not
used.)

Formula (all u_* are relative uncertainties of the combined v0, taken at the
reference run N_ref = max(n_values), k_max):

  u_window = max_f |v0(N_ref, f*k_max) - v0_ref| / v0_ref      f in window_factors
  u_N      = max_N |v0(N, k_max)        - v0_ref| / v0_ref      N in n_values
  u_fp     = sum_j |w_j| * err_j / (2 v0_ref^2)                  (see below)
  delta_raw = coverage_factor * sqrt(u_window^2 + u_N^2 + u_fp^2)
  delta     = delta_raw rounded UP to 3 significant digits

Floating point (u_fp): the fit is linear, v0^2 = sum_j w_j E_j^2 with fixed
weights w_j (a row of the pseudo-inverse). Each E_j is perturbed by at most
eps_E = fp_constant * eps(float64) * max(1, E_max) (eigensolver backward-error
allowance, fp_constant = 16), so |dE_j^2| <= 2 E_j eps_E + eps_E^2 =: err_j, and
the worst case shift of v0^2 is sum_j |w_j| err_j. This is an eps-scaling bound,
deterministic and without random numbers.

Two species (0023): the verdict statistic is a relative difference of v0_a and v0_b, so its numerical
uncertainty contains both species. The record locks delta_ratio = ceil_3sig(sqrt(2) * delta_raw) of the
ONE calibration model (it assumes the partner is equally noisy). compare calibrates each species
separately (single-species runs, no v0 comparison) and refuses (DeltaTooSmall) unless the locked
delta >= ceil_3sig(sqrt(raw_a^2 + raw_b^2)); see RATIO_DELTA_RULE. Calibrating on the noisier species
always suffices.

coverage_factor = 2 and separation_factor = 2 (separating-power guard, see prereg.py) are
CONVENTIONS, recorded in the pre-registration record;
Daniel and Edsger may change it before the record is locked, not after.
"""

from __future__ import annotations

import math
from dataclasses import dataclass, asdict

import numpy as np

from .dispersion import BlochModel, Extraction, extract

DELTA_FORMULA = (
    "delta = ceil_3sig(coverage_factor * sqrt(u_window^2 + u_N^2 + u_fp^2)); "
    "u_window = max_f |v0(N_ref, f*k_max) - v0_ref| / v0_ref; "
    "u_N = max_N |v0(N, k_max) - v0_ref| / v0_ref; "
    "u_fp = sum_j |w_j| * (2 E_j eps_E + eps_E^2) / (2 v0_ref^2), "
    "eps_E = fp_constant * eps_float64 * max(1, E_max); "
    "v0 = combined fit, E^2 = M^2 + v0^2 k^2 + b_dir k^4, N_ref = max(n_values)"
)
RATIO_DELTA_RULE = (
    "delta_ratio = ceil_3sig(sqrt(delta_raw_a^2 + delta_raw_b^2)), delta_raw_x = delta_raw of the "
    "single-species calibration of species x (the statistic is a relative difference of v0_a and v0_b, "
    "so the relative uncertainties of both add in quadrature); the locked value is the calibration "
    "model's ceil_3sig(sqrt(2) * delta_raw), i.e. it assumes the second species is as noisy as the "
    "calibration model, and compare checks that assumption for both species"
)
EXTRAPOLATION = (
    "least squares on E^2 = M^2 + v0^2 k^2 + b_dir k^4 over samples with |k| <= k_max "
    "(b per direction, M^2 and v0^2 shared); v0 = sqrt(coefficient of k^2) is the "
    "k -> 0 limit of the effective speed"
)
FIT_MODEL = "E^2 = M^2 + v0^2 k^2 + b k^4"


def plain_float(x, name: str) -> float:
    """Accept only a plain finite dimensionless number (no units objects, no bool)."""
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not math.isfinite(x):
        raise TypeError(f"{name} must be a plain finite number in lattice units, got {x!r}")
    return float(x)


@dataclass(frozen=True)
class Settings:
    k_max: float = 0.8
    window_factors: tuple = (0.5, 0.75, 1.0)
    n_values: tuple = (128, 192, 256)
    coverage_factor: float = 2.0
    separation_factor: float = 2.0
    fp_constant: float = 16.0
    jump_tol: float = 0.05

    @property
    def n_ref(self) -> int:
        return int(max(self.n_values))

    def validate(self) -> None:
        for name in ("k_max", "coverage_factor", "separation_factor", "fp_constant", "jump_tol"):
            plain_float(getattr(self, name), name)
        for f in self.window_factors:
            plain_float(f, "window_factors")
        for n in self.n_values:
            if isinstance(n, bool) or not isinstance(n, int):
                raise TypeError("n_values must be plain ints (lattice sizes)")
        if 1.0 not in self.window_factors:
            raise ValueError("window_factors must contain 1.0 (the reference window)")
        if not all(0.0 < f <= 1.0 for f in self.window_factors):
            raise ValueError("window_factors must lie in (0, 1]")
        if len(self.n_values) < 2:
            raise ValueError("need at least two N values")
        if self.coverage_factor <= 0 or self.fp_constant <= 0:
            raise ValueError("coverage_factor and fp_constant must be positive")
        if self.separation_factor < 1.0:
            raise ValueError("separation_factor must be >= 1 (a smaller factor would disable the guard)")

    def as_dict(self) -> dict:
        d = asdict(self)
        d["window_factors"] = list(self.window_factors)
        d["n_values"] = list(self.n_values)
        return d


def fp_relative_bound(ex: Extraction, fp_constant: float) -> float:
    """Worst-case relative shift of v0 from rounding of the E_j (see module docstring)."""
    E = np.sqrt(ex.e2)
    eps_e = fp_constant * np.finfo(np.float64).eps * max(1.0, float(E.max()))
    err = 2.0 * E * eps_e + eps_e ** 2
    return float(np.sum(np.abs(ex.combined.v0sq_weights) * err) / (2.0 * ex.combined.v0sq))


def ceil_sig(x: float, digits: int = 3) -> float:
    """Round x > 0 up to ``digits`` significant digits."""
    if not (x > 0 and math.isfinite(x)):
        raise ValueError("x must be positive and finite")
    exp = math.floor(math.log10(x))
    scale = 10.0 ** (digits - 1 - exp)
    return float(f"{math.ceil(x * scale - 1e-9) / scale:.{digits}g}")


@dataclass
class Calibration:
    model: str
    dim: int
    kind: str
    settings: Settings
    v0_ref: float
    components: dict  # u_window, u_N, u_fp (relative)
    delta_raw: float
    delta: float  # single-species tolerance; the record locks delta_ratio (below)
    leading_n: int
    n_matches_spec: bool
    sign: str
    v0_spread_directions: float  # diagnostic only, not part of delta

    @property
    def delta_ratio_raw(self) -> float:
        """sqrt(2) * delta_raw: the ratio tolerance if the second species is as noisy as this model."""
        return math.sqrt(2.0) * self.delta_raw

    @property
    def delta_ratio(self) -> float:
        """The value locked in the record (RATIO_DELTA_RULE)."""
        return ceil_sig(self.delta_ratio_raw)


def ratio_delta(cal_a: Calibration, cal_b: Calibration) -> tuple:
    """(raw, delta) accounting for BOTH species of a ratio comparison (RATIO_DELTA_RULE).

    Each Calibration is a single-species run, so this uses no information about v0_a / v0_b.
    """
    raw = math.sqrt(cal_a.delta_raw ** 2 + cal_b.delta_raw ** 2)
    return raw, ceil_sig(raw)


def calibrate(model: BlochModel, settings: Settings = Settings()) -> Calibration:
    """Calibrate delta on a single model. Takes exactly one model by construction."""
    if not isinstance(model, BlochModel):
        raise TypeError("calibrate() takes exactly one BlochModel (single-species runs only)")
    settings.validate()
    ref = extract(model, settings.n_ref, settings.k_max, jump_tol=settings.jump_tol)
    v0_ref = ref.v0
    u_win = max(abs(extract(model, settings.n_ref, f * settings.k_max, jump_tol=settings.jump_tol).v0
                    - v0_ref) for f in settings.window_factors) / v0_ref
    u_n = max(abs(extract(model, n, settings.k_max, jump_tol=settings.jump_tol).v0 - v0_ref)
              for n in settings.n_values) / v0_ref
    u_fp = fp_relative_bound(ref, settings.fp_constant)
    raw = settings.coverage_factor * math.sqrt(u_win ** 2 + u_n ** 2 + u_fp ** 2)
    vs = list(ref.v0_by_direction.values())
    return Calibration(
        model=model.name, dim=model.dim, kind=model.kind, settings=settings, v0_ref=v0_ref,
        components={"u_window": u_win, "u_N": u_n, "u_fp": u_fp},
        delta_raw=raw, delta=ceil_sig(raw), leading_n=ref.leading_n,
        n_matches_spec=ref.n_matches_spec, sign=ref.sign,
        v0_spread_directions=(max(vs) - min(vs)) / v0_ref)
