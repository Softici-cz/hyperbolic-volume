# Hyperbolic Volume, Continued Fractions and the Gauss Measure

**English** · [Česky](README.cs.md)

**Miroslav Koci** · Softici s.r.o. · [Original code and data on Zenodo](https://doi.org/10.5281/zenodo.25468225)

How much hyperbolic volume does a typical continued-fraction digit contribute? For a once-punctured torus bundle, the estimated answer is **1.86386 per digit**. The proposed exact value $\pi^3/(24\ln 2)$ would give a simple asymptotic formula for a related family of two-bridge links.

[Gauss digit experiment](experiments/issue-17-entropy-volume/gauss/README.md) · [Proof of existence](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) · [Variance estimates](experiments/issue-17-entropy-volume/gauss/VARIANCE.md) · [Research Note 27](research/27-block-order.md)

## Hyperbolic volume along typical continued fractions

[Draft 3 (PDF)](research/gauss-volume-review.pdf) · [LaTeX](research/gauss-volume-review.tex) · [Numerical checks](verification/issue-1/README.md) · [Discussion in issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1)

The draft asks why averaging over directions on the modular surface might give a bundle volume of $\pi/4$ per unit of geodesic length. **The exact value remains conjectural.** A [two-page calculation (PDF)](research/hessian-normalization.pdf) compares the Hessian on a Bers slice in three conventions. The comparison still needs independent verification. See the [LaTeX source](research/hessian-normalization.tex) and [issue #3](https://github.com/Softici-cz/hyperbolic-volume/issues/3).

## Main results

For an even number $k$ of positive digits, let $T_k$ be the volume of the once-punctured torus bundle with monodromy $L^{a_1}R^{a_2}\cdots R^{a_k}$ at sectional curvature $-1$. The sampling rule determines which quantity the experiment measures.

| Sampling rule | Quantity | What the analysis establishes |
|:--|:--|:--|
| Continued-fraction digits of a real number sampled from the Gauss measure | Bundle volume per digit, $T_k/k$ | The [cutting argument](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) gives an almost sure limit $V_G$. Its exact value is open. |
| Independent digits, each equally likely to be 1 or 2 | Limiting volume per crossing, computed from $2T_k/\sum_i a_i$ | The [integer certificate](experiments/issue-17-entropy-volume/density/README.md) gives $D_\ast(1/2)=1.85778317567$ rounded to 11 decimal places. |

[Block Order and Hyperbolic Volume](research/27-block-order.md) studies the second model. It gives sharp bounds on the loss per switch and locates the minimum density as the probability of a 2 varies. Read the [English PDF](research/block-order-en.pdf) or the [Czech PDF](research/block-order-cs.pdf).

## One conjecture and its consequences

The conjecture concerns the mean bundle volume per digit under Gauss measure.

$$
V_G = \frac{\pi^3}{24\ln 2}.
$$

Take even prefixes of almost every real number. Let $\ell_k$ be the geodesic length. Increase the first and last digits by one to form the two-bridge link $K_k$, and write $q'_k$ for the denominator of the modified continued fraction with leading zero.

Lévy’s theorem and the [denominator bounds](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) give $\ln q'_k/k\to L_0$ and $\ell_k/k\to 2L_0$, where $L_0=\pi^2/(12\ln 2)$. The link also requires the geometric estimate $\mathrm{vol}(S^3\setminus K_k)=2T_k+O(1)$. The conjecture would therefore give both limits

$$
\frac{T_k}{\ell_k}\to\frac{\pi}{4},
\qquad
\frac{\mathrm{vol}(S^3\setminus K_k)}{\ln q'_k}\to\pi.
$$

If the conjecture holds, the ratio to [Burton’s upper bound](https://arxiv.org/abs/1704.02344) of $2\pi\ln\det K_k$ tends to one half, since $\det K_k=q'_k$. Drawing a coprime numerator uniformly at a fixed denominator gives a different sampling rule, treated separately in §7 of the draft.

## Numerical evidence

The [56-million-block analysis](experiments/issue-17-entropy-volume/gauss/sensitivity.txt) estimates $V_G$ at 1.86385838 with the original seven-digit windows. Changing the grouping, weights and treatment of missing classes gives estimates from 1.86385127 to 1.86385947. The span is **12.6 times the baseline jackknife standard error** with the weights held fixed. Method choice dominates this error estimate. The rows share data and agree with the conjecture to about six significant digits. Their range has no confidence level.

The [variance study](experiments/issue-17-entropy-volume/gauss/VARIANCE.md) measures the bundle volume $T_k$ at a fixed even digit count $k$. For large $k$, the estimated variance per digit is

$$
\frac{\mathrm{Var}(T_k)}{k} \approx 0.7595 \pm 0.0002.
$$

The uncertainty reflects differences between runs. The study treats the residual $2T_k-\pi\ln q_k$ separately. The variance at a fixed denominator $q$ remains an open question.

**Correction to the link experiment.** For the fraction $p/q'$, the numerator closure must use the tangle $q'/p$. The [corrected SnapPy runs](verification/issue-1/README.md#correction-to-the-snappy-link-check) give mean differences $\mathrm{vol}-2T$ of −3.893 at 20 digits and −4.038 at 40 digits. This changes the link comparison only. The estimates for bundle volume and its variance use a separate solver.

## Reproducibility

From the repository root, run two short checks with Python 3.12, GNU Make and GCC on 64-bit Linux.

```sh
make -C experiments/issue-17-entropy-volume/density quick
python3 verification/issue-17/quick_check.py
```

These check the archived bounds and an independent implementation on small examples. To reproduce the larger computations, see the [Gauss solver and sampling commands](experiments/issue-17-entropy-volume/gauss/README.md#reproduction), [variance calculations](experiments/issue-17-entropy-volume/gauss/VARIANCE.md#reproduction), [full integer computation](experiments/issue-17-entropy-volume/density/README.md#full-integer-computation) and [independent checks](verification/issue-17/README.md).

The [experiment archive](experiments/issue-17-entropy-volume/README.md) contains the earlier studies on entropy and correlations, the data packages and their checksums.

## References and citation

For the geometric construction, see [Guéritaud with an appendix by Futer](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf). [Research Note 27](research/27-block-order.md) gives the bibliography and the citation for the preprint.

For the current draft, cite Miroslav Koci, *Hyperbolic volume along typical continued fractions*, draft 3 (2026), with the Git revision used. [Draft 2 and the SnapPy correction](https://github.com/Softici-cz/hyperbolic-volume/tree/24072d0022d057424e3725c50d77fec01c74e78b) remain available for comparison.

For the original code and data, please cite Miroslav Koci (2026), *Hyperbolic Volume, Continued Fractions and the Gauss Measure*, Softici s.r.o., Zenodo, [doi:10.5281/zenodo.25468225](https://doi.org/10.5281/zenodo.25468225). Include the version and file path used. This repository contains AI-assisted research. The preprint and numerical studies are working documents.

[Citation metadata](CITATION.cff) · [Research Note 27](research/27-block-order.md) · [Independent checks](verification/issue-17/README.md) · [Data and checksums](experiments/issue-17-entropy-volume/README.md#file-checksums)

## Licensing

- Source code, scripts and build files use the [MIT License](LICENSE). Copyright © 2026 Softici s.r.o.
- The articles, documentation, figures and data in this edition use [CC BY 4.0](docs/CC-BY-4.0.txt). When sharing these materials, credit the author, link to the [license](https://creativecommons.org/licenses/by/4.0/) and indicate any changes.

The same terms apply by file type inside the ZIP archives. Third-party material retains its own terms. The [previous edition](https://github.com/Softici-cz/hyperbolic-volume/tree/9c198ce60f2469304b187304dd57bcf759027b6a) remains available under its original terms.
