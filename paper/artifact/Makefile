# Unified Reproducibility Pipeline for Quod 2026 Preprint Artifact
# Run from repository root: make -C paper/artifact all

PYTHON ?= python3
NIX_DEV ?= LD_LIBRARY_PATH= nix develop --command

.PHONY: all tables figures tests experiments bundle privacy-check pdf clean

all: tests tables figures bundle privacy-check

tests:
	$(PYTHON) -m unittest discover -s boe_compiler_clean/tests -v
	$(PYTHON) -m unittest discover -s external_validation/tests -v

experiments:
	$(NIX_DEV) $(PYTHON) ../../scripts/scan_symbolic.py --out results/symbolic_scan_raw --scope-timeout 60 --max-workers 2 --quiet
	$(NIX_DEV) $(PYTHON) run_local_experiments.py

tables:
	$(PYTHON) reproduce.py --skip-figures

figures:
	$(PYTHON) reproduce.py --only-figures

bundle:
	$(PYTHON) reproduce.py --build-public-bundle

privacy-check:
	$(PYTHON) reproduce.py --privacy-check

pdf:
	cd .. && pdflatex -interaction=nonstopmode main.tex && bibtex main && pdflatex -interaction=nonstopmode main.tex && pdflatex -interaction=nonstopmode main.tex

clean:
	rm -f ../main.aux ../main.bbl ../main.blg ../main.log ../main.out ../main.toc
