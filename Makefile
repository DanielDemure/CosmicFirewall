# Route A reproducibility targets. Requires Python 3.13 (see REPRODUCE.md).
#   make venv        create .venv and install pinned dev requirements
#   make test        run the pytest suite
#   make reproduce   regenerate CSV/PNG into output/ and compare with the originals
#   make verify      test + reproduce + byte-level diff against the committed files
# Override the interpreter / venv location, e.g.:
#   make verify VENV=/workspace/cosmicfirewall/venv
PYTHON ?= python3
VENV   ?= .venv
PY     := $(VENV)/bin/python
OUT    ?= output

.PHONY: venv test reproduce verify clean

venv:
	$(PYTHON) -m venv $(VENV)
	$(PY) -m pip install --upgrade pip
	$(PY) -m pip install -r requirements-dev.txt

test:
	$(PY) -m pytest -v

reproduce:
	$(PY) -m routea reproduce --outdir $(OUT) --pdf --strict

verify: test reproduce
	cmp $(OUT)/ops_per_bit.csv formalization/ops_per_bit.csv
	@echo "csv byte-identical to formalization/ops_per_bit.csv"
	@cmp $(OUT)/ops_per_bit_plot.png formalization/ops_per_bit_plot.png \
	  && echo "png byte-identical to formalization/ops_per_bit_plot.png" \
	  || echo "NOTE: png differs byte-wise (informational unless matplotlib==3.9.2)"

clean:
	rm -rf $(OUT) .pytest_cache
