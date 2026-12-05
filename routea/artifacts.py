"""Pinned SHA-256 of the committed Route A artifacts (formalization/, base 9cb0ca3).

These are the hashes that ``python -m routea reproduce --strict`` and ``make verify``
require. They match formalization/ops_per_bit.csv and
formalization/ops_per_bit_plot.png as committed at 9cb0ca3 (and unchanged through
the Route A series).
"""

from __future__ import annotations

import hashlib
from pathlib import Path

CSV_SHA256 = "a7e46c25befbbf4d24e067d2f5c811bfc20447789a4feb863e19e067ebdc3ade"
PNG_SHA256 = "64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4"


def sha256_file(path: Path | str) -> str:
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def strict_errors(csv_path: Path | str, png_path: Path | str) -> list[str]:
    """Error messages that make ``--strict`` fail; empty means both artifacts match."""
    errors = []
    csv_hash = sha256_file(csv_path)
    if csv_hash != CSV_SHA256:
        errors.append(f"csv sha256 {csv_hash} != {CSV_SHA256}")
    png_hash = sha256_file(png_path)
    if png_hash != PNG_SHA256:
        errors.append(f"png sha256 {png_hash} != {PNG_SHA256}")
    return errors
