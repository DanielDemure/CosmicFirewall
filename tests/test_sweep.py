"""Regenerated CSV vs the committed original, grid inference, comparison logic."""

import hashlib

import pytest

from routea import sweep

from conftest import ATOL, ORIG_CSV, ORIG_CSV_SHA256, RTOL


def test_reference_csv_is_the_expected_one():
    assert hashlib.sha256(ORIG_CSV.read_bytes()).hexdigest() == ORIG_CSV_SHA256


def test_default_grid_is_inferred_from_original_csv():
    ref = sweep.read_csv(ORIG_CSV)
    Es = tuple(dict.fromkeys(r.E for r in ref))
    Rs = tuple(dict.fromkeys(r.R for r in ref))
    assert Es == sweep.DEFAULT_E
    assert Rs == sweep.DEFAULT_R
    assert len(ref) == len(Es) * len(Rs) == 20
    # energy-major, radius-minor order
    assert [(r.E, r.R) for r in ref] == [(e, r) for e in Es for r in Rs]


def test_regenerated_csv_matches_original_within_tolerance():
    new = sweep.sweep()
    ref = sweep.read_csv(ORIG_CSV)
    cmp_ = sweep.compare(new, ref, rtol=RTOL, atol=ATOL)
    assert cmp_.ok, cmp_
    assert cmp_.n_rows == 20


def test_regenerated_csv_is_byte_identical_to_original():
    # Stronger than the tolerance test. Holds on IEEE-754 platforms with a
    # correctly rounded log(2); relax to the tolerance test if it ever fails elsewhere.
    assert sweep.format_csv(sweep.sweep()).encode() == ORIG_CSV.read_bytes()


def test_compare_detects_a_perturbed_value():
    ref = sweep.read_csv(ORIG_CSV)
    bumped = list(ref)
    r = bumped[3]
    bumped[3] = sweep.Row(r.E, r.R, r.ops, r.bits * (1 + 1e-9), r.ops_per_bit)
    cmp_ = sweep.compare(bumped, ref, rtol=RTOL, atol=ATOL)
    assert not cmp_.ok
    assert cmp_.per_column["bits"]["max_rel"] == pytest.approx(1e-9, rel=1e-3)
    # a looser tolerance accepts it
    assert sweep.compare(bumped, ref, rtol=1e-8, atol=0.0).ok


def test_compare_rejects_grid_and_length_mismatch():
    ref = sweep.read_csv(ORIG_CSV)
    with pytest.raises(ValueError):
        sweep.compare(ref[:-1], ref, RTOL, ATOL)
    shifted = [sweep.Row(r.E * 2, r.R, r.ops, r.bits, r.ops_per_bit) for r in ref]
    with pytest.raises(ValueError):
        sweep.compare(shifted, ref, RTOL, ATOL)


def test_csv_format_is_stable():
    text = sweep.format_csv(sweep.sweep((1.0,), (1.0,)))
    lines = text.split("\n")
    assert lines[0] == "E,R,ops,bits,ops_per_bit"
    assert lines[1].startswith("1.0,1.0,")
    assert text.endswith("\n") and "\r" not in text


def test_parametric_sweep_other_grid():
    rows = sweep.sweep((1.0, 2.0), (1.0, 3.0, 9.0))
    assert [(r.E, r.R) for r in rows] == [(1.0, 1.0), (1.0, 3.0), (1.0, 9.0), (2.0, 1.0), (2.0, 3.0), (2.0, 9.0)]


def test_logspace_is_deterministic_and_monotonic():
    a = sweep.logspace(-6, 1, 8)
    assert a == sweep.logspace(-6, 1, 8)
    assert all(x < y for x, y in zip(a, a[1:]))
    assert a[0] == pytest.approx(1e-6, rel=1e-12) and a[-1] == pytest.approx(10.0, rel=1e-12)
    with pytest.raises(ValueError):
        sweep.logspace(0, 1, 0)


def test_csv_header_is_byte_compatible_and_units_live_in_sidecar():
    assert ORIG_CSV.read_text().splitlines()[0] == "E,R,ops,bits,ops_per_bit"
    assert sweep.format_csv(sweep.sweep()).splitlines()[0] == "E,R,ops,bits,ops_per_bit"
    import json

    side = json.loads(sweep.format_units_sidecar())
    assert set(side) == set(sweep.HEADER)
    assert side["ops"]["unit"] == "op s^-1" and side["ops"]["symbol"] == "nu_ML"
    assert side["bits"]["unit"].startswith("bit") and side["bits"]["symbol"] == "I_max"
    assert side["R"]["symbol"] == "L" and side["R"]["unit"] == "m"
    assert side["ops_per_bit"]["unit"].startswith("op s^-1 bit^-1")
    assert "A4" in side["ops_per_bit"]["unit"] and "A4" in side["ops_per_bit"]["meaning"]
