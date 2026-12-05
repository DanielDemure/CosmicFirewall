"""Analytic fixtures. CODE CHECKS ONLY, not physics results and not species.

Each fixture has a known exact dispersion, so the harness can be verified against it:
  dirac_3d : E^2 = J^2 * sum_i sin^2(k_i) + M^2   (4x4 naive lattice Dirac H(k))
  dirac_2d : E^2 = J^2 * sum_i sin^2(k_i) + M^2   (2x2)
  toy_1d   : E^2 = J^2 sin^2(k) + M^2             (2x2)
  dirac_3d_qca : U(k) = exp(-i dt H_dirac3d(k)), quasi-energy = dt * E, so v0 = J * dt
For all of them the low-k speed is v0 = J (times dt for the unitary one) and the
leading correction is n = 2 with negative sign. J and M are free test inputs;
they say nothing about any species or rule.
"""

from __future__ import annotations

import numpy as np

from .dispersion import BlochModel

_S0 = np.eye(2, dtype=complex)
_SX = np.array([[0, 1], [1, 0]], dtype=complex)
_SY = np.array([[0, -1j], [1j, 0]], dtype=complex)
_SZ = np.array([[1, 0], [0, -1]], dtype=complex)

ALPHA = [np.kron(_SX, s) for s in (_SX, _SY, _SZ)]  # 4x4, anticommuting
BETA = np.kron(_SZ, _S0)


def dirac_3d(J: float = 1.0, M: float = 0.0) -> BlochModel:
    def bloch(k):
        return J * sum(np.sin(k[i]) * ALPHA[i] for i in range(3)) + M * BETA
    return BlochModel(f"fixture:dirac_3d(J={J},M={M})", 3, "hamiltonian", bloch)


def dirac_2d(J: float = 1.0, M: float = 0.0) -> BlochModel:
    def bloch(k):
        return J * (np.sin(k[0]) * _SX + np.sin(k[1]) * _SY) + M * _SZ
    return BlochModel(f"fixture:dirac_2d(J={J},M={M})", 2, "hamiltonian", bloch)


def toy_1d(J: float = 1.0, M: float = 0.0) -> BlochModel:
    def bloch(k):
        return J * np.sin(k[0]) * _SX + M * _SZ
    return BlochModel(f"fixture:toy_1d(J={J},M={M})", 1, "hamiltonian", bloch)


def dirac_3d_qca(J: float = 1.0, M: float = 0.0, dt: float = 0.5) -> BlochModel:
    base = dirac_3d(J, M)

    def u(k):
        w, v = np.linalg.eigh(base.matrix(k))
        return (v * np.exp(-1j * dt * w)) @ v.conj().T
    return BlochModel(f"fixture:dirac_3d_qca(J={J},M={M},dt={dt})", 3, "unitary", u)


REGISTRY = {"dirac_3d": dirac_3d, "dirac_2d": dirac_2d, "toy_1d": toy_1d,
            "dirac_3d_qca": dirac_3d_qca}
