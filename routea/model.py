"""The Route A toy model, exactly as in ``formalization/python_toy_skeleton.py``.

Formulas (see ``formalization/technical_note.md``):

* Margolus-Levitin: ``ops = 2 E / (pi hbar)``  [1/s]
* Bekenstein (bits): ``bits = 2 pi R E / (hbar c ln 2)``  [dimensionless]
* ``ops_per_bit = ops / bits``  [1/s], closed form ``c ln2 / (pi^2 R)``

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


def margolus_levitin_ops(E, hbar=HBAR):
    """Upper bound on orthogonal state transitions per second, 2E/(pi hbar)."""
    return 2 * E / (PI * hbar)


def bekenstein_bits(R, E, hbar=HBAR, c=C):
    """Bekenstein bound converted to bits, 2 pi R E / (hbar c ln 2)."""
    return (2 * PI * R * E) / (hbar * c * LN2)


def ops_per_bit_closed_form(R, c=C):
    """Algebraic result of ML / Bekenstein: c ln2 / (pi^2 R). Independent of E."""
    return c * LN2 / (PI**2 * R)


def ops_per_bit(R: float, E: float) -> float:
    """ML ops divided by Bekenstein bits; ``inf`` if bits is not positive
    (same guard as the skeleton)."""
    ops = margolus_levitin_ops(E)
    bits = bekenstein_bits(R, E)
    return ops / bits if bits > 0 else float("inf")
