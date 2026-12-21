# Entropy, correlations and hyperbolic volume

**English** · [Česky](README.cs.md) · [Project overview](../../README.md)

## Results and scope

[Research Note 27](../../research/27-block-order.md) · [Reproduction guide](density/README.md) · [Independent implementation](../../verification/issue-17/README.md)

For independent, equally likely blocks of lengths 1 and 2, the integer certificate gives $D_\ast(1/2)=1.85778317567$ per crossing after rounding. Digits beyond this precision in extrapolation tables are estimates. Local block order affects the density even at fixed composition and switch count.

The [Gauss digit experiment](gauss/README.md) uses a different source and measures volume per digit. The [existence proof](gauss/gauss-limit.md) gives a limit $V_G$. The equality $V_G=\pi^3/(24\ln 2)$ remains conjectural. The certified interval rules out that value for $D_\ast(1/2)$. The [variance calculations](gauss/VARIANCE.md) also use Gauss digits.

## Earlier studies

| Study | English | Czech | Data and code |
|:--|:--|:--|:--|
| Minimum detectable order of correlation | [Read the note](minimum-correlation-order.md) | [Markdown](Minimalni-rad-korelace.md) | [ZIP](Minimalni-rad-korelace-data.zip) |
| Entropy, correlations and hyperbolic volume | [PDF](entropy-and-volume.pdf) | [PDF](Entropie-a-objem.pdf) | [ZIP](Entropie-a-objem-data.zip) |

The studies report the experiments of 18 December 2026. A later review reran the summary calculations and checked the bounds against the tables. It did not rebuild every triangulation or recalculate every interval from the input words. The archives have updated links, translations and checksums. The numerical data and algorithms are unchanged.

Each ZIP contains a study and a reproduction guide in both English and Czech. Use a disposable copy for each run, since the scripts overwrite CSV files. The reference environment was Linux with Python 3.12.16. Keep Python assertions enabled. Check the archive digests at the [end of this page](#file-checksums) before extracting the files.

### Minimum detectable order of correlation

The [note](minimum-correlation-order.md) defines sensitivity, reports results for six families and derives preliminary bounds for the limiting response of two-bridge links and closed three-braids. From inside the extracted `Minimalni-rad-korelace/` directory, run

```sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python spectrum.py
python check.py
python validate.py
```

These three Python scripts need only NumPy when using the supplied `torus.csv`. They regenerate the spectral summaries, compare them with periodic volumes, and check the degree-two and degree-three projections and the deduction of the bounds from integer sums.

<details>
<summary>Recompute the geometry and interpret the data</summary>

```sh
python geometry.py
python spectrum.py
python response.py 7 9
python check.py
python validate.py
```

`geometry.py` uses SnapPy, Spherogram, Twister and the angle solver in `angles.py`. Set `WORKERS` to change the default of four processes. Triangulations can vary across systems. With the supplied `rule7.txt` and `rule9.txt`, `response.py` requires only python-flint. Radius 9 covers all 4,194,304 windows of length 22 and took about 92 seconds on the reference machine. The bound includes quantization, local approximation and the passage to the limit. The column `N` is an analytical length.

To replace the original rule tables and periodic data, use `python local_rule.py 7 9` and `python check.py --regenerate`. The latter can take considerably longer. Rerun `response.py` after replacing the tables.

| Files | How to read them |
|:--|:--|
| `geometry.csv` | 8,268 word and phase records. The 352 representatives have multiplicities equal to their numbers of distinct rotations. Read `word` as text. The digits are block lengths and `phase` is the shift. $D=V/c$, with $c$ the crossing count or the number of twists for G2. SnapPy status 1 means positive orientations and 2 includes a negative orientation. `repeat_error` compares two solutions for G2. R uses Newton diagnostics. |
| `summary.csv` | Norms `S2` and `S3`, pure-degree contrasts `gap2` and `gap3`, and the balanced contrast `gap2_fixed6`. The share `percent2` applies after phase averaging and removal of composition effects. The empty entry for P avoids assigning a percentage to rounding noise. |
| `levels.csv`, `pairs.csv` | Norms and squared norms for degrees 0–12, and a representative pair coefficient at each distance before and after conditional centering. |
| `response7.csv`, `response9.csv` | Outward-rounded derivative bounds for nine equally spaced patterns with `r` positions and spacing `step`. `proxy` is the local estimate. `tot`, `esum`, `ssum` and `vsum` are integer sums for the common limit of R and B3. |
| `torus.csv`, `check.csv` | Periodic volumes and exact multiplicities for even lengths through 20. The check compares cyclic and open conventions for the probability derivative at lengths 12–20. Use `cyclic` when comparing with the local estimate. |

</details>

### Entropy, correlations and hyperbolic volume

The [report](entropy-and-volume.pdf) compares sources with identical block entropies and pair correlations. Its archive includes code, random seeds, angle tables, four triangulations and both editions of the report. From inside the extracted `Entropie-a-objem/` directory, run

```sh
sha256sum -c SHA256SUMS
python -m pip install -r requirements.txt
python quick.py
python bounds.py 5
python independent.py
python bounds.py 9
python enclose.py
python summarize.py
python -c "from phase import analyze; analyze()"
```

The local angle bounds alone require `python-flint==0.9.0` and the supplied rule tables. Radius 9 took about 108 seconds in the reference run. For independent choices the earlier calculation gave $[1.8577831752140,1.8577831784660]$. For parity triples it gave $[0.0038877802682,0.0038877870765]$ for $D_+-D_-$. The phase-zero closed bundles have volumes near 114.60278796858 for C and 114.60377844768 for D.

<details>
<summary>Full regeneration and data dictionary</summary>

```sh
python local_rule.py 5 7 9
python bounds.py 5 7 9
python independent.py
python quick.py
python samples.py
python phase.py
python periods.py
python discover.py
python genus2.py
python positive.py
python enclose.py
python summarize.py
```

The optimizer in `local_rule.py` depends on the environment. The input integers represent multiples of $2^{-42}$. The script `bounds.py` verifies admissibility independently of how the tables were generated. Use the supplied tables for an initial check. In `bounds.py`, `h` is the table radius, `m` the window length $2h+4$ and `b` the parity group length called $m$ in the report. The output bounds are rounded outwards to 13 decimal places.

Keep the supplied `tri/` and `positive.csv` to check the original closed bundles. Running `positive.py` replaces their triangulations with new representations, which can vary across systems. The default for `WORKERS` is five processes in `samples.py` and `phase.py`.

Read sequences and signs as text when opening CSV files. The decimal separator is a point. All volumes use sectional curvature $-1$.

| Files | How to read them |
|:--|:--|
| `parity_bounds5.csv`, `parity_bounds7.csv`, `parity_bounds9.csv`, `differences.csv` | Eleven models. `iid` denotes independent fair choices. For example, `5+` denotes independent groups of five with product $+1$ and uniform phase. `total` is the weight denominator, `V` the quantized sum, `E` the weighted layer count and `S` the upper sum of squared gradients in units of $Q^2$ with $Q=2^{46}$. The differences use exact subtraction of outward-rounded bounds. `independent.py` changes the window and weight construction but shares the layer function. |
| `finite.csv` | 5,096 observations. Each family, length, mode and replicate has its own seed. Complementary signs share a seed. `phase` is the input shift. R uses independent triples in `stationary` and permuted fixed counts in `balanced`. The latter also fixes the crossing count. `iid` is a separate check. Several words can represent one manifold. |
| `angles.py` and solver status columns | R uses Newton's method. Spherogram constructs the other finite diagrams. The code checks the crossing count, alternation and faces. `st` and `first` give final and initial SnapPy status, `acc` the estimated accuracy. For difficult inputs the code tries equivalent diagrams. The final SnapPy triangulations for the main finite sample and the phase runs all had status 1. This alone gives no interval guarantee. |
| `summary.csv`, `phase.csv`, `phase_summary.csv` | Means, standard errors and individual 95% Student intervals without a multiple-comparison adjustment. Signs use paired differences. Independent samples use the mean density. The phase file reuses 1,536 observations and adds 3,840 for B4 and B5. The figure averages generator phases within a pair. For B3 a phase change corresponds to exchanging generators and reflecting the diagram. For P, permutations relate to mutations. |
| `invariants.csv`, `periodic_bounds.csv`, `powers.csv`, `axis.csv`, `axis_means.csv` | Periods A and B. Braid repetitions complete the generator cycle. The axis calculation uses the volume with the axis removed, divided by the original crossing count. `powers.csv` uses actual closures. `axis_means.csv` averages uniformly over generator phases. |
| `discovery.csv`, `double_encoding.csv` | Targeted searches for pairs with matching correlations and sorted frequencies. Length 18 excludes rotations, reversal, symbol exchange and combinations thereof. Length 20 imposes balance and matching statistics in both encodings. C and D can be related by relabeling and a rotation or reversal in the length encoding but not in the expanded encoding. Selection favors large gaps in $2T/s$. `double_encoding.csv` records actual subword counts. |
| `g2_raw.csv`, `g2.csv`, `positive.csv`, `tri/`, `closed_bounds.csv` | The initial numerical checks included status 2. Positive triangulations were then found for the interval calculation. The archive identifies each monodromy and the 75 individual twists in its word. This count serves to check the input. |
| `enclose.py` | Drops one dependent edge equation. Each of the three shapes of each tetrahedron occurs twice in the full edge system, giving a total logarithmic sum of $2\pi i n$. The code verifies the $2\pi i$ branch and the $(1,0)$ filling. The derivative for coefficients $a,b,c$ is $(a-c)/z+(b-c)/(1-z)$. Arb checks positivity and contraction at 180 bits. The `approx` columns are diagnostic. Identification of the triangulations relies on Twister and SnapPy. |

</details>

## File checksums

```text
e182a8c02317d57016d39aab99198c484247415fbee7231f1b57736869d36253  minimum-correlation-order.md
9ff3c489180ce96dad575273c1dc6e8a2a4a57e45827881899391c00da8478c3  entropy-and-volume.pdf
505e799d0e4ff410d084a4a4a5e2f5377d8d6cd353a5845c21d16ebee5d35e5c  Minimalni-rad-korelace.md
d2475b4885daf359766a5eb05bcf09cc177945ae509b7a7953248729b09f6247  Entropie-a-objem.pdf
0663f05e05205ce766ab72fdff36b7a00f9c47f36a676fb0404619c61da13148  Minimalni-rad-korelace-data.zip
8ea1dbf87b53f4078c2f57910a83203ddd6961f62902100c365fe08cff594520  Entropie-a-objem-data.zip
```
