# Independent checks of volume per crossing for random blocks of lengths 1 and 2

**English** · [Česky](README.cs.md) · [Quick checks](USAGE.md) · [Research Note 27](../../research/27-block-order.md) · [Experiments](../../experiments/issue-17-entropy-volume/README.md) · [Project overview](../../README.md)

## Result as of 20 December 2026

**For independent, equally likely blocks of lengths 1 and 2, the certificate determines 11 decimal places of $D_\ast(1/2)$ after rounding.** The original check on 19 December used an independent implementation for finite periods and rational calculations on archived sums. A subsequent run of the [full certificate](../../experiments/issue-17-entropy-volume/density/README.md#full-integer-computation) with `make full` processed all 268,435,456 windows and reproduced `bounds.txt` byte for byte. Running `python3 check_curve.py 0.5` in the density directory gives

$$
1.857783175667707 \le D_\ast(1/2) \le 1.857783175673383.
$$

The same calculation locates the minimizing probability of a 2 in $[0.89016870497,0.89016870504]$ and the minimum in $[1.8301357899118,1.8301357899121]$. The review also repeated the test of 4,096 short words. Extra digits in the extrapolations below allow comparisons between methods.

[Gauss digits](../../experiments/issue-17-entropy-volume/gauss/README.md) are dependent and unbounded. Their limit $V_G$ measures volume per digit. The conjectured value $\pi^3/(24\ln 2)$ for $V_G$ exceeds the upper bound for $D_\ast(1/2)$ by more than 0.00607522.

## Files

| File | Purpose |
|:--|:--|
| [gf.c](gf.c) | Independently maximizes the sum of Lobachevsky functions with $w_i\in(0,\pi)$ using dense Newton steps, Cholesky factorization and `long double`. Implements cyclic chains for bundles and open chains for two-bridge links using Guéritaud's Table 1 and Futer's Appendix A. Modes include `words`, `wdump`, `cyc k`, `open k` and `parity k eta`. |
| [snappy_check.py](snappy_check.py) · [output](snappy_check.txt) | Checks 35 words of lengths 2–30. Compares $T$ with `b++L..R..` (maximum discrepancy $4\times10^{-14}$), $2T$ with the complement of the closed three-braid **and its axis** (four-braid $\beta\sigma_3\sigma_2\sigma_1\sigma_1\sigma_2\sigma_3$), the closure volume with $2T$, and $2P$ with the two-bridge link volume. |
| [snappy_ratio.py](snappy_ratio.py) · [output](snappy_ratio.txt) | Computes ratios of sums using SnapPy alone for $k=8,10,12$. |
| `cyc_k.txt` | Sums $T$ over all $2^k$ words by the number of twos for even $k$ from 2 through 20, and reports the extrema in Theorem 1. |
| `open_k.txt` | Sums $P$ over all $2^k$ words for even $k$ from 2 through 18. |
| [extrap.py](extrap.py) · [output](extrap.txt) | Ratios of sums, Wynn's epsilon algorithm, open-chain differences, $p_0$ and $p_1$. |
| [localbound.c](localbound.c) · [radius 7](lb_7.txt) · [radius 8](lb_8.txt) | Independent a posteriori bounds using the cyclic optimum on a context of $2h+1$ blocks, windows of $2h+5$ blocks and $F(w)\le T\le F(w)+3\lVert\nabla_w F\rVert^2$. |
| [structure_check.py](structure_check.py) · [output](structure_check.txt) | Hessian spectrum, decay of boundary effects, a posteriori inequality and $T-P$. |
| [parity.txt](parity.txt) | Parity sources $(U,V,\eta UV)$ for $k=6,12,18$. |
| [defect.py](defect.py) · [output](defect.txt) | Perturbative estimates of $D_\ast'(1)$ and $D_\ast'(0)$ from isolated defects, and numerical checks of convexity. |
| [det_density.py](det_density.py) · [output](det_density.txt) | Determinant density for the same source via a Lyapunov exponent. |
| [run.sh](run.sh) | Runs the suite in roughly 10 minutes of CPU time on one core. See the [usage guide](USAGE.md) before regenerating outputs. |

## Results

### 1. Finite periods

| $k$ | Earlier estimate | Independent solver `gf.c` | SnapPy |
|--:|--:|--:|--:|
| 8 | 1.857753851734 | 1.857753851734130 | 1.857753851734 |
| 10 | — | 1.857779710465763 | 1.857779710466 |
| 12 | 1.857782766123 | 1.857782766122548 | 1.857782766123 |
| 16 | 1.857783169948 | 1.857783169948043 | — |
| 20 | 1.857783175589 | 1.857783175589032 | — |

The reference values are $T(11)=2v_3\approx2.029883212819$ for the figure-eight knot complement, $T(22)=4G$ with $G$ Catalan's constant, and $T(1122)/3\approx1.875126083189$. They agree with SnapPy and the [short-word results](../../experiments/issue-17-entropy-volume/density/small.txt).

### 2. Normalization

- In all 35 SnapPy examples the volume of the complement of the braid closure together with its axis agreed with $2T$ to $10^{-13}$. The once-punctured torus and four-punctured sphere cover the orbifold $S^2(2,2,2,\infty)$ with degrees 2 and 4 respectively, with $\sigma_1\mapsto L$ and $\sigma_2^{-1}\mapsto R$.
- For closure volume $V$ and $k=4$ through 30, $k(2T-V)$ lay in $[18,29]$. The observed loss was about $25/k$, consistent with the $O(1/k)$ bound of Futer, Kalfagianni and Purcell.
- The volume of the two-bridge link $[a_1+1,\ldots,a_k+1]$ agreed with $2P$ to $10^{-13}$. The alternating diagram has $s+2$ crossings, where $s=\sum_i a_i$. Over 244 words, $T-P$ ranged from 1.16 to 1.98, well below the bound $13v_3\approx13.19$.
- Spherogram confirms that the braid closures have alternating diagrams. For reduced alternating diagrams, the crossing number is $c=s$ by Tait's conjecture on minimality. At $k=2$ the diagram can fail to be reduced, as in the unknot $\sigma_1\sigma_2^{-1}$. This exception has no effect on the limit.
- For finite links the convergence of $V/c$ is slow. For two-bridge links at $k=18$ the ratio is about 1.627, with $V\approx D_\ast c-6.7$. For braid closures the observed ratio is approximately $D_\ast-17/k^2$.

### 3. The limit

For periodic words, Wynn's epsilon algorithm gives **1.857783175668947**. The result agrees for 3, 5 and 7 terms and for upper cutoffs of 18 and 20. Applied to the two-bridge open-chain differences $(2/3)(\mathbb E P_{k+2}-\mathbb E P_k)$ it gives **1.85778317566896**.

The independent enclosure used `long double` floating-point arithmetic. The observed minimum of $\sin x\sin y$ was $0.3639>1/3$. These bounds lack interval certification.

| $h$ | Windows | Lower bound | Upper bound | Width |
|--:|--:|--:|--:|--:|
| 7 | $2^{19}$ | 1.857783139281 | 1.857783513419 | $3.7\times10^{-7}$ |
| 8 | $2^{21}$ | 1.857783170585 | 1.857783222251 | $5.2\times10^{-8}$ |

The shared CPU time limit interrupted the $h=9$ run. The table excludes that run. Both the original interval $(1.857783175667,1.857783175674)$ and the earlier interval $(1.8577831752140,1.8577831784660)$ contain the extrapolated value and lie inside the independent enclosure.

A hand check of $F(w)\le T\le F(w)+\tfrac34\lVert g\rVert^2$ used $\det A=1$, the minimum of the quadratic form at fixed $dx+dy$, concavity of sine and $`\int_0^1(1-t)^3\,dt=1/4`$. The numerical test found no violation in 225 cases.

Superadditivity of $P$ with $w=\pi$ at the cut, Kingman's theorem and the bounded difference $T-P$ give the almost sure limit. A uniform local approximation gives an alternative approach. At the optimum the observed spectrum of $-\nabla^2 F$ in $v$ coordinates was in $[2.03,20.7]\subset[1,49]$. The effect of one changed block decayed by a factor of about 0.35 per block.

### 4. The density curve, Theorem 1 and parity sources

- Independent sums with Wynn acceleration give $p_0=0.890168705003$, $D_\ast(p_0)=1.8301357899119$ and $p_1=0.784353402952$, in agreement with the preprint.
- On a grid over $p\in[0.02,0.98]$ the estimated second derivative was $D_\ast''\ge0.283$. This check did not cover analyticity or the proof of convexity in §5.
- Exhaustive enumeration of even lengths $k\le20$ gave a minimum of $(n_1A+n_2B-T)/S$ of 0.034183669980781 exactly on repetitions of `1122` when $4$ divides $k$, and a maximum of 0.090064005657516 on repetitions of `12`. The [short certificate](../../experiments/issue-17-entropy-volume/density/short.py) completed in 20 and 13 rounds. The review did not audit it line by line.
- At $k=18$ the parity sources gave 1.859730781 for $\eta=+1$ and 1.855842997 for $\eta=-1$. The [entropy study](../../experiments/issue-17-entropy-volume/entropy-and-volume.pdf) reported 1.859731 and 1.855843 respectively.

### 5. Further calculations

**Why the minimum is interior.** A single 1 in an otherwise all-two word costs $\delta_1=0.13111049525$, about 0.0656 per switch. Perturbation gives $D_\ast'(1)=\delta_1-(v_3-G)\approx+0.0321344830$, compared with the numerical derivative 0.032134483018. A positive derivative at 1 together with $D_\ast(0)>D_\ast(1)$ implies an interior minimum. The analogous calculation gives $\delta_2=0.1119656$ and $D_\ast'(0)\approx-0.619835$.

**Determinant density.** For the same source the estimated Lyapunov exponent is $\gamma=0.6730111160$, giving $2\pi\gamma/1.5\approx2.8191024$. The limiting ratio of the volume density to the determinant density is estimated at 0.658998, below 1 as expected from Burton's theorem for two-bridge links.

## Scope of the checks

Two extrapolations in Note 27 agree to 26 decimal places. That level of precision is unproved. The independent computation of finite periods has about 15–16 digits of precision. Repeating the integer calculation alone cannot verify all analytical estimates in §§5–7 or the connections with torsion and entropy.

## Original environment on 19 December

Python 3.13.18, SnapPy 3.3.2, Spherogram 2.4.1, mpmath, NumPy and GCC 13.3.0 with `-O3 -march=native` and x86-64 `long double`.
