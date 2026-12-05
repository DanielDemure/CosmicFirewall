"""Rule-independent harness for Route B observable O3 (lattice units, a = hbar = 1).

What this package is: generic numerics (dispersion extraction, doubler exclusion,
low-k fit, ka -> 0 extrapolation, tolerance delta) plus a pre-registration gate
(method/tolerance record + sha256 lock) in front of the two-species comparison.

What it is NOT: it chooses no species rule (C1/C2/C3 are undecided, Daniel
decides), it contains no speed of light and no Bekenstein/Margolus-Levitin
derived rate, and it produces no physics result. Fixtures in ``routeb.fixtures``
are analytic CODE CHECKS only.

See docs/o3-harness.md.
"""

__version__ = "0.1.0"
