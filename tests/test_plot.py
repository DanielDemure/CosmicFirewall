"""Plot checks: data series hash (always) and pixel equality (pinned matplotlib only)."""

import hashlib

import matplotlib
import numpy as np
import pytest
from PIL import Image

from routea import plot, sweep

from conftest import ORIG_CSV, ORIG_PNG, ORIG_PNG_SHA256


def _series_hash(fig) -> str:
    ax = fig.axes[0]
    payload = repr([(ln.get_label(), [float(v) for v in ln.get_xdata()], [float(v) for v in ln.get_ydata()]) for ln in ax.lines])
    return hashlib.sha256(payload.encode()).hexdigest()


def test_plot_series_equal_series_built_from_original_csv():
    fig_new = plot.build_figure(sweep.sweep())
    fig_ref = plot.build_figure(sweep.read_csv(ORIG_CSV))
    assert _series_hash(fig_new) == _series_hash(fig_ref)


def test_plot_series_labels_and_axes():
    fig = plot.build_figure(sweep.sweep())
    ax = fig.axes[0]
    assert [ln.get_label() for ln in ax.lines] == ["E=0.001 J", "E=1.0 J", "E=1000.0 J", "E=1000000.0 J"]
    assert ax.get_xscale() == "log" and ax.get_yscale() == "log"
    assert ax.get_xlabel() == "R (m)" and ax.get_ylabel() == "ops per bit per second"
    assert ax.get_title() == "Toy model: ops/sec per bit vs region size R"


def test_plot_series_hash_is_pinned():
    # Pinned so that an accidental change of data or grid is caught.
    fig = plot.build_figure(sweep.sweep())
    assert _series_hash(fig) == "06e7c5c9d1b8117f53c61c0975ebe0b0794e4ef46d286d267e3727dced5359b3"


def test_png_has_original_geometry_and_metadata(tmp_path):
    out = tmp_path / "p.png"
    plot.save(sweep.sweep(), png=out)
    new, ref = Image.open(out), Image.open(ORIG_PNG)
    assert new.size == ref.size == (1600, 1000)
    assert new.info["Software"].startswith("Matplotlib version")


@pytest.mark.skipif(matplotlib.__version__ != "3.9.2", reason="pixel equality only guaranteed for matplotlib 3.9.2")
def test_png_pixel_and_byte_identical_to_original_with_pinned_matplotlib(tmp_path):
    out = tmp_path / "p.png"
    plot.save(sweep.sweep(), png=out)
    assert np.array_equal(np.asarray(Image.open(out).convert("RGBA")), np.asarray(Image.open(ORIG_PNG).convert("RGBA")))
    assert hashlib.sha256(out.read_bytes()).hexdigest() == ORIG_PNG_SHA256


def test_units_variant_labels_and_default_labels_unchanged(tmp_path):
    ref = plot.build_figure(sweep.sweep()).axes[0]
    assert ref.get_ylabel() == "ops per bit per second"  # original label, byte-compatible plot
    u = plot.build_figure(sweep.sweep(), units=True).axes[0]
    assert u.get_ylabel() == r"$\nu_{\mathrm{ML}}/I_{\max}$ [op s$^{-1}$ bit$^{-1}$] (A4: 1 op = 1 bit update)"
    assert u.get_xlabel() == "L (m)"
    assert u.get_title() == r"Toy model: $\nu_{\mathrm{ML}}/I_{\max}$ vs region radius $L$"
    # same data in both variants
    assert _series_hash(plot.build_figure(sweep.sweep(), units=True)) == _series_hash(plot.build_figure(sweep.sweep()))
    out = tmp_path / "u.png"
    plot.save(sweep.sweep(), png=out, units=True)
    assert out.stat().st_size > 10_000
