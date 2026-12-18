# Reproduction guide

Use the project root as the current directory. The reference run used Python 3.12.16, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8 and pdfTeX from TeX Live 2025 with BibTeX. No network calls or downloaded datasets are used in the calculations.

## Rebuild the results

1. Create a virtual environment with Python 3.12 and install the pinned packages from requirements.txt.
2. Run **make check**. This rebuilds all experimental tables and figures, verifies the 64-copy rational bound, and checks regression constants. Assertions must be enabled. Use a single BLAS thread for the reference run.
3. Run **make paper** to repeat the checks and build the article. Standard TeX Live with LaTeX extras, Latin Modern, AMS fonts and BibTeX is sufficient. To compile only the article using included graphics, run the following commands.

        cd paper
        pdflatex -halt-on-error main.tex
        bibtex main
        pdflatex -halt-on-error main.tex
        pdflatex -halt-on-error main.tex
        cp main.pdf geometric-prices.pdf

4. The Chinese report is an optional separate build. Install the pinned packages in docs/requirements-report.txt and the Noto Sans CJK Regular and Bold TTC fonts. Run **make chinese**. Set NOTO_DIR to the folder containing NotoSansCJK-Regular.ttc and NotoSansCJK-Bold.ttc if outside the default Debian directory. The script uses Simplified Chinese face index 2 and only the local HTML and vector figures. No online service is needed.

The reference environment had a partial TeX installation. A local format was built from the installed pdflatex.ini and a map assembled from the installed AMS and Latin Modern font maps. The manuscript uses standard packages and contains no absolute build paths. A normal TeX Live installation handles these settings.

## Output dictionary

| File in data/ | Meaning |
| --- | --- |
| square_cuts.csv | All proper cuts of both four-qubit states, squared singular values, rank and entropy |
| square_curves.csv | Prefix entropy and center-memory price at each step |
| matchings.csv | All pairings at 4, 6, 8 and 10 sites, unit line gaps and unit polygon sides |
| matching_summary.csv | Grouped counts and maximum spread at fixed history |
| isospectral_cuts.csv | Nonzero reduced spectra before and after seeded complex local rotations |
| modular_variance.csv | Direct-sum prices and analytic versus operator moments on three geometries |
| shapes.csv | Isosceles triangle sweep with d equal to two |
| fidelity_bounds.csv | Truncation lower bound and threshold-based upper bound for every n through 1024 |
| arithmetic.csv | Exact count-distribution calculation performed numerically and its Gaussian limit |
| dense_arithmetic.csv | Explicit one- and two-copy tests of grid, norm and price accounting |
| results.json | Representative values, seed and package versions |

The distribution calculations use binomial survival functions. Small cases are checked by exact integer combinations. Decimal comparisons allow roundoff. The 64-copy certificate uses only integers and fractions. The random seed determines unitary tests, not any claimed law. The high-resolution PNGs and vector PDFs come from identical data.

The SHA256SUMS file records the shipped files. Run **sha256sum -c SHA256SUMS** on a fresh extraction. Regenerating plots or PDFs may change binary metadata and floating point least digits. Validation should use the regression tests after a rebuild.
