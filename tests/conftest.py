from pathlib import Path

import pytest

from routea.artifacts import CSV_SHA256 as ORIG_CSV_SHA256
from routea.artifacts import PNG_SHA256 as ORIG_PNG_SHA256

REPO_ROOT = Path(__file__).resolve().parent.parent
ORIG_CSV = REPO_ROOT / "formalization" / "ops_per_bit.csv"
ORIG_PNG = REPO_ROOT / "formalization" / "ops_per_bit_plot.png"
SKELETON = REPO_ROOT / "formalization" / "python_toy_skeleton.py"

# Explicit comparison tolerance used throughout: relative 1e-12, no absolute slack.
RTOL = 1e-12
ATOL = 0.0


@pytest.fixture(scope="session")
def repo_root():
    return REPO_ROOT
