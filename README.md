# Arithmetic Tensor Geometry and Black Holes

**Second-order tensor prices on a line: wire budgets, invisible moments, and the joint spectra of Haar cuts**

**Exploratory research draft · v0.2.0 · 18 December 2026**

> **Research status.** This is an AI-assisted, unrefereed exploratory research project. It has no named human authors or institutional affiliations, no DOI, and no claim of scientific priority. The results are proved conditionally on the external mathematical inputs (E), (C), and (M) described below; those inputs have not been independently certified here. No external peer review, Lean formalization, or human validation of the new arguments has been obtained. Despite the repository name, the project does **not** model gravitational dynamics and does **not** claim to solve the black-hole information paradox. The black-hole vocabulary refers only to the Page random-state benchmark for radiation records.

[English paper (PDF)](paper/main.pdf) · [LaTeX source](paper/main.tex) · [中文研究报告 (PDF)](docs/report-zh.pdf) · [Internal review](docs/SELF_REVIEW.md) · [Literature and access ledger](docs/SOURCES.md) · [Phase I archive](phase1/README.md)

![Distributed release curves and their infinite-size limits](figures/chain.png)

## 中文说明

中文研究报告：[**PDF**](docs/report-zh.pdf) · [HTML 源文件](docs/report-zh.html)。第一阶段的历史项目完整保留在 [phase1/README.md](phase1/README.md)，其中包含第一阶段英文论文、中文报告、证明、数据、代码、自我审查与文献调查记录。

本项目研究有限维多方纯态的欧氏与算术张量价格、固定链路预算与谱预算的二阶差异、有限阶模矩不可区分性，以及 Haar 随机态的联合谱极限。全部成果属于未经同行评审的探索性研究，由 AI 辅助完成；没有虚构作者、机构、DOI、同行评审状态或科学优先权。研究依赖论文中明确列出的外部数学假设 (E)、(C)、(M)，不声称解决黑洞信息悖论，也不包含黑洞引力量子动力学、岛公式、解码协议或实验预言。详细局限见 [Scope and limitations](#scope-assumptions-and-limitations)。

## Overview

The repository studies two notions of the cost of approximating a finite-dimensional multipartite pure state. A **spectral price** is a monotone satisfying ordinary Euclidean tensor-price axioms; a **wire cost** fixes pair-wire resources before the approximation. On a line these two costs have the same first-order rate but different second-order fluctuations. For Haar random states, a separate state-weighted joint spectral law determines the modular covariance between cuts and produces quantitative Page-model benchmarks.

The project has two layers:

- **Phase II (this directory, v0.2.0)** proves a second-order normal approximation for arbitrary pure states on a line under (E), identifies a joint Gaussian wire-budget optimization on trees, constructs states with identical cut spectra and finitely many matching modular moments but unequal tensor prices, derives a joint spectral law for Haar cuts without price assumptions, and revisits the arithmetic approximation limit under (E) and (M).
- **Phase I (`phase1/`)** is preserved in full as the historical v0.1 project. It contains the original isospectral three-party example, the flagged-state approximation analysis, the first arithmetic limit, and its own self-review, source audit, data, and code.

The repository is public for scholarly inspection and verification. It has **no open-source license**; see [License](#license).

## Main results

### 1. Second-order tensor prices for arbitrary multipartite pure states on a line

Let \(x_1<\cdots<x_m\) be collinear, \(g_i=x_{i+1}-x_i\), \(D=\sum_{i<m}g_i\), and let \(S_i\) be the entropy of the prefix \(I_i=[1,i]\). Write \(K_i\) for the negative binary logarithm of the prefix marginal, lifted to the global space and zero on its kernel, and put \(k_i=K_i-S_i\). For a fixed pure state \(\psi\), set

$$
R=\sum_{i=1}^{m-1} g_i S_i,
\qquad
V=\left\|\sum_{i=1}^{m-1} g_i (K_i-S_i)\psi\right\|^2 .
$$

Under the ordinary Euclidean price axioms (E), with fixed local dimensions and no symmetry, flag, or sector hypothesis, the optimal approximation satisfies

$$
F_n(nR+z\sqrt n)\longrightarrow \Phi\!\left(\frac{z}{\sqrt V}\right)
\quad (V>0,\; z\in\mathbb R),
$$

and, for \(0<h<1\),

$$
B_n(h)=nR+\sqrt{nV}\,\Phi^{-1}(h)+o(\sqrt n).
$$

Here \(\Phi\) is the standard normal distribution function and

$$
F_n(B)=\sup_{P(X)\le B,\;\|X\|=1}
\left|\langle X,\psi^{\otimes n}\rangle\right|^2
$$

is the optimal squared fidelity over arbitrary unit candidates of spectral price at most \(B\). The formula includes \(V=0\) in the budget statement. The proof uses only (E), not the correlation hypothesis (C) or the arithmetic hypothesis (M); its variance includes the modular cross terms between different cuts. The result is a limit theorem for commuting permutation-sector measurements, not a simultaneous measurement of the original noncommuting modular generators.

### 2. Joint Gaussian entanglement costs on trees

If pair wires must be fixed in advance, let \(C_n(h)\) be the least total pair-wire cost of a pure restriction with squared fidelity at least \(h\), with no restriction on individual wire dimensions. On a line, with the same centered Gaussian vector \(Z\) appearing in the line theorem,

$$
C_n(h)=nR+\sqrt n\,
\inf\left\{g\cdot z:\Pr[Z_i\le z_i\ \forall i]\ge h\right\}
+o(\sqrt n).
$$

This statement uses only bipartite rank and is independent of (E). It also holds on a finite weighted tree with positive edge lengths and parties at its vertices, with all edge covariances retained. The theorem optimizes a joint probability at fixed squared fidelity; it does not settle the trace-distance optimization for mixed outputs or arbitrary protocols. Exact tree costs and earlier second-order edge bounds are prior work of Yamasaki, Soeda and Murao (*Phys. Rev. A* **96**, 032330 (2017)); the contribution here is the joint Gaussian box law and its combination with the line analysis.

A useful check is the two-pair example on two unit gaps: at \(h=1/2\) the spectral second-order coefficient is zero, while the wire coefficient is

$$
2\sigma\Phi^{-1}\!\left(\frac{1}{\sqrt2}\right)>0,
$$

because a weighted total budget and separate edge constraints optimize different probabilities. No compatible spectral systems on arbitrary CAT(0) metrics are constructed.

### 3. Finite-moment indistinguishability and unequal tensor prices

For every integer \(m\ge 3\) there are two finite tripartite pure states with:

- identical spectra at every cut;
- identical expectations of every ordered product of fewer than \(m\) cut modular Hamiltonians;
- different exact Euclidean prices at every placement of the three distinct sites, including collinear placements.

The construction distributes \(m\) bits to the three edges by a surjection and forms the even and odd parity sectors as coherent orthogonal sums. If the edge lengths are \(d_e\), put \(D=\sum_e d_e/2\) and \(u_e=d_e/D\). The two prices satisfy

$$
2^{P_\epsilon/D}
=
\frac{1}{2}\left(
\prod_{j=1}^{m}(1+a_j)+(-1)^\epsilon\prod_{j=1}^{m}(1-a_j)
\right),
\qquad
a_j=2^{u_{e_j}},
\quad \epsilon\in\{0,1\}.
$$

On a unit equilateral triangle with \(m=3\), both local dimensions equal \(9\), the common rate is \(4.5\), both variances equal \(3/4\), and the exact prices are approximately

$$
P_0=4.646296,\qquad P_1=4.696940 .
$$

For a fixed pair, the construction guarantees agreement only of moments of order below \(m\); it does not produce one finite pair matching all orders. The price gap can be made arbitrarily large at a fixed placement by taking larger \(m\), but it can be exponentially ill-conditioned in the parity construction. The distinction also appears in optimal fidelity exponents on both sides of the common rate: the even and odd states have different generating functions \(Z(t)=\sum_i p_i2^{tL_i}\) for every \(t\ne0\), so no finite collection of cut spectra and modular moments determines the exponent curve. This is a statement about cut spectra and modular moments, not operational indistinguishability under every entangled measurement.

### 4. Joint spectral laws of Haar random quantum states

Independently of any price hypothesis, consider three consecutive groups \(A,B,C\) of dimensions \(a,b,c\) with \(b\) fixed and \(a/c\to r\in(0,\infty)\). For a Haar random pure state, the state-weighted joint law of the two marginal spectra has compactly supported weak limits. After standardization, the degree-\(j\) Chebyshev modes of the two cuts have limiting correlation

$$
\lim_{n\to\infty}\operatorname{Corr}_{\nu}\!\left(U_i^s(a\rho_A),\,U_j^t(c\rho_C)\right)
=\mathbf 1_{\{i=j\}}\,b^{-j},
$$

where \(s=r/b\), \(t=1/(br)\), and different degrees are asymptotically orthogonal. Consequently the limiting modular covariance in bits squared is

$$
\frac{1}{(\ln 2)^2}\sum_{j\ge1} b^{-j}A_j(h_s)A_j(h_t),
\qquad
A_j(h)=\frac{h^j}{j}-\frac{h^{j+2}}{j+2},
\quad
h_s=\min(\sqrt s,1/\sqrt s).
$$

This is a covariance **within a single pure state** between two cuts, not the sample covariance of two entropies across trajectories. It implies that for any two centered square-integrable spectral probes the limiting absolute correlation is at most \(1/b\); linear probes attain the bound. The joint spectral law itself does not use (E), (C), or (M). The exact price statements that combine with it do use (E).

### 5. Modular covariance and Page-curve fluctuations

In the Page random-state model, take a Haar pure state of \(N\) qubits and transfer one qubit at a time from memory to bath, relabelling factors after one initial Haar scramble. Each trajectory uses one vector throughout. For cuts that leave one qubit between them, \(b=2\); at the midpoint \(k=N/2\) the covariance formula above gives

$$
\operatorname{Cov}\bigl(K_{k-1},K_k\bigr)
\longrightarrow 0.33360728\ \text{bits}^2 .
$$

At \(N=14\) (24 trajectories) the simulation gives \(0.33771\) with sample standard error \(0.00272\), while the entropy is \(6.27980\) against the Page mean \(6.27870\). For cuts at a fixed separation of \(d\) qubits, the limiting correlation of degree-\(j\) modes is \(2^{-dj}\), so the correlation falls off as \(2^{-d}\) for fixed offsets. These are numerical checks of the stated Haar-model formulas, not evidence for a separate gravitational phase transition.

In the distributed version, emitted qubits sit at positions \(1,\ldots,k\) and the remaining memory at \(k+1\). For continuous ensembles and under (E), the exact spectral price is almost surely

$$
P_k=\sum_{i=1}^{k} r_i^*,
\qquad
r_i^*=\min(i,N-i),
$$

and the second-order variance includes all cross-covariances between prefixes. At completion, the limiting total variance is \(5.453904\) bits\(^2\), compared with \(2.393626\) bits\(^2\) from diagonal capacity terms alone, a ratio of about \(2.2785\). At \(N=14\) the finite Haar simulation gives \(5.43014\) (sample standard error \(0.01792\)) and a diagonal-only value of \(2.38822\). The ratio depends on unit spacing, readout order, and the random-state ensemble.

### 6. Arithmetic tensor approximation

Fix an even radix \(a\ge2\). For a standard integer product target \(T=\bigoplus_i c_iY_i\) with full local flags, a common gathering point, and the arithmetic inputs (E) and (M), define the optimal squared relative residual

$$
E_n(B,q,b)=
\inf_{\substack{P(Z)\le B,\;Z\in a^{-b}\mathbb Z\\G\in a^{q}\mathbb Z}}
\frac{\|T^{\otimes n}-Z-G\|_F^2}{\|T\|_F^{2n}} ,
$$

where \(b\ge0\) and \(q\ge1\) are integer precision exponents. Under the stated gathering and product-target conditions, when both marginal variances are positive, the pair of random variables consisting of the price information \(J\) and the logarithm of the integer coefficient \(A\) has a bivariate normal limit. If \(B_n=n\mathbb E J+z\sqrt n\) and \(q_n=n\mathbb E A+s\sqrt n+O(1)\), then

$$
E_n(B_n,q_n,b)\longrightarrow
\Pr(U>z,\;W<s),
\qquad
(U,W)\sim\mathcal N\!\left(0,\operatorname{Cov}(J,A)\right).
$$

The estimate is quantitative: for the fixed-threshold arithmetic example, the convergence error is \(O((\log n)/\sqrt n)\), assuming the threshold rounding bounds of the theorem. The three-site phase I example retains its limit \(5/12\). The common gathering condition is restrictive: in the plane it forces at most three distinct sites, necessarily collinear. The arithmetic limit also depends on the chosen integral representation and basis; it is not a basis-independent physical noise model.

The phase I dense implementation originally used shape \((9,5,5)\) with the scalar at zero-based index \((8,4,0)\). Its \(B\) and \(C\) coordinates reuse spectator vectors from other branches, so this array is only a local image of the intended full direct sum; the compressed array is not a setting where the full local-flag converse can simply be applied. The original archive is preserved unchanged. The corrected construction has shape \((9,6,6)\) with the scalar at \((8,5,5)\); it gives the same residuals on all 20 rows, as recorded in `src/dense_fixed.py` and `data/dense_fixed.csv`. This corrects a test implementation and its interpretation; it does not establish optimality of the finite residual.

## Figures and numerical evidence

### Haar release trajectory (Figure 1)

![Entropy, price, capacity, and adjacent covariance in the Haar release model](figures/emission.png)

*Figure 1. One complex Gaussian vector per trajectory; capacity and covariance are in bits squared. Bars show twice the sample standard error. The adjacent pair is plotted at its midpoint. The simulation covers 248 trajectories and 2,608 cut records at \(N=8,10,12,14\), with 120, 80, 36, and 12 trajectories respectively. Source: [emission.svg](figures/emission.svg).*

### Distributed release and total dispersion (Figure 2)

![Distributed release price, cumulative dispersion, and infinite-size limits](figures/chain.png)

*Figure 2. Unit-gap distributed release, with separate deterministic streams for complex Gaussian and uniform-box entries. The two ensembles contain 352 trajectories and 20,496 distinct cut pairs. Dashed curves are the infinite-window limits. At \(N=14\), the Haar trajectories give \(P_N=49\), \(R_N=47.80024\), \(V_N=5.43014\), and diagonal sum \(2.38822\). Source: [chain.svg](figures/chain.svg).*

### Shipped data

| Files under `data/` | Contents |
|---|---|
| [haar_node.csv](data/haar_node.csv), [summary_node.csv](data/summary_node.csv) | Figure 1; all cuts \(k=0,\ldots,N\), LCG 20261218 with Box–Muller sampling. |
| [line.csv](data/line.csv), [line_summary.csv](data/line_summary.csv), [all_cov.csv](data/all_cov.csv) | Figure 2; SHAKE256 streams, all 20,496 within-run cut pairs. |
| [chain_limits.csv](data/chain_limits.csv), [smooth_limits.csv](data/smooth_limits.csv), [predictions.csv](data/predictions.csv) | Infinite-size series, one-copy rank fractions, and cross-cut predictions. |
| [sectors.csv](data/sectors.csv), [parity.csv](data/parity.csv), [wick.csv](data/wick.csv) | Three-copy permutation sectors, integer parity tests through 11 bits, and 324 rational comparisons of leading Gaussian contractions. |
| [phase1_rows.json](data/phase1_rows.json), [dense_fixed.csv](data/dense_fixed.csv), [verification.json](data/verification.json) | Phase I row counts, corrected full-label dense construction, and the 43-file phase I hash/certificate check. |

All entropy and log-rank quantities use bits at unit distance. `smooth90` is the log rank at squared fidelity \(0.9\); `cov_prev` pairs cut \(k\) with \(k-1\); `capacity` and covariance are in bits squared. Raw records store the deterministic observables; state amplitudes can be reconstructed from the recorded deterministic streams. Standard errors use the empirical sample variance divided by the number of trajectories and do not account for generator, eigensolver, or finite-size bias. Floating-point last digits may depend on the platform.

## Reproduce the results

The primary checks use only the Python 3.12 standard library; the full simulation workflow additionally uses Node.js, npm, and Tectonic. The reference environment used Python 3.12, Node.js 26.13.1, npm, and Tectonic 0.15.0. Keep the shipped `data/` directory in place; do not run Python with optimization flags that disable assertions.

### Fast verification (no network)

```sh
python src/release.py
python src/tests.py
```

`src/release.py` verifies the SHA256 manifest. `src/tests.py` runs the phase I check and rational certificate, verifies the 43 phase I file hashes, and runs `verify.py`, `rows.py`, `dense_fixed.py`, `sectors.py`, `limits.py`, and `wick.py`. It also checks the key regression counts and the \(N=14\) Haar values.

### Full rebuild

```sh
python src/release.py
npm ci --ignore-scripts --no-audit --no-fund
node src/haar.cjs
node src/line.cjs
python src/tests.py
node src/plot.cjs
tectonic paper/main.tex
node src/readpdf.mjs
```

Initial npm and TeX bundle installation may require network access. Node.js 26.13.1 was used for the shipped reference run. An installed Arial or compatible sans-serif font is recommended for SVG rasterization. `node src/plot.cjs` rebuilds the high-resolution PNG and SVG figures; rebuilt binaries may differ in metadata and floating-point last digits even when the regression values agree.

The Chinese report is editable HTML. On Windows, run `./docs/print.ps1` in PowerShell, or print [docs/report-zh.html](docs/report-zh.html) as A4 with zero margins, backgrounds enabled, and headers/footers off. Fonts and timestamps may change rendered bytes.

To create a fresh local archive from a trusted project directory, run `python src/release.py --build`. This rewrites the local manifest and writes `arithmetic-tensor-geometry-phase2.zip` one directory above the project. Keep unrelated files out of the project before packaging. The archive produced by that legacy helper uses a `phase2/` prefix; the v0.2.0 Release asset is a `git archive` of the repository root.

### Automated check

GitHub Actions runs the manifest check, the standard-library regression suite, and the deterministic Node.js simulations on every push and pull request; see [.github/workflows/reproduce.yml](.github/workflows/reproduce.yml). The workflow does not require the optional scientific Python stack and does not rewrite the shipped figures.

### Optional scientific Python comparison

The primary calculations do not depend on NumPy, SciPy, or matplotlib. For an alternate complex SVD sampler, install `phase1/requirements.txt` and run `python src/page.py`; it uses different sample sizes and a different seed and writes separate files. It was not used for the paper's tables. To regenerate the old phase I experiment, copy `phase1/` elsewhere first and run `src/experiment.py` there, since that script rewrites the original tables and figures. The independent row audit preserves the supplied bytes.

## Repository layout

| Path | Contents |
|---|---|
| [paper/](paper/) | English manuscript LaTeX sources and compiled PDF, including all phase II proofs. |
| [docs/](docs/) | Chinese report (HTML/PDF), internal review, literature and access ledger, print helper. |
| [data/](data/) | Raw CSV/JSON observables and verification records. |
| [figures/](figures/) | High-resolution PNG and SVG figures for phase II. |
| [src/](src/) | Deterministic Python and Node.js experiments, checks, and release helpers. |
| [phase1/](phase1/) | Complete v0.1 historical project: paper, proofs, Chinese report, data, code, source audit, and self-review. |
| [.github/workflows/](.github/workflows/) | Automated integrity and reproducibility checks. |

## Verification and data integrity

`SHA256SUMS` covers every distributed file except itself. The manifest is regenerated after the documentation and release-workflow changes in this version; after any further edit, run `python src/release.py` to check it. The phase I archive is preserved with its own `phase1/SHA256SUMS`; the phase II checks verify all 43 phase I entries.

The reference run on 18 December 2026 passed:

- the phase II manifest check and all Python regression checks;
- all 43 phase I hashes, with the 64-copy rational certificate bounds \(0.776510\) (lower) and \(0.872738\) (upper);
- 3,170 rows across ten phase I CSV tables, including all 1,024 dual bounds at the recorded thresholds and 335 exact multinomial counts through \(n=24{,}000\);
- 20 corrected dense cases in dimension \(9\times6\times6\);
- all 27 three-copy \(S_3\) sector assignments, with exact mass and purity tests;
- 324 exact rational moment comparisons;
- 2,608 Haar cut records and 20,496 distinct within-run cut pairs.

These checks establish agreement with the stated formulas and deterministic loops; they do not amount to independent peer review or a proof of every historical citation. Regenerating plots or PDFs may change binary metadata and floating-point last digits.

## Scope, assumptions, and limitations

### External inputs

- **(E) Ordinary Euclidean price axioms.** The line theorem, the parity price comparison, the exact distributed price, and parts of the arithmetic analysis use the ordinary compatible Euclidean systems of the OpenAI Math preprint *Euclidean geometry in the asymptotic spectrum of tensors* (November 24, 2026 edition). On every finite configuration, each system has a restriction-monotone price, additive on products, invariant under adjoining trivial legs, with \(H(D_I(d))=\Delta(I)\log d\) and the direct-sum rule \(2^{H(X\oplus Y)/D}=2^{H(X)/D}+2^{H(Y)/D}\). The pointwise supremum over systems is used where the paper says so. These systems are hypotheses here and are not reconstructed in this project.
- **(C) Correlation estimate.** The recursive flat-block and exponent converses use the correlation estimate stated in *Arithmetic tensor geometry* (December 11, 2026 edition), Theorems 5.8 and 8.3 in the working numbering. It is assumed, not proved here.
- **(M) Arithmetic two-error inequality.** The arithmetic limit uses the finite inequality of *Arithmetic tensor geometry*, Theorem 8.1, together with the modular-flat existence theorem. The application is conditional on those inputs and on the common gathering point specified in the paper.

The source ledger distinguishes retrieved manuscript text, versions, targeted extracts, and material not read in full. The external preprints are mutable working editions; no immutable commit or independent verification of all their proofs is claimed. No Lean development was compiled by this project.

### What is not claimed

- **No black-hole paradox resolution, no gravitational model, and no decoding task.** The Page calculation is a prescribed random-state ensemble. The project has no semiclassical field equations, horizon dynamics, energy conservation, continuum limit, island saddle, replica wormhole, or decoder. It does not model Hawking radiation as a physical process.
- **No price-to-protocol equivalence.** A spectral price is a constraint on the candidate vector. It is not a gate count, communication cost, postselection probability, or implementation of a physical network. Exact prices jump at rank changes, and the fixed-fidelity bounds concern independent copies, not a single-shot protocol.
- **No universal converse beyond the stated settings.** The line theorem assumes a line and fixed finite dimensions. The general planar case, crossing cuts in noncollinear configurations, arbitrary mixed states, a general CAT(0) spectral extension, and basis-independent arithmetic height bounds remain open. The recursive structured results require the stated full-flag and shared-index structure and hypothesis (C).
- **No replacement of the phase I archive.** The phase I project is preserved byte-for-byte with its original limitations, including its dependence on external inputs and its explicit correction of the dense-test interpretation described above.
- **No priority claim.** Prior work includes, among others, Yamasaki–Soeda–Murao for exact tree costs and edge bounds, Keyl–Werner for spectrum estimation, Christandl–Vrana–Zuiddam and Vrana for noncrossing projections, Page and Sen for the entropy benchmark, Kawabata et al. and Okuyama for capacity, Dartois–Lionni–Nechita for random marginal moments, Feng for fixed-modulus amplification, Hayashi and Datta–Leditzky for source-coding exponents, Bentkus for the normal approximation, and the OpenAI Math preprints for inputs (E), (C), and (M). See [docs/SOURCES.md](docs/SOURCES.md) and [phase1/docs/SOURCE_AUDIT.md](phase1/docs/SOURCE_AUDIT.md). Negative literature searches cannot establish priority.
- **No independent review.** The same AI assistant prepared the research and the internal audit. No outside referee, coauthor, university, laboratory, funder, or endorsement is represented.

## AI-assisted research disclosure

The human requester proposed the research direction, supplied the reference framework, and set the verification, disclosure, and publication requirements. An AI assistant searched public sources, developed the conditional arguments, generated the numerical code, ran the experiments, wrote and typeset the paper and Chinese report, and performed the internal review. The assistant did not obtain human validation. No named human author, legal organization, contributor name, or scholarly affiliation is asserted. The phase I archive records the same disclosure in [phase1/AI_DISCLOSURE.md](phase1/AI_DISCLOSURE.md); its citation file uses a descriptive project label rather than a person's name.

## Citation

There is no named human author and no DOI has been assigned. Cite by project title and version, for example:

```bibtex
@misc{atg-black-holes-v020,
  title        = {Arithmetic Tensor Geometry and Black Holes:
                  Second-order Tensor Prices on a Line},
  year         = {2026},
  howpublished = {GitHub repository},
  note         = {Version 0.2.0. Exploratory, AI-assisted, unrefereed
                  research; no named human authors or institutional
                  affiliation. No DOI.},
  url          = {https://github.com/0www01/Arithmetic-Tensor-Geometry-and-Black-Holes}
}
```

If your citation style requires an author field, use the descriptive project label "Arithmetic Tensor Geometry and Black Holes project (unnamed contributors)" and retain the note above; do not attribute the work to a named person or institution. The phase I citation metadata is retained in [phase1/CITATION.cff](phase1/CITATION.cff).

## License

No open-source license has been selected, and no license file is included. Nothing in this repository grants permission to reuse, redistribute, or create derivative works from the project's original text, proofs, code, data, or figures. The repository is publicly readable for scholarly inspection and verification. Any reuse requires permission from the relevant rights holders. Third-party works cited or linked remain subject to their own terms; no third-party manuscript is redistributed here.
