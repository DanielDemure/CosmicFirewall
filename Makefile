# Route A reproducibility targets. Requires Python 3.13 (see REPRODUCE.md).
#   make venv        create .venv and install pinned dev requirements
#   make test        run the pytest suite
#   make reproduce   regenerate CSV/PNG into output/ and compare with the originals
#   make verify      test + reproduce + byte-level + pinned PNG sha256 check
# Override the interpreter / venv location, e.g.:
#   make verify VENV=/workspace/cosmicfirewall/venv
PYTHON ?= python3
VENV   ?= .venv
PY     := $(VENV)/bin/python
OUT    ?= output
# pip version of the verified Route A venv (do not float this).
PIP_VERSION ?= 25.1.1
# Pinned sha256 of formalization/ops_per_bit_plot.png (base 9cb0ca3); --strict uses the same value.
PNG_SHA256 ?= 64d3ea2b9f71ef77b4c639b9c3b461125a8752f176512c229035f320b3adc1d4

.PHONY: venv test reproduce verify clean

venv:
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --upgrade pip==$(PIP_VERSION)
	$(PY) -m pip install -r requirements-dev.txt

test:
	$(PY) -m pytest -v

reproduce:
	$(PY) -m routea reproduce --outdir $(OUT) --pdf --strict

verify: test reproduce
	cmp $(OUT)/ops_per_bit.csv formalization/ops_per_bit.csv
	@echo "csv byte-identical to formalization/ops_per_bit.csv"
	cmp $(OUT)/ops_per_bit_plot.png formalization/ops_per_bit_plot.png
	@test "$$(sha256sum $(OUT)/ops_per_bit_plot.png | awk '{print $$1}')" = "$(PNG_SHA256)"
	@echo "png sha256 matches $(PNG_SHA256)"

clean:
	rm -rf $(OUT) .pytest_cache
