"""Deterministic rendering of the ops-per-bit plot (matplotlib Agg).

Uses the object-oriented ``Figure`` API with the Agg canvas, the matplotlib
*default* style (user ``matplotlibrc`` ignored), the layout of the committed
plot (8x5 in, 200 dpi, log-log, circle markers, dashed grid) and fixed file
metadata (no creation timestamps). With the pinned matplotlib (3.9.2, the
version recorded in the committed PNG) the output is pixel-identical to
``formalization/ops_per_bit_plot.png``.
"""

from __future__ import annotations

from pathlib import Path

import matplotlib as mpl
import matplotlib.style  # noqa: F401  (registers mpl.style)
from matplotlib.backends.backend_agg import FigureCanvasAgg
from matplotlib.figure import Figure

FIGSIZE = (8, 5)
DPI = 200
TITLE = "Toy model: ops/sec per bit vs region size R"
XLABEL = "R (m)"
YLABEL = "ops per bit per second"
# Variant with explicit units. ops is s^-1, bits is dimensionless, so ops_per_bit is a RATE
# in s^-1 per bit (not a dimensionless ratio). Default plot keeps YLABEL (pixel-identical to the
# committed PNG); the units variant is an additional file.
YLABEL_UNITS = "ops per bit per second [s$^{-1}$ per bit]"
XLABEL_UNITS = "R (m)"

PNG_METADATA = {"Software": f"Matplotlib version{mpl.__version__}, https://matplotlib.org/"}
# CreationDate=None drops the timestamp, which would make the PDF non-deterministic.
PDF_METADATA = {"Creator": "routea", "Producer": "matplotlib", "CreationDate": None}


def build_figure(rows, units: bool = False) -> Figure:
    """One curve per distinct E (in order of first appearance)."""
    series: dict[float, tuple[list, list]] = {}
    for r in rows:
        xs, ys = series.setdefault(r.E, ([], []))
        xs.append(r.R)
        ys.append(r.ops_per_bit)
    with mpl.style.context("default"):
        fig = Figure(figsize=FIGSIZE)
        FigureCanvasAgg(fig)
        ax = fig.add_subplot()
        for E, (xs, ys) in series.items():
            ax.loglog(xs, ys, marker="o", label=f"E={E} J")
        ax.set_xlabel(XLABEL_UNITS if units else XLABEL)
        ax.set_ylabel(YLABEL_UNITS if units else YLABEL)
        ax.set_title(TITLE)
        ax.legend()
        ax.grid(which="both", ls="--", alpha=0.5)
    return fig


def save(rows, png: str | Path | None = None, pdf: str | Path | None = None, units: bool = False) -> None:
    with mpl.style.context("default"):
        fig = build_figure(rows, units=units)
        if png is not None:
            Path(png).parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(png, dpi=DPI, format="png", metadata=PNG_METADATA)
        if pdf is not None:
            Path(pdf).parent.mkdir(parents=True, exist_ok=True)
            fig.savefig(pdf, format="pdf", metadata=PDF_METADATA)
