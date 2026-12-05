"""The Route A toy model, exactly as in ``formalization/python_toy_skeleton.py``.

Symbols follow Emmy Noether's formalisation note v0.1, section 0.1
(``L`` radius [m], ``I_max`` capacity [bit], ``nu_ML`` Margolus-Levitin bound [op/s],
``nu_B`` Bremermann rate [op/s], ``v`` model max speed, ``c`` measured invariant speed).
Mapping to the names used in the repo:

    L        = R          (skeleton, CSV column ``R``)
    nu_ML    = u_max, nu_max, ``ops``   (CSV column ``ops``)
    I_max    = N_max, ``bits``          (CSV column ``bits``)
    nu_ML / I_max = ops/bits = ``ops_per_bit`` (CSV column ``ops_per_bit``)
    nu_B     = R_max (framework doc, Bremermann)

Formulas (see ``formalization/technical_note.md``):

* Margolus-Levitin: ``nu_ML = 2 E / (pi hbar)``  [op/s]
* Bekenstein (bits): ``I_max = 2 pi L E / (hbar c ln 2)``  [bit, dimensionless]
* ``nu_ML / I_max``  [op s^-1 bit^-1; equals s^-1 under assumption A4: one op updates one bit],
  closed form ``c ln2 / (pi^2 L)``

The operation order of every expression is kept identical to the skeleton so
that IEEE-754 results are bit-identical to the committed CSV. The functions
only use ``*`` and ``/`` so they also accept ``routea.units.Quantity``.
"""

from __future__ import annotations

import math

# Constants exactly as hard-coded in the skeleton (not re-derived or updated).
HBAR = 1.054571817e-34  # J s (CODATA 2018 rounded, as in the skeleton)
C = 299792458.0  # m/s (exact in SI)
PI = math.pi
LN2 = math.log(2)


def nu_ML(E, hbar=HBAR):
    """Margolus-Levitin bound on the op rate, nu_ML = 2E/(pi hbar) [op/s]."""
    return 2 * E / (PI * hbar)


def I_max(L, E, hbar=HBAR, c=C):
    """Bekenstein capacity in bits, I_max = 2 pi L E / (hbar c ln 2)."""
    return (2 * PI * L * E) / (hbar * c * LN2)


def rate_per_bit_closed_form(L, c=C):
    """Algebraic result of nu_ML / I_max: c ln2 / (pi^2 L). Independent of E.

    Circularity: c enters through the Bekenstein bound, not through nu_ML.
    """
    return c * LN2 / (PI**2 * L)


def rate_per_bit(L: float, E: float) -> float:
    """nu_ML / I_max [op s^-1 bit^-1]; ``inf`` if I_max is not positive
    (same guard as the skeleton). Equals s^-1 under assumption A4."""
    ops = nu_ML(E)
    bits = I_max(L, E)
    return ops / bits if bits > 0 else float("inf")


# --- legacy names used in the repo / skeleton (kept for parity tests) ---------------------
margolus_levitin_ops = nu_ML
bekenstein_bits = I_max
ops_per_bit_closed_form = rate_per_bit_closed_form
ops_per_bit = rate_per_bit
