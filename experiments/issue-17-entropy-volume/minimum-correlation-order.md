# Minimum detectable order of correlation

**English** · [Česky](Minimalni-rad-korelace.md) · [Data and reproduction](README.md#minimum-detectable-order-of-correlation) · [Project overview](../../README.md)

Working mathematical note on entropy and volume · 18 December 2026

**Summary.** To measure the effect of order while holding the distribution of symbol counts fixed, we define the first detectable order through the Walsh expansion. Numerical calculations on all words of length 12 give order 2 in five families. For the part of the observable that changes sign under symbol exchange, the first detectable order is 3 in the same families. For two-bridge links and closed three-braids we also derive preliminary bounds on the limiting response. The results await peer review. We make no priority claim.

## 1. What the statistic measures

Encode lengths $`a_i\in\{1,2\}`$ by signs $x_i=2a_i-3$. For finite words of length $n$, use the uniform reference measure $\nu$ on all $2^n$ words. Positions start at zero. For an observable $D$, define

```math
f_n(x)=\frac{1}{n}\sum_{j=0}^{n-1}D(\sigma^j x),\qquad
h_n=f_n-\mathbb E_\nu[f_n\mid M],\qquad M=\#\{i:x_i=1\}.
```

Here $\sigma$ cyclically shifts the input. Averaging removes the choice of a starting point. Conditional centering removes every dependence explained by the number of twos alone. At each fixed number of twos, the centered observable has mean zero. An application with a physically meaningful starting point, or one intended to detect changes in symbol frequency, would need a different convention.

For a set $A$ of distinct positions, let $\chi_A(x)=\prod_{i\in A}x_i$ and $\widehat h_n(A)=\mathbb E_\nu[h_n\chi_A]$. Using the orthonormal Walsh characters, define

```math
\mathcal S_{r,n}=\left(\sum_{|A|=r}\widehat h_n(A)^2\right)^{1/2},
\qquad
r_{\star,n}=\min\{r\ge 1:\mathcal S_{r,n}>0\},\qquad \min\varnothing=\infty.
```

The definition depends on the family, observable, encoding and reference measure. Its standard ingredient is the Fourier weight of a given degree [1]. To retain the size of the effect we also report $\mathcal S_{r,n}^2/\mathrm{Var}_\nu(h_n)$ when the denominator is positive. These shares sum to 1.

**The first degree vanishes exactly.** Cyclic invariance makes all degree-one coefficients equal. Their sum is $\mathbb E[h_n(2M-n)]=0$. Without these adjustments, the first degree could measure symbol frequency or the location of a word boundary.

**Why this detects a change.** Let $P_r$ be the orthogonal projection onto degree $r$. The permutation average $Qf=\mathbb E[f\mid M]$ preserves degree, so $P_r Q=QP_r$. If $g=P_r h_n\ne0$, then for sufficiently small $t>0$, the functions $1\pm tg$ are probability densities with respect to $\nu$. They preserve the entire distribution of $M$ and change only moments of order $r$. The two expectations of $f_n$ differ by exactly $2t\Vert g\Vert _2^2$.

Conversely, if two densities with the same distribution of $M$ have identical product moments outside order $r$, their difference lies in degree $r$ and is orthogonal to every function of $M$. When $\mathcal S_{r,n}=0$, no such difference affects the mean. The moments here are products at distinct positions. The construction does not use a full system of cumulants.

## 2. Experiment on all words of length 12

Let $C_d(x)=n^{-1}\sum_i x_i x_{i+d}$ with indices modulo 12. Consider the two probability masses

$$
\mu_\pm(x)=2^{-12}\left(1\pm\frac{C_1(x)-C_5(x)}{2}\right).
$$

- Both are nonnegative, normalized and shift invariant. They give $M$ the same binomial distribution since, conditional on $M$, all pairs have the same expectation under $\nu$.
- The moment for neighbors changes from $-1/24$ to $+1/24$. At distance 5 the change is reversed. The same applies to reversed pairs. All other product moments at distinct positions agree.
- Relabeling $x_i\mapsto(-1)^i x_i$ interchanges the measures. The Shannon entropies of every subset of positions therefore agree, including all block entropies. This statement concerns the finite 12-tuple. Positions can recur in a periodic extension.
- A further check uses just the 924 balanced words with $M=6$. The frequencies still agree after conditioning on $M$. This restricted test alone cannot establish that the perturbation lies in a single Walsh degree on the whole cube.

The table reports $\Delta_2=\mathbb E_+D-\mathbb E_-D$. The last column gives the degree-two share of the variance after removing composition and phase effects. G2 uses a different normalization.

| Family | $\Delta_2$ | $\Delta_2$ at $M=6$ | $\mathcal S_{2,12}$ | Degree-two share |
|---|---:|---:|---:|---:|
| Two-bridge links R | 0.00369723 | 0.00446294 | 0.01295522 | 98.91% |
| Three-braids B3 | 0.00518815 | 0.00625621 | 0.01747781 | 98.31% |
| Four-braids B4 | 0.00202459 | 0.00245396 | 0.00877598 | 96.46% |
| Five-braids B5 | 0.00226687 | 0.00274036 | 0.00789802 | 97.06% |
| Pretzel links P | Below $10^{-14}$ in magnitude | Below $10^{-14}$ | Below $10^{-14}$ | Undetermined |
| Closed genus-two bundles G2 | 0.00156118 | 0.00188498 | 0.00483249 | 99.41% |

For links, $D$ is the volume of the complement in $S^3$ per crossing at curvature $-1$. R uses the continued fraction $[a_1+1,a_2,\dots,a_n+1]$. For a braid on $p$ strands, cycle through generators $1,\ldots,p-1$ with signs alternating by generator parity and exponents $a_i$. For P use parameters $1+a_i$. For G2 alternate powers of the Twister words `a0*b2*c` and `B1*B3` [5]. Divide the volume by the number of individual Dehn twists in this expression before averaging over phases. The file `summary.csv` also includes a check using the unnormalized volume. The protocol follows the [earlier experiment](entropy-and-volume.pdf).

There are 352 rotation classes representing 4,096 words. After accounting for known rotational symmetries, the computation has 8,268 records. For B3, B4, B5 and P the final SnapPy triangulations have status 1. For R the calculation uses Newton's method for the angle functional [2]. The final G2 triangulations include 93 with status 1 and 607 with status 2, the latter containing negatively oriented tetrahedra. Checks require two solutions agreeing within $10^{-7}$, including reruns on cyclic representations. The table gives numerical results. Individual interval proofs for all 8,268 representations are outside its scope.

**Interpreting zero.** A permutation-invariant $D$ depends only on $M$, giving $r_{\star,n}=\infty$. For P the largest observed discrepancy between words of the same composition was below $5\cdot10^{-15}$. This agrees with volume preservation under suitable Conway mutations [4]. Finite precision alone cannot prove an exact zero.

**Interpreting order three.** Repeat the construction with $D^-(x)=(D(x)-D(-x))/2$. A global symbol exchange multiplies a character of degree $r$ by $(-1)^r$. The centered expansion of $D^-$ therefore retains exactly the odd components of the original expansion. The first vanishes and the third has numerically nonzero norm in the same five families.

A direct test replaces $C_d$ in the definition of $\mu_\pm$ with the average of $x_i x_{i+d}x_{i+2d}$. Flipping every sign now exchanges the measures. For B5 the difference in this test is approximately $-0.00015650$. An earlier insignificant result for a different perturbation of triples in B5 did not establish the vanishing of the entire third degree.

## 3. Passage to the limit for R and B3

This is a working derivation. The geometric inputs come from [2, 3]. The degree argument and derivative error estimate require independent checking.

### Bounded error when joining words

For even lengths let $T_n$ denote the volume of the once-punctured torus bundle with alternating powers of $L,R$ and exponents $a_i$. Set $H_n=4T_n/3$. The factor is $2/\mathbb E a_i$. Removing the axis of the three-braid gives a complement of volume $2T_n$, and filling the axis loses $O(1/n)$ [3, proof of Theorem 5.6 in arXiv v4]. The functional $P_n=V(R)/2$ uses an open chain of layers with both endpoints fixed at $\pi/2$ [2]. In a cycle we can force the parameter at a hinge to $\pi/2$ at a cost of at most $13v_3$, where $v_3<1.02$ is the volume of the regular ideal tetrahedron. Two cuts cost at most $26v_3$.

Divide the parameters by $\pi/2$ and let $b$ be the cyclic optimum. Set an auxiliary parameter $q_i=1$ at the cuts and inside doubles, and $q_i=2/3$ elsewhere. For a set $J$ of cuts, choose $\lambda_i=(6/7)^{d(i,J)}$ using the shortest distance in layers. Replace $b_i$ by $(1-\lambda_i)b_i+\lambda_i q_i$. Writing the triple for layer $i$ with common weight $\lambda_i$ changes each auxiliary neighbor by $(\lambda_j/\lambda_i-1)(q_j-b_j)$, at most $1/6$ in absolute value. The normalized auxiliary angles $x,y$ have a margin of at least $1/3$ before correction. Inside a double, both neighbors cannot be cuts since the two pieces must have positive even numbers of blocks. The third angle is unchanged by the neighbor correction. By concavity of the layer volume, the loss is at most $\sum_i v_3\lambda_i\le13|J|v_3$.

At the cuts the layers are flat and the chains separate. Both $T_{m+n}$ and $T_m+T_n$ lie between $P_m+P_n$ and $P_m+P_n+26v_3$. Thus for any two even segments,

```math
|H_{m+n}-H_m-H_n|\le B,\qquad B=\tfrac43\,26v_3.
```

### Why the square-root scaling arises

For fixed $r\ge2$ put $p_n=\Vert P_r H_n\Vert _2$. Orthonormality and disjointness of the segments give

$$
|p_{m+n}-\sqrt{p_m^2+p_n^2}|\le B.
$$

Thus $p_{2^jn}/\sqrt{2^jn}$ converges with cumulative error at most $B/((\sqrt2-1)\sqrt n)$. The limit is independent of the starting even length $n$. For a fixed integer multiple $k$, splitting into $k$ pieces incurs at most $(k-1)B$ error before normalization. Dividing by $\sqrt{k2^jn}$ makes it vanish. Compare two starting lengths through a common multiple.

Permutation averaging does not affect the limit. The unit symmetric vector in degree $r$ is $e_{r,n}=\binom{n}{r}^{-1/2}\sum_{|A|=r}\chi_A$. For $b_n=\langle H_n,e_{r,n}\rangle$ we obtain

```math
|b_{m+n}|\le B+\sqrt{\frac{\binom{m}{r}}{\binom{m+n}{r}}}\,|b_m|
+\sqrt{\frac{\binom{n}{r}}{\binom{m+n}{r}}}\,|b_n|.
```

A piece shorter than $r$ contributes zero. The two multipliers sum to at most 1 since each is at most the fraction of total length in its piece. Splitting into two nearly equal even parts gives $b_n=O(\log n)$, so $b_n/\sqrt n\to0$.

Finally we can pass from $H_n/n$ to the actual volume per crossing. Set $A_n=H_n/n$, $s=\sum_i a_i$ and $u_n=(s+c_0)/(3n/2)$ with $c_0=0$ for B3 and $c_0=2$ for R. After cyclic averaging, $f_n=A_n/u_n+O(1/n)$ uniformly in the words because $T_n$ is cyclically invariant. The same argument as for $p_n$, now projecting onto the orthogonal complement of the constants, gives $\mathrm{Var}(A_n)=O(1/n)$. Boundedness of $A_n$ yields $\Vert A_n-\mathbb E A_n\Vert _4=O(n^{-1/4})$. The binomial count and $u_n\ge2/3$ give $\Vert 1/u_n-1\Vert _4=O(n^{-1/2})$. The product therefore has $L^2$ norm at most $O(n^{-3/4})$. Conditional centering removes the remaining term $`\mathbb E[A_n]\,(1/u_n-1)`$ exactly. For both families and $r\ge2$ we obtain the same well-defined limit

```math
\boxed{\mathcal S_r^\infty=\lim_{n\to\infty,\ n\ \mathrm{even}}
\sqrt n\,\mathcal S_{r,n}=\lim_{n\to\infty,\ n\ \mathrm{even}}\frac{p_n}{\sqrt n}.}
```

For other families existence of this limit remains open in this note. A further argument or a different scaling may be necessary.

## 4. Establishing nonzero limiting sensitivity

Fix a pattern $`A\subseteq\{0,\dots,d\}`$ containing $0,d$ and let $r=|A|\ge2$. For input length $n>d$, define

$$
p_t(x)=2^{-n}\prod_{j=0}^{n-d-1}(1+t\chi_{j+A}(x)),\qquad |t|<1.
$$

The first $d$ symbols are uniform. The preceding symbols and a new independent sign of mean $t$ for the pattern product determine each successive symbol uniquely. Since the pattern contains both endpoints, the uniform law on $d$ consecutive signs is preserved. The source is stationary and has entropy rate $H_2((1+t)/2)$. At zero only moments corresponding to $A$ and its translates change to first order. Higher-order moments may arise at finite $t$.

Set $D_n(t)=\mathbb E_t H_n/n$. The joining error gives convergence of $D_n(t)$ along even $n$ by the same splitting argument. On splitting a word in half, the derivative of $D_{2n}(t)-D_n(t)$ is the covariance of the normalized joining error with the logarithmic derivative of its probability. The latter is a sum of $2n-d$ independent terms with mean zero and variance $1/(1-t^2)$. Thus the absolute derivative is at most $B/\sqrt{2n(1-t^2)}$. The sum over successive doublings converges uniformly on compact subintervals of $(-1,1)$. The derivative of the limit at zero is therefore

$$
K_A=D'(0)=\lim_n\frac{1}{n}\mathbb E_\nu[H_n Z_{A,n}],
\qquad Z_{A,n}=\sum_{j=0}^{n-d-1}\chi_{j+A},
\qquad |K_A|\le\mathcal S_r^\infty.
$$

The last step uses $\Vert Z_{A,n}\Vert _2=\sqrt{n-d}$. The error from length $N$ to the limit is at most $B/((\sqrt2-1)\sqrt N)$. At zero we may use all even $n$ since the estimate is uniform in the starting length. The limiting normalization agrees with volume per crossing because the stationary chain has positive transitions and is ergodic, the mean block length is $3/2$, and the volumes grow at most linearly.

### Checking the local approximation

For neighboring parameters $(u,v,w)$, Table 1 in [2] gives $x=u+v-w$ at a hinge and $x=u+w$ inside a double. Set $y=2v-x$ and $z=\pi-2v$. The layer volume is the sum of three Lobachevsky functions $`\Lambda(q)=\mathrm{Im}\,\mathrm{Li}_2(e^{2iq})/2`$. For a local choice of parameters let $F$ be the sum of volumes and $g$ its gradient. We check positive angles and $3\sin x\sin y>1$.

The negative Hessian of a layer has determinant 1, so its quadratic form in the angle variations has lower bound $`4\sin x\sin y\,(dv)^2/\sin z`$. At time $s$ on the segment toward the optimum, both sines in the numerator are at least $(1-s)$ times their initial values. The Taylor remainder with weight $1-s$ therefore bounds the loss relative to the tangent from below by $(dv)^2/3$. Maximizing this quadratic upper bound gives $0\le T-F\le3\sum_i g_i^2/4$.

At radius 9 the parameter table requires $m=22$ input blocks for a local contribution. The script `response.py` checks the tabulated values on all $2^{22}$ windows using Arb arithmetic. After multiplication by $4/3$, the error is bounded by the sum of nonnegative local terms $e_i$ from squared gradient components, with mean at most $\epsilon=3.252\cdot10^{-9}$. Rounding of $F$ itself is handled separately.

Conditional on the window of $e_i$, at most $m+d$ terms of $Z_{A,N}$ intersect the window. The other terms are independent of the window and mutually orthogonal. The conditional expectation of $|Z_{A,N}|$ is at most $\sqrt N+m+d$. For $N>2(m+d)$ this gives

$$
\left|K_A-(1-d/N)k_A^{\rm loc}\right|
\le \frac{B}{(\sqrt2-1)\sqrt N}
+\epsilon(\sqrt N+m+d)+\delta_{\rm round}.
$$

Here $k_A^{\rm loc}$ is the expectation of the contribution of $4F/3$ per block multiplied by the sum of the characters of all translates of $A$ inside the window. The factor $1-d/N$ accounts exactly for the number of shifts in the open sequence relative to the cyclic functional. The calculation uses $N=2^{32}$ as an analytical parameter. It counts neither the words enumerated nor the length of a direct simulation. The rounding error satisfies $\delta_{\rm round}<6.3\cdot10^{-13}$. The full bound is rounded outwards and depends on the correctness of both derivation and code.

| Pattern | Local estimate | Lower bound for $K_A$ | Upper bound for $K_A$ |
|---|---:|---:|---:|
| Pair (0,1) | +0.05342339 | +0.05190718 | +0.05493960 |
| Pair (0,2) | −0.01837860 | −0.01989482 | −0.01686239 |
| Pair (0,3) | +0.00632831 | +0.00481209 | +0.00784453 |
| Pair (0,4) | −0.00217333 | −0.00368956 | −0.00065711 |
| Triple (0,1,2) | +0.00583166 | +0.00431544 | +0.00734787 |
| Quadruple (0,1,2,3) | +0.00075300 | −0.00076321 | +0.00226922 |

A separate numerical check with periodic bundles in SnapPy differed from the local estimate by less than $2\cdot10^{-8}$ for period 20 and all nine patterns studied. This comparison uses the cyclic sum in place of the open sum. It checks the computation without tightening the bounds.

**Implication for the classification.** In this model, the preliminary nonzero lower bounds together with the exact forced zeros give $r_\star^\infty=2$ for $D$ and $r_\star^\infty=3$ for $D^-$. Infinite order is reserved for observables insensitive to ordering at this scale. The minimum alone says little about effect size or its dependence on spacing. Reporting the signs and magnitudes of individual $K_A$ therefore adds information.

## References and context

1. [Ryan O’Donnell, Analysis of Boolean Functions](https://arxiv.org/abs/2105.10386), Chapter 1. Fourier coefficients on the binary cube, projections by degree and Parseval's identity.
2. [François Guéritaud, with an appendix by David Futer, On canonical triangulations of once-punctured torus bundles and two-bridge link complements](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), Table 1, §6 and Appendix A. The angle model.
3. [David Futer, Efstratia Kalfagianni and Jessica Purcell, Cusp areas of Farey manifolds and applications to knot theory](https://arxiv.org/abs/0808.2716), §§2.3–2.4 and the proof of Theorem 5.6 in arXiv v4. Coverings and volume under filling of the braid axis.
4. [Christian Millichap, Mutations and short geodesics in hyperbolic 3-manifolds](https://arxiv.org/abs/1406.6033), Figure 6 and Theorem 5.3. Interchanging adjacent pieces and the hypotheses of Ruberman's theorem.
5. [Twister](https://markcbell.co.uk/software.html) and [SnapPy](https://snappy.computop.org/manifold.html). Construction of bundles and diagrams, and numerical volumes.
