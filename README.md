# Hyperbolic Volume, Continued Fractions and the Gauss Measure

**English** · [Česky](README.cs.md)

How much hyperbolic volume does a typical continued-fraction digit contribute? For a once-punctured torus bundle, the estimated answer is **1.86386 per digit**. The proposed exact value $\pi^3/(24\ln 2)$ would give a simple asymptotic formula for a related family of two-bridge links.

[Gauss digit experiment](experiments/issue-17-entropy-volume/gauss/README.md) · [Proof of existence](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) · [Variance estimates](experiments/issue-17-entropy-volume/gauss/VARIANCE.md) · [Research Note 27](research/27-block-order.md)

## Main results

For an even number $k$ of positive digits, let $T_k$ be the volume of the once-punctured torus bundle with monodromy $L^{a_1}R^{a_2}\cdots R^{a_k}$ at sectional curvature $-1$. The sampling rule determines which quantity the experiment measures.

| Sampling rule | Quantity | What the analysis establishes |
|:--|:--|:--|
| Continued-fraction digits of a real number sampled from the Gauss measure | Bundle volume per digit, $T_k/k$ | The [cutting argument](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) gives an almost sure limit $V_G$. Its exact value is open. |
| Independent digits, each equally likely to be 1 or 2 | Limiting volume per crossing, computed from $2T_k/\sum_i a_i$ | The [integer certificate](experiments/issue-17-entropy-volume/density/README.md) gives $D_\ast(1/2)=1.85778317567$ rounded to 11 decimal places. |

[Block Order and Hyperbolic Volume](research/27-block-order.md) studies the second model. It gives sharp bounds on the loss per switch and locates the minimum density as the probability of a 2 varies. Read the [English PDF](research/block-order-en.pdf) or the [Czech PDF](research/block-order-cs.pdf).

## Mathematical conjectures

For the Gauss model, form the two-bridge link $K_k$ by increasing the first and last digits by one. Write $q'_k$ for the denominator of the modified continued fraction with leading zero. The [normalization argument](experiments/issue-17-entropy-volume/gauss/gauss-limit.md) makes these two conjectures equivalent for prefixes of almost every real number.

$$
V_G=\frac{\pi^3}{24\ln 2}
\quad\Longleftrightarrow\quad
\operatorname{vol}(S^3\setminus K_k)\sim\pi\ln q'_k.
$$

Both statements remain open. Drawing a numerator uniformly at a fixed denominator gives a different sampling rule.

## Numerical evidence

The [sensitivity analysis](experiments/issue-17-entropy-volume/gauss/sensitivity.txt) uses 56 million blocks. The original seven-digit estimate was 1.86385838. Changing the weights or the treatment of sparse classes shifts the last digits. The observed agreement with the conjecture does not establish equality.

The [variance study](experiments/issue-17-entropy-volume/gauss/VARIANCE.md) estimates $\operatorname{Var}(T_k)/k$ at $0.7595\pm0.0002$ for large fixed $k$. The uncertainty comes from comparing runs. The study treats the residual $2T_k-\pi\ln q_k$ separately and leaves the fixed-denominator question open.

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

For code and data, cite *The Universe Knowing Itself contributors, Hyperbolic Volume, Continued Fractions and the Gauss Measure* (2026). Include the file path and [commit](https://github.com/Softici-cz/hyperbolic-volume/commits/main/) you used. This repository contains AI-assisted research. The preprint and numerical studies are working documents.

[Citation metadata](CITATION.cff) · [Research Note 27](research/27-block-order.md) · [Independent checks](verification/issue-17/README.md) · [Data and checksums](experiments/issue-17-entropy-volume/README.md#file-checksums) · [CC BY-SA 4.0](LICENSE)
