from pathlib import Path

import pytest

REPO_ROOT = Path(__file__).resolve().parent.parent
ORIG_CSV = REPO_ROOT / "formalization" / "ops_per_bit.csv"
ORIG_PNG = REPO_ROOT / "formalization" / "ops_per_bit_plot.png"
SKELETON = REPO_ROOT / "formalization" / "python_toy_skeleton.py"

# sha256 of the committed originals at 9cb0ca3 (guards against a silently changed reference).
ORIG_CSV_SHA256 = "a7e46c25befbbf4d24e067d2f5c811bfc20447789a4feb863e19e067ebdc3ade"
ORIG_PNG_SHA256 = "64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4"

# Explicit comparison tolerance used throughout: relative 1e-12, no absolute slack.
RTOL = 1e-12
ATOL = 0.0


@pytest.fixture(scope="session")
def repo_root():
    return REPO_ROOT
