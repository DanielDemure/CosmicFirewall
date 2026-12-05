"""ADVISORY validity diagnostics -- not part of the reproduction.

The Bekenstein bound is normally stated for weakly gravitating systems that
fit in a sphere of radius R with total energy E. These helpers report where a
grid point sits relative to three scales, so a reader can see whether the
toy numbers are inside the bound's usual regime. Nothing here changes the
reproduced CSV/plot. ``G`` is the CODATA 2018 value; it is NOT used anywhere
in the repository's own computation.

Columns:
  R_over_compton  = R / (hbar c / E)     should be >> 1 (else bound is not meaningful)
  R_over_schwarz  = R / (2 G E / c^4)    should be >> 1 (else system is a black hole)
  bits            = Bekenstein bound     should be >> 1 (else the bound is vacuous)
  v_over_c        = (nu_ML/I_max) * (L / I_max^(1/3)) / c
                    the "bit spacing x update rate" speed suggested by the
                    heuristic in formalization/technical_note.md (see findings F4).
"""

from __future__ import annotations

from dataclasses import dataclass

from .model import C, HBAR, I_max, rate_per_bit

G = 6.67430e-11  # m^3 kg^-1 s^-2


@dataclass(frozen=True)
class Regime:
    E: float
    R: float
    bits: float
    R_over_compton: float
    R_over_schwarz: float
    v_over_c: float


def regime(E: float, R: float) -> Regime:  # R = L (radius, m)
    bits = I_max(R, E)
    compton = HBAR * C / E
    schwarz = 2 * G * E / C**4
    spacing = R / bits ** (1.0 / 3.0)
    return Regime(E, R, bits, R / compton, R / schwarz, rate_per_bit(R, E) * spacing / C)


def format_table(rows) -> str:
    out = ["E_J,R_m,bits,R_over_compton,R_over_schwarz,v_over_c"]
    for r in rows:
        x = regime(r.E, r.L)
        out.append(
            f"{x.E!r},{x.R!r},{x.bits:.6e},{x.R_over_compton:.6e},"
            f"{x.R_over_schwarz:.6e},{x.v_over_c:.6e}"
        )
    return "\n".join(out) + "\n"
