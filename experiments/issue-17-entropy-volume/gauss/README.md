# Hyperbolic volume per continued-fraction digit

**English** · [Česky](README.cs.md) · [Proof of existence](gauss-limit.md) · [Variance estimates](VARIANCE.md) · [Project overview](../../../README.md)

For almost every real number, the volume of the associated once-punctured torus bundle divided by the number of continued-fraction digits converges to the same constant $V_G$. The [original calculation](sensitivity.txt) gave $1.86385838$, close to $\pi^3/(24\ln 2)$. Changes in the classes and their weights shift the last digits by more than one estimated standard error in some comparisons. **The exact value remains open.** The proof of existence and the normalization are independent of this conjecture.

| Quantity | Source | Normalization | Result |
|:--|:--|:--|:--|
| $D_\ast(1/2)$ | Independent blocks of length 1 or 2 with equal probability | $2T/\sum_i a_i$ | The [interval calculation](../density/README.md) gives $1.85778317567$ after rounding. |
| $V_G$ | Dependent, unbounded digits under the Gauss measure | $T/k$ | Approximately $1.86386$ from numerical experiments. |

The [third working draft](../../../research/gauss-volume-review.pdf) explores a geometric explanation for the proposed value. See the [verification notes](../../../verification/issue-1/README.md) for the SnapPy correction and remaining review questions.

## From digits to geodesic length

Choose $x=[0;a_1,a_2,\ldots]$ from the Gauss density $1/((1+x)\ln 2)$ on $(0,1)$. For even $k$, write $T$ for the volume of the once-punctured torus bundle with monodromy $L^{a_1}R^{a_2}\cdots L^{a_{k-1}}R^{a_k}$ at curvature $-1$. The larger eigenvalue $\lambda$ of this matrix is the dilatation. The corresponding geodesic on the modular surface has length $\ell=2\log\lambda$. By [Lévy's theorem](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=70) and the [comparison with convergents](gauss-limit.md), for almost every $x$,

$$
\frac{\log\lambda}{k}\to\frac{\pi^2}{12\ln 2},
\qquad \frac{\ell}{k}\to\frac{\pi^2}{6\ln 2}.
$$

We conjecture $V_G=\pi^3/(24\ln 2)$. The length limit above then gives $T/\ell\to\pi/4$. For the two-bridge link $K$, increase the first and last digits by one each. Write $q'_k$ for the resulting denominator with leading zero. The [cut estimate and denominator bounds](gauss-limit.md) give

$$
\mathrm{vol}(S^3\setminus K)=2T+O(1),
\qquad
\frac{\log q'_k}{k}\to\frac{\pi^2}{12\ln 2}.
$$

Thus the same conjecture predicts $\mathrm{vol}(S^3\setminus K)\sim\pi\log q'_k$ for typical even prefixes. Sampling a uniform coprime numerator at fixed denominator requires a separate argument.

In the notation of [Research Note 27, §7](../../../research/27-block-order.md), the identity $T=6\pi\log\det_\Gamma M$ would give $\log\det_\Gamma M\sim(\log\lambda)/12=\ell/24$ under the conjecture. An early description interchanged $\ell$ and $\log\lambda$. Correcting the factor of two leaves the volume calculation unchanged.

## What the experiment measures

For a block of length $a$, the [solver](gauss_volume.c) uses one hinge layer and $a-1$ non-hinge layers. To handle long blocks it works with $t=\pi/2-v$ in place of $v$. Each Newton step solves a pentadiagonal system. The solver keeps the middle 20,000 blocks of each chain and adds 80 at each end. In `word` mode it evaluates a central period among 200 copies of the input word.

The generator uses $\Pr(a\ge j\mid y)=(1+y)/(j+y)$ and updates $y'=1/(a+y)$, starting with a Gauss-distributed state. It uses double precision and caps the digit at $10^9$ for the state update. The reference volume run truncates blocks to 1,000 layers.

The [three-digit weights](gauss_weights.py) come from the Gauss measures of continued-fraction cylinders. The program evaluates the infinite sum numerically. It groups digits at thresholds 8, 24 and 8, with the last class in each position containing all values at or above the threshold. For five- and seven-digit windows, a separate simulation estimates the conditional frequencies of the outer digits. If a finer class has no volume observations, the [estimator](gauss_estimate.py) uses the mean for the central triple and reports the total probability mass of the classes filled this way.

| Window length | Original estimate | Jackknife SE, 8 batches | Coarser check | Jackknife SE, 6 batches |
|--:|--:|--:|--:|--:|
| 3 | 1.86386301 | 1.2 × 10⁻⁵ | 1.86372188 | 4.78 × 10⁻⁵ |
| 5 | 1.86385788 | 3.3 × 10⁻⁶ | 1.86384055 | 1.94 × 10⁻⁵ |
| 7 | 1.86385838 | 6.5 × 10⁻⁷ | 1.86386380 | 1.21 × 10⁻⁵ |

The original run used 56 million blocks and 12 billion windows for the conditional frequencies. The check used the same solver with different seeds, thresholds of 4, 12 and 4, 1.8 million blocks and 300 million windows. In the seven-digit check, classes assigned the triple mean accounted for about 0.094% of the total weight. The three rows within each run share the same data.

The three-digit estimate in the smaller check is about 2.86 of its own jackknife standard errors below the proposed value. Seeds, sample size and thresholds changed together. Pooling the original 56 million blocks at thresholds 4, 12 and 4 gives 1.86385708 for the same window length. These runs cannot isolate the effect of the thresholds.

The jackknife omits one batch of volumes at a time and holds the estimated conditional frequencies fixed. Its standard errors exclude uncertainty in those frequencies, missing classes, truncation, finite boundaries and numerical solution. With common digits, caps of 64 and 250 reduced the original estimate by $6.1\cdot10^{-5}$ and $1.1\cdot10^{-6}$ respectively relative to a cap of 1,000. The error relative to the untruncated limit remains unknown.

## Independent check of the weights

A [deterministic calculation](gauss_measure.py) can replace the simulation of outer digits. Given a digit $a$, one step of the Gauss map sends a density $f$ to the unnormalized density

$$
(\mathcal L_a f)(y)=\frac{f(1/(a+y))}{(a+y)^2}.
$$

This follows by substituting $x=1/(a+y)$. For a tail class, sum over all branches starting at the threshold $A$. Starting with the Gauss density, apply seven such operators and integrate the resulting density on $[0,1]$. This gives the weight of each of the 221,184 classes.

At each step the program interpolates the density at Chebyshev nodes. For a monomial $x^j$, the tail sum is the Hurwitz zeta function $\zeta(j+2,A+y)$. Comparing 18 and 24 nodes gave a sum of absolute weight differences of $6.6\cdot10^{-14}$. For every seven-digit class without a tail, a direct calculation of the Gauss measure of the cylinder from its convergents gave an absolute discrepancy below $10^{-16}$. These comparisons check numerical stability.

The smaller sample separates the effect of weighting from the rule for missing classes. The rule “5, then 3” first tries the mean of the central five digits and uses the triple mean only if that class is also empty.

| Fallback for an empty seven-digit class | Simulated weights | Deterministic weights |
|:--|--:|--:|
| 3 | 1.86386380 | 1.86385982 |
| 5, then 3 | 1.86385551 | 1.86385160 |

All four estimates use the same 1.8 million blocks. Deterministic weights remove sampling error in the outer frequencies. The conditional volumes within each class still have sampling uncertainty.

## Sensitivity across all 56 million blocks

The 20 December 2026 rerun repeated all eight solver batches and the separate simulation of 12 billion windows. All three original estimates agreed to the eight decimal places shown. The next comparison holds the volumes fixed and changes how the weights and missing seven-digit classes are handled.

| Central thresholds | Fallback | Simulated weights | Deterministic weights | Conditional SE with deterministic weights |
|:--|:--|--:|--:|--:|
| 8, 24, 8 | 3 | 1.86385838 | 1.86385947 | 0.00000065 |
| 8, 24, 8 | 5, then 3 | 1.86385737 | 1.86385846 | 0.00000065 |
| 4, 12, 4 | Either | 1.86385127 | 1.86385239 | 0.00000211 |

In the original grouping, missing classes carry 0.02846% of the deterministic weight. Changing the fallback shifts the result by about $1.01\cdot10^{-6}$. Changing the weights alone shifts each of the first two estimates by about $1.09\cdot10^{-6}$ in the opposite direction.

The eight seven-digit rows in the [full output](sensitivity.txt) give six distinct estimates at the printed precision. The range is $1.86385947-1.86385127=8.20\cdot10^{-6}$, about **12.6 times** the baseline conditional jackknife error of $6.53\cdot10^{-7}$. Method choice dominates that error. The rows share data, so this ratio is a scale comparison only. The estimates agree with the conjecture to about six significant digits. The window length counts input digits.

The [full output](sensitivity.txt) also reports three- and five-digit windows. Here `--coarse` pools classes from the large run, whose seeds differ from the separate small check.

## Reproduction

Run these commands in this directory with GCC, Python 3, NumPy and mpmath. Use a clean copy of the directory for each sample. The estimator reads all files matching `w*_*.bin` and `d*.big`. The solver rounds the block count up to a multiple of 20,000.

```sh
gcc -O3 -march=native -o gv gauss_volume.c -lm
./gv word 3 1
./gv word 3 1 1 1 4 1 14 3 30 3 2 5 19 2
python3 gauss_weights.py
```

The expected volumes are 2.989120282929 and 29.741450941259. For the smaller check, continue with the following commands.

```sh
./gv digits 3e8 231 d231.big
./gv 300000 1000 232 w232 6
python3 gauss_estimate.py --coarse
python3 gauss_estimate.py --coarse --quadrature
```

For the original run, start from a clean copy and repeat the build and triple-weight calculation. Each pair of runs can execute in parallel.

```sh
./gv 7000000 1000 31 w31 4
./gv 7000000 1000 32 w32 4
./gv digits 6e9 41 d41.big
./gv digits 6e9 42 d42.big
python3 gauss_estimate.py
python3 gauss_estimate.py --quadrature
python3 gauss_estimate.py --coarse
python3 gauss_estimate.py --coarse --quadrature
```

When using only `--quadrature`, skip the two `./gv digits` runs. The volume batches and basic triple weights are still required. Keep `w31_*.bin` and `w32_*.bin` for the [variance experiment](VARIANCE.md).

## Additional checks

The [SnapPy comparison](snappy_check.py) requires the topology packages SnapPy and Spherogram. For the original bundle samples, words had lengths 4 through 16 and digits capped at 30. Discrepancies were of order $10^{-13}$ to $10^{-12}$. The link comparison capped digits at 60 and retained solutions with negatively oriented tetrahedra in the summary. This is a numerical cross-check with no interval guarantee.

```sh
python3 snappy_check.py bundle 1 3
python3 snappy_check.py link 3 20 150
python3 snappy_check.py link 3 40 80
./gv var 12000000 1000 51
```

With the tangle closure corrected on 21 December 2026, the mean differences $\mathrm{vol}-2T$ are −3.893 at $k=20$ and −4.038 at $k=40$. The earlier values −9.060 and −9.050 came from the numerator closure of the tangle $p/q'$, which has determinant $p$ and omits the first digit. See the [verification note](../../../verification/issue-1/README.md). The [geometric bound](gauss-limit.md) controls the absolute difference uniformly in length. Its distribution may still vary with $k$.

The `var` mode reports the window length and count, two means, two variances and a covariance. It divides the statistics of the sums by the window length. The two quantities are the volume at the chosen cap and $\sum_i -2\log y_i$, which differs from the geodesic length $\ell$ of the generated word by a bounded endpoint term. The first two runs, totaling 24 million blocks, suggested a variance per digit near 0.775. The [later covariance study](VARIANCE.md) refines this rough estimate.

Two open tasks are to bound the truncation error relative to the infinite model and to evaluate $V_G$ by an independent method. The numerical agreement alone cannot explain its origin or determine its accuracy.
