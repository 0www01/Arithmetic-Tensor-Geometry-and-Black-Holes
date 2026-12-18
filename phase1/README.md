# Geometric prices beyond the Page curve

**Equal marginal spectra, unequal fluctuations** · Exploratory research draft v0.1 · 17 December 2026

This project studies Euclidean and arithmetic tensor geometry in finite models of ordered radiation records. A human supplied the question and four-qubit test. An AI assistant developed and tested the proposed results. There has been no independent peer review.

[Read the paper](paper/geometric-prices.pdf) · [Chinese report](docs/research-report-zh.pdf) · [Reproduce](REPRODUCIBILITY.md) · [Sources](docs/SOURCE_AUDIT.md) · [Internal review](docs/SELF_REVIEW.md)

![Two pairings and their release curves](figures/square.png)

## Main results

* A four-index identity characterizes the matching costs determined by the prefix entropy history.
* For coherent sums of independently shared labels with a locally readable common sector, the optimized approximate price has a first-order rate equal to an integral of entropies and a second-order term determined by modular covariances.
* Two explicit three-party states have equal spectra at every cut. At equilateral placement their exact prices differ. At the common smooth rate one has fidelity one and the other's optimum tends to one half.
* For fixed integral coordinates and a common gathering point, the limiting squared error under price and modulus budgets is a Gaussian quadrant probability. One example yields 5/12. A primitive-matrix counterexample prevents a basis-independent physical reading.

The approximation converses depend on specified preprint theorems. No dynamical black hole law or physical interpretation of the modulus is asserted. See [limitations](LIMITATIONS.md).

## Quick start

Use Python 3.12 and TeX Live with pdfLaTeX, BibTeX and standard LaTeX extras. From the project root run

    python -m venv .venv
    . .venv/bin/activate
    python -m pip install -r requirements.txt
    make all

The integer certificate can be checked separately with only Python using the following command.

    python src/certificate.py

## Directory guide

| Path | Contents |
| --- | --- |
| paper/ | Complete LaTeX, BibTeX, generated bibliography and PDF |
| src/ | Deterministic numerical experiments, certificate and data checks |
| data/ | Raw cut spectra, matching enumeration, operator moments, bounds, error curves and reference summary |
| figures/ | Vector PDF and 420 dpi PNG figures |
| docs/ | Chinese report and HTML source, access log, dependency and internal review notes |

No remote repository was created. The archive has no credentials, third-party manuscript copies or invented author identities. Before any public submission a responsible human should examine the proofs, resolve authorship and choose licensing terms. No public redistribution license has been selected on behalf of the requester.
