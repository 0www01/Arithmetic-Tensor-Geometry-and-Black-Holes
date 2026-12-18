PYTHON ?= python
.PHONY: all experiments check paper clean chinese
all: paper
experiments:
	OPENBLAS_NUM_THREADS=1 $(PYTHON) src/experiment.py
check: experiments
	$(PYTHON) src/certificate.py
	$(PYTHON) src/check.py
paper: check
	cd paper && pdflatex -halt-on-error -interaction=nonstopmode main.tex && bibtex main && pdflatex -halt-on-error -interaction=nonstopmode main.tex && pdflatex -halt-on-error -interaction=nonstopmode main.tex
	cp paper/main.pdf paper/geometric-prices.pdf
chinese:
	$(PYTHON) docs/print_report.py
clean:
	rm -f paper/main.aux paper/main.blg paper/main.log paper/main.out paper/main.pdf paper/main.toc
