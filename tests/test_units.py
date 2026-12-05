"""SI dimension checks, run through the real model functions via Quantity."""

import pytest

from routea import model, units
from routea.units import ACTION, DIMENSIONLESS, ENERGY, FREQUENCY, LENGTH, VELOCITY, Quantity

hbar = Quantity(model.HBAR, ACTION)  # J s
c = Quantity(model.C, VELOCITY)  # m/s
E = Quantity(1e2, ENERGY)  # J
R = Quantity(1.0, LENGTH)  # m


def test_action_and_energy_dimensions_are_consistent():
    # J = kg m^2 s^-2 ; J s = kg m^2 s^-1
    assert ENERGY == (1, 2, -2)
    assert ACTION == (1, 2, -1)
    assert (E * Quantity(1.0, units.TIME)).dim == ACTION


def test_margolus_levitin_is_a_rate():
    ops = model.margolus_levitin_ops(E, hbar=hbar)
    assert ops.dim == FREQUENCY
    assert ops.value == model.margolus_levitin_ops(E.value)


def test_bekenstein_bits_is_dimensionless():
    bits = model.bekenstein_bits(R, E, hbar=hbar, c=c)
    assert bits.dim == DIMENSIONLESS
    assert bits.value == model.bekenstein_bits(R.value, E.value)


def test_ratio_is_a_rate_and_c_over_R_matches():
    ops = model.margolus_levitin_ops(E, hbar=hbar)
    bits = model.bekenstein_bits(R, E, hbar=hbar, c=c)
    ratio = ops / bits
    assert ratio.dim == FREQUENCY
    closed = c / R  # same dimensions as the closed form c ln2 / (pi^2 R)
    assert closed.dim == ratio.dim


def test_ratio_times_radius_is_a_velocity():
    ratio = model.margolus_levitin_ops(E, hbar=hbar) / model.bekenstein_bits(R, E, hbar=hbar, c=c)
    assert (ratio * R).dim == VELOCITY


def test_wrong_input_dimension_is_detected():
    # Passing a length where an energy belongs must NOT yield a dimensionless bit count.
    bad_E = Quantity(1e2, LENGTH)
    bits = model.bekenstein_bits(R, bad_E, hbar=hbar, c=c)
    assert bits.dim != DIMENSIONLESS


def test_quantity_arithmetic_basics():
    a = Quantity(6.0, LENGTH)
    b = Quantity(3.0, units.TIME)
    assert (a / b).dim == VELOCITY and (a / b).value == 2.0
    assert (2 * a).dim == LENGTH and (1 / b).dim == FREQUENCY


def test_ops_per_bit_is_a_rate_per_bit_not_a_dimensionless_ratio():
    ops = model.margolus_levitin_ops(E, hbar=hbar)
    bits = model.bekenstein_bits(R, E, hbar=hbar, c=c)
    assert ops.dim == FREQUENCY and bits.dim == DIMENSIONLESS
    assert (ops / bits).dim == FREQUENCY != DIMENSIONLESS
