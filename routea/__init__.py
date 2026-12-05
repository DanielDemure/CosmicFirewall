"""Route A reproducibility package for the Cosmic Firewall toy model.

Reproduces ``formalization/ops_per_bit.csv`` and
``formalization/ops_per_bit_plot.png`` from the formulas hard-coded in
``formalization/python_toy_skeleton.py``. No physics is added here: the
formulas, constants and operation order are copied from the skeleton so that
results stay bit-for-bit comparable. See ``docs/route-a-findings.md`` for
open questions about the underlying math.

Provenance: this package is a *reconstruction*, not the historical code. The
original script that produced the CSV and PNG was not found (searched
2026-12-05). The CSV is byte-identical (sha256 a7e46c25...3ade) to the output
of the skeleton's own ``margolus_levitin_ops`` and ``bekenstein_bits`` over the
4 x 5 (E, R) grid written with Python's ``csv`` module, which shows the values
follow from the skeleton; it does not show how they were originally produced.
"""

__version__ = "0.1.0"
