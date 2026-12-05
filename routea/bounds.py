"""Constants and auxiliary identities used by the consistency tests (not by the reproduction).

* SI defining constants ``c`` and ``h`` are exact (SI 2019; unchanged in CODATA 2018 and 2022).
* ``hbar_exact = h / (2 pi)`` is exact. The skeleton's ``HBAR = 1.054571817e-34`` is a 10-significant-
  figure rounding of it (relative difference ~6.13e-10); both are tabulated in ``extended.constants_table``.
* ``G = 6.67430e-11`` is the CODATA 2018 / 2022 recommended value (not exact); used only here.
* Planck length/time and the Bremermann rate are quoted from ``docs/2026-07-31-...md`` sections 1.3 and 4.
  Notation (Emmy Noether, v0.1 section 0.1): ``nu_B`` = Bremermann/Lloyd rate (repo name ``R_max``).
"""

from __future__ import annotations

import math

from .model import C, HBAR, PI

H = 6.62607015e-34  # J s, exact
HBAR_EXACT = H / (2 * PI)  # J s, exact (h / 2 pi)
G = 6.67430e-11  # m^3 kg^-1 s^-2, CODATA 2018 and 2022 (6.67430(15)e-11), not exact

# CODATA recommended (tabulated, 1-sigma last digits in brackets): 1.616255(18)e-35 m, 5.391247(60)e-44 s
PLANCK_LENGTH_CODATA = 1.616255e-35
PLANCK_TIME_CODATA = 5.391247e-44


def planck_length(hbar=HBAR_EXACT, G=G, c=C):
    return math.sqrt(hbar * G / c**3)


def planck_time(hbar=HBAR_EXACT, G=G, c=C):
    return math.sqrt(hbar * G / c**5)


def nu_B_h_form(m, c=C, h=H):
    """Bremermann rate in the form m c^2 / h [op/s] (framework doc section 1.3)."""
    return m * c**2 / h


def nu_B_ML_form(m, c=C, hbar=HBAR_EXACT):
    """Bremermann rate in the Margolus-Levitin convention 2 m c^2 / (pi hbar) [op/s]."""
    return 2 * m * c**2 / (PI * hbar)


def bremermann_factor(m=1.0, h=H, hbar=None):
    """nu_B(ML form) / nu_B(h form) = 2h/(pi hbar). With hbar = h/(2 pi) this is exactly 4."""
    hbar = h / (2 * PI) if hbar is None else hbar
    return nu_B_ML_form(m, hbar=hbar) / nu_B_h_form(m, h=h)
