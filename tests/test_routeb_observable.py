"""What the harness fit measures (0023, documentation test, no physics).

The fit E^2 = M^2 + v0^2 k^2 + b k^4 returns the k -> 0 coefficient v0. It is NOT the maximum group
velocity max_k |d omega / dk|. ChatGPT round 3 (section c) pointed this out; docs/o3-harness.md
section "What v0 measures" records the consequence. Analytic fixture only: not a species.
"""

import numpy as np
import pytest

from routeb import fixtures as F
from routeb.dispersion import extract


def axis_max_group_velocity(J, M):
    """max over 0 < k <= pi/2 of d/dk sqrt(J^2 sin^2 k + M^2) for the dirac_3d fixture on an axis."""
    k = np.linspace(1e-6, np.pi / 2, 200001)
    vg = J * J * np.sin(k) * np.cos(k) / np.sqrt(J * J * np.sin(k) ** 2 + M * M)
    return float(vg.max())


def test_fit_is_the_low_k_coefficient_not_the_maximum_group_velocity():
    v0 = {M: extract(F.dirac_3d(1.0, M), 256, 0.8).v0 for M in (0.0, 0.3, 0.6)}
    # the k -> 0 coefficient does not see the mass of this fixture at all ...
    assert v0[0.3] == pytest.approx(v0[0.0], rel=1e-9)
    assert v0[0.6] == pytest.approx(v0[0.0], rel=1e-9)
    # ... while the maximum group velocity of the same fixture does (0.744 and 0.566 here)
    vmax = {M: axis_max_group_velocity(1.0, M) for M in (0.0, 0.3, 0.6)}
    assert vmax[0.0] == pytest.approx(1.0, abs=1e-3)
    assert vmax[0.3] < 0.75 and vmax[0.6] < 0.57
    assert vmax[0.0] - vmax[0.6] > 0.4
