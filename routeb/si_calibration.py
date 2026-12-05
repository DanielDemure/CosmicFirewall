"""CALIBRATION, not a result.

Converting lattice units to SI requires an externally supplied lattice spacing
a [m] and tick tau [s]. Any speed that appears after this step is put in by this
step (v_SI = v0 * a / tau), not found by the harness.

This module is deliberately isolated: it holds no physical constant, it is not
imported by the dispersion, fit, tolerance, pre-registration or CLI code, and a
test (tests/test_routeb_units.py) fails if any of them ever imports it. Use it
only post hoc, on a finished lattice-unit result, and label the output as a
calibration.
"""

from __future__ import annotations

import math


def _positive(x, name):
    if isinstance(x, bool) or not isinstance(x, (int, float)) or not (math.isfinite(x) and x > 0):
        raise ValueError(f"{name} must be a positive finite number, got {x!r}")
    return float(x)


def v0_to_si(v0_lattice: float, a_m: float, tau_s: float) -> float:
    """CALIBRATION: speed in m/s from v0 [a per tick], with a [m] and tau [s] supplied by the caller."""
    if isinstance(v0_lattice, bool) or not isinstance(v0_lattice, (int, float)) \
            or not math.isfinite(v0_lattice):
        raise ValueError("v0_lattice must be a plain finite number")
    return float(v0_lattice) * _positive(a_m, "a_m") / _positive(tau_s, "tau_s")
