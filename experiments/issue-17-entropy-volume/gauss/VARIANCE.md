# Volume variance constants for Gauss digits

**English** · [Česky](VARIANCE.cs.md) · [Experiment](README.md) · [Project overview](../../../README.md)

21 December 2026 · AI-assisted numerical estimates (Claude), awaiting independent verification

This study refines the preliminary estimate $\sigma_T^2\approx0.775\pm0.01$ from the [window calculation](README.md#additional-checks). The number of digits $k$ is fixed in each experiment.

## Results

Let $T_k=T(a_1,\ldots,a_k)$ denote the bundle volume for the first $k$ continued-fraction digits sampled under the Gauss measure. Write $q_k$ for the denominator of the corresponding convergent and $L_0=\pi^2/(12\ln 2)$ for the mean logarithmic growth of the denominator per digit. The reported estimates for the proposed limits are

$$
\sigma_V^2=\lim_{k\to\infty}\frac{\mathrm{Var}(T_k)}{k}
\approx 0.7595\pm0.0002
$$

and

$$
\lim_{k\to\infty}
\frac{\mathrm{Var}(2T_k-\pi\ln q_k)}{kL_0}
\approx 2.7549\pm0.0004.
$$

The residual variance per digit, before dividing by $L_0$, is estimated at $3.2689\pm0.0004$. The uncertainties describe variation between runs. They do not bound systematic error.

**Fixed denominators.** The proposed [mean-volume identity](gauss-limit.md) would give the residual $2T_k-\pi\ln q_k$ zero asymptotic drift. The difference between the associated two-bridge link volume and $2T_k$ is bounded. These observations motivate the prediction $\mathrm{Var}(\mathrm{vol})/\ln q\to2.7549$ for links sampled at fixed $q$. Transferring the variance requires a renewal argument that has yet to be verified for this model.

No closed form is known here. Four or five significant digits give little basis for a search. Hensley's constant for the Euclidean algorithm is an analogous variance constant.

## Method

Write the volume contribution $f_i$ of a block as a table lookup $g_i=g(a_{i-3},\ldots,a_{i+3})$ plus a remainder $r_i=f_i-g_i$. The table uses class means from [gauss_volume.c](gauss_volume.c). The [table builder](gauss_variance.py) uses a seven-digit class when it has at least three observations. Otherwise it falls back to the central five-digit class, or to the central triple if necessary. Constant centering shifts leave the covariances unchanged.

With $\gamma_{uv}(n)=\mathrm{Cov}(u_i,v_{i+n})$, the long-run variance is estimated by truncating the covariance sums

$$
\sigma^2=\sum_n\gamma_{gg}(n)+2\sum_n\gamma_{gr}(n)+\sum_n\gamma_{rr}(n).
$$

- The digit-only simulation estimates $\gamma_{gg}$ from $1.8\times10^{10}$ digits across two runs.
- Two runs of the volume solver estimate $\gamma_{gr}$ and $\gamma_{rr}$ from $2.4\times10^7$ blocks in total.
- For the residual, replace $g_i$ by $h_i=2g_i-\pi(\ell_i-\bar\ell)$ and $r_i$ by $2r_i$. Here $\ell_i=\ln q_i-\ln q_{i-1}$ denotes the logarithmic increment and $\bar\ell=L_0$.

| Contribution | Bundle variance per digit | Residual variance per digit |
|:--|--:|--:|
| Table | 0.76207 and 0.76231 | 3.24892 and 3.24944 |
| Cross terms | −0.00272 and −0.00273 | 0.01904 and 0.01911 |
| Remainder | 0.00011 | 0.00045 |
| **Total at lag cutoff 12** | **0.75958** | **3.26871** |

Varying the cutoff from 8 to 20 changes the sum by less than $3\times10^{-4}$. The error estimate uses the difference between two independent runs.

The first residual autocovariances are 4.1654, −0.7537, 0.3887, −0.1259, 0.0433, −0.0136, 0.0041 and −0.0012. The ratio of consecutive terms approaches −0.31, consistent with the second eigenvalue of the Gauss–Kuzmin operator (Wirsing's constant has magnitude about 0.3037).

Direct estimates using only the blocks from the volume solver give 3.278 and 3.264 per digit. These agree at the lower precision of that method.

## Reproduction

The original run took about 25 minutes on two cores after preparing the input files. Use the `w31_*.bin` and `w32_*.bin` batches from the [original experiment](README.md#reproduction). Keep other `w*_*.bin` files out of the working directory. Compile [gauss_variance.c](gauss_variance.c) alongside `gauss_volume.c`, then use [gauss_variance.py](gauss_variance.py) to build the table and combine the runs.

```sh
gcc -O3 -march=native -o gvar gauss_variance.c -lm
python3 gauss_variance.py table
./gvar rcov 12000000 1000 61 g7.bin > rc61.txt &  ./gvar rcov 12000000 1000 62 g7.bin > rc62.txt & wait
./gvar gcov 9e9 71 g7.bin > gc71.txt &  ./gvar gcov 9e9 72 g7.bin > gc72.txt & wait
python3 gauss_variance.py sum gc71.txt gc72.txt -- rc61.txt rc62.txt
./gvar scov 12000000 1000 81 g7.bin > sc81.txt &  ./gvar scov 12000000 1000 82 g7.bin > sc82.txt & wait
./gvar hcov 9e9 91 g7.bin > hc91.txt &  ./gvar hcov 9e9 92 g7.bin > hc92.txt & wait
python3 gauss_variance.py sum hc91.txt hc92.txt -- sc81.txt sc82.txt
```

The first `sum` command reports the bundle variance. The second reports the residual variance. Each prints estimates per digit and per unit of $\ln q$ for cutoffs 8, 12, 16 and 20.

## Open questions

1. Can a deterministic calculation with the transfer operator resolve ten or more digits?
2. Does the proposed transfer to fixed $q$ agree with direct computations on two-bridge links in SnapPy?
3. Check the proposed joint central limit theorem at fixed digit count in the [working draft, §§8–9](../../../research/gauss-volume-review.pdf). The transfer to a fixed denominator remains open.
