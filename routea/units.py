"""Minimal SI dimension tracking (kg, m, s), no third-party dependency.

``Quantity`` carries a float value and an exponent triple over (kg, m, s).
It supports only ``*`` and ``/`` (and multiplication by plain numbers), which
is all the Route A formulas use. Passing ``Quantity`` objects through the real
model functions therefore checks their dimensional consistency.
"""

from __future__ import annotations

from dataclasses import dataclass

Dim = tuple[int, int, int]  # exponents of (kg, m, s)

DIMENSIONLESS: Dim = (0, 0, 0)
LENGTH: Dim = (0, 1, 0)
TIME: Dim = (0, 0, 1)
FREQUENCY: Dim = (0, 0, -1)
VELOCITY: Dim = (0, 1, -1)
ENERGY: Dim = (1, 2, -2)  # J = kg m^2 s^-2
ACTION: Dim = (1, 2, -1)  # J s = kg m^2 s^-1


def _add(a: Dim, b: Dim) -> Dim:
    return (a[0] + b[0], a[1] + b[1], a[2] + b[2])


def _sub(a: Dim, b: Dim) -> Dim:
    return (a[0] - b[0], a[1] - b[1], a[2] - b[2])


@dataclass(frozen=True)
class Quantity:
    value: float
    dim: Dim = DIMENSIONLESS

    def __mul__(self, other):
        if isinstance(other, Quantity):
            return Quantity(self.value * other.value, _add(self.dim, other.dim))
        return Quantity(self.value * other, self.dim)

    def __rmul__(self, other):
        return Quantity(other * self.value, self.dim)

    def __truediv__(self, other):
        if isinstance(other, Quantity):
            return Quantity(self.value / other.value, _sub(self.dim, other.dim))
        return Quantity(self.value / other, self.dim)

    def __rtruediv__(self, other):
        return Quantity(other / self.value, _sub(DIMENSIONLESS, self.dim))
