"""N2: binding lattice-units-only guard, enforced mechanically on the routeb sources."""

import ast
import re
from pathlib import Path

import numpy as np
import pytest

import routeb
from routeb import dispersion as D
from routeb import si_calibration
from routeb.tolerance import Settings, plain_float

PKG = Path(routeb.__file__).parent
ISOLATED = "si_calibration"
CORE = sorted(p for p in PKG.glob("*.py") if p.stem != ISOLATED)

# SI constant values (CODE: any numeric literal within 1e-6 relative of these is a violation)
SI_VALUES = [299792458.0, 1.054571817e-34, 6.62607015e-34, 6.67430e-11, 6.674e-11, 1.380649e-23,
             1.602176634e-19, 1.616255e-35, 5.391247e-44, 2.176434e-08, 6.02214076e23,
             8.314462618, 9.80665]
# Inclusive window around the SI speed of light (299792458). Catches disguised literals
# such as 3e8, 2.998e8, 3.00e8 and 299792458 itself. Documented also in docs/o3-harness.md.
# The scan is heuristic: computed values, f-strings and non-constant import names are missed.
C_MAGNITUDE_MIN = 2.5e8
C_MAGNITUDE_MAX = 3.5e8
BANNED_NAMES = {"c", "c0", "h", "hbar", "G", "kB", "k_B", "eV", "N_A"}
BANNED_SUBSTRINGS = ("planck", "speed_of_light", "hbar", "boltzmann", "lightspeed")
BANNED_IMPORT_PARTS = {"scipy", "constants", "routea", "astropy", "pint", "sympy"}
RAW_PATTERN = re.compile(r"299792458|1\.05457|6\.62607|6\.674\d*e-?0?11|1\.38064|1\.60217", re.I)


def docstring_nodes(tree):
    out = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.FunctionDef, ast.ClassDef)) and node.body:
            first = node.body[0]
            if isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant) \
                    and isinstance(first.value.value, str):
                out.add(id(first.value))
    return out


def violations(source: str):
    tree = ast.parse(source)
    skip = docstring_nodes(tree)
    found = []
    if RAW_PATTERN.search(source):
        found.append("raw SI constant digits in source")
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            mods = [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            mods = [(node.module or "")] + [a.name for a in node.names]
        else:
            mods = []
        for mod in mods:
            if set(mod.split(".")) & BANNED_IMPORT_PARTS or ISOLATED in mod:
                found.append(f"import {mod}")
        names = []
        if isinstance(node, ast.Name):
            names.append(node.id)
        elif isinstance(node, ast.Attribute):
            names.append(node.attr)
        elif isinstance(node, ast.arg):
            names.append(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.ClassDef)):
            names.append(node.name)
        elif isinstance(node, ast.keyword) and node.arg:
            names.append(node.arg)
        elif isinstance(node, ast.alias):
            names.append(node.asname or node.name.split(".")[-1])
        for n in names:
            if n in BANNED_NAMES or any(s in n.lower() for s in BANNED_SUBSTRINGS):
                found.append(f"identifier {n}")
        if isinstance(node, ast.Call):
            target = _dynamic_import_name(node)
            if target and (set(target.split(".")) & BANNED_IMPORT_PARTS or ISOLATED in target):
                found.append(f"dynamic import {target!r}")
        if isinstance(node, ast.Constant) and id(node) not in skip:
            v = node.value
            if isinstance(v, (int, float)) and not isinstance(v, bool):
                if any(abs(v - s) <= 1e-6 * abs(s) for s in SI_VALUES):
                    found.append(f"numeric literal {v}")
                elif C_MAGNITUDE_MIN <= abs(v) <= C_MAGNITUDE_MAX:
                    found.append(f"c-magnitude literal {v}")
            elif isinstance(v, str) and any(s in v.lower() for s in BANNED_SUBSTRINGS):
                found.append(f"string {v!r}")
    return found


def _dynamic_import_name(node: ast.Call):
    """Module name if this is __import__ or importlib.import_module with a string-constant argument."""
    fn = node.func
    is_dyn = (isinstance(fn, ast.Name) and fn.id in ("__import__", "import_module"))         or (isinstance(fn, ast.Attribute) and fn.attr in ("__import__", "import_module"))
    if not is_dyn:
        return None
    if node.args and isinstance(node.args[0], ast.Constant) and isinstance(node.args[0].value, str):
        return node.args[0].value
    for kw in node.keywords:
        if kw.arg == "name" and isinstance(kw.value, ast.Constant) and isinstance(kw.value.value, str):
            return kw.value.value
    return None


def test_core_modules_exist_and_are_clean():
    assert {"dispersion", "tolerance", "prereg", "cli", "fixtures"} <= {p.stem for p in CORE}
    for path in CORE:
        assert violations(path.read_text()) == [], path.name


@pytest.mark.parametrize("bad", [
    "from scipy.constants import c\n", "import scipy.constants as sc\n",
    "from routea.bounds import x\n", "from routea import model\n",
    "x = 299792458\n", "x = 2.99792458e8\n", "hbar_SI = 1.0\n", "h = 1.0\n",
    "def f(c): return c\n", "v = 6.62607015e-34\n", "k = 1.380649e-23\n", "s = 'speed_of_light'\n",
    "planck_length = 1\n", "from . import si_calibration\n", "from .si_calibration import v0_to_si\n",
    "import routeb.si_calibration\n",
    "x = 3e8\n", "x = 2.998e8\n", "x = 3.00E8\n", "x = 299792458\n",
    "__import__('scipy')\n", "__import__('scipy.constants')\n",
    "__import__(name='routea')\n",
    "import importlib\nimportlib.import_module('routea')\n",
    "import importlib\nimportlib.import_module('routea.bounds')\n",
    "import importlib\nimportlib.import_module('si_calibration')\n",
    "import importlib\nimportlib.import_module(name='astropy')\n"])
def test_scanner_detects_violations(bad):
    assert violations(bad)


def test_scanner_is_heuristic_and_has_a_documented_c_window():
    assert all(C_MAGNITUDE_MIN <= x <= C_MAGNITUDE_MAX for x in (2.998e8, 299792458, 3e8, 2.5e8, 3.5e8))
    # computed values, concatenations and names in variables are missed (heuristic)
    assert violations("x = 2.99792458 * 10**8\n") == []
    assert violations("__import__('sci' + 'py')\n") == []
    assert violations("m = 'scipy'\n__import__(m)\n") == []
    assert violations("x = 2.4e8\n") == []  # just outside the window
    assert violations("x = 3.6e8\n") == []


def test_scanner_ignores_docstrings():
    assert violations('"""no c, no hbar, no Planck units here"""\nx = 1\n') == []


def test_core_never_imports_the_si_calibration_module():
    for path in CORE:
        for node in ast.walk(ast.parse(path.read_text())):
            if isinstance(node, ast.ImportFrom):
                assert ISOLATED not in (node.module or "")
                assert ISOLATED not in [a.name for a in node.names]
            elif isinstance(node, ast.Import):
                assert all(ISOLATED not in a.name for a in node.names)


def test_si_calibration_is_labelled_and_constant_free():
    text = (PKG / "si_calibration.py").read_text()
    assert "CALIBRATION, not a result" in si_calibration.__doc__
    assert "externally supplied" in si_calibration.__doc__
    assert not RAW_PATTERN.search(text)
    assert si_calibration.v0_to_si(0.5, 2.0, 4.0) == 0.25
    for bad in ((1.0, 0.0, 1.0), (1.0, 1.0, -1.0), (float("nan"), 1.0, 1.0), ("1", 1.0, 1.0)):
        with pytest.raises(ValueError):
            si_calibration.v0_to_si(*bad)


def test_importing_routeb_does_not_load_si_calibration_or_routea():
    import subprocess
    import sys
    code = ("import sys, routeb, routeb.dispersion, routeb.tolerance, routeb.prereg, routeb.cli, "
            "routeb.fixtures; "
            "bad=[m for m in sys.modules if m.startswith(('routeb.si_calibration','routea','scipy'))]; "
            "print(bad)")
    out = subprocess.run([sys.executable, "-c", code], capture_output=True, text=True,
                         cwd=PKG.parent, check=True).stdout.strip()
    assert out == "[]"


def test_inputs_must_be_plain_dimensionless_numbers():
    for bad in ("0.8", None, True, float("nan"), float("inf"), np.array([1.0])):
        with pytest.raises(TypeError):
            plain_float(bad, "x")
    assert plain_float(np.float64(0.5), "x") == 0.5
    with pytest.raises(TypeError):
        Settings(k_max="0.8").validate()
    with pytest.raises(TypeError):
        Settings(n_values=(128.0, 256)).validate()
    with pytest.raises(TypeError):
        Settings(coverage_factor=True).validate()
    k = np.zeros(1)
    for bad in (lambda k: np.array([["a"]]), lambda k: np.array([1.0]),
                lambda k: np.array([[np.nan]])):
        with pytest.raises((TypeError, ValueError)):
            D.band_candidates(D.BlochModel("code-check-bad", 1, "hamiltonian", bad), k)
