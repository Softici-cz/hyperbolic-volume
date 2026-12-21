# Gauss digits, volume per digit and geodesic length

**English** · [Česky](gauss-limit.cs.md) · [Experiment](README.md) · [Project overview](../../../README.md)

This supplement to the [Gauss digit experiment](README.md) proves existence of the limit and explains the normalization. Its proposed value $V_G=\pi^3/(24\log 2)$ remains conjectural. All logarithms are natural.

## Statement

Let $x=[0;a_1,a_2,\ldots]$ have Gauss measure $d\mu=dx/((1+x)\log 2)$ on $(0,1)$. For even $k\ge2$, let $T_k$ denote the volume of the once-punctured torus bundle with monodromy $L^{a_1}R^{a_2}\cdots R^{a_k}$ in the notation of [Research Note 27](../../../research/27-block-order.md). Let $2P_k$ denote the volume of the complement of the two-bridge link with continued fraction $[a_1+1,a_2,\ldots,a_k+1]$. Increase each of the two end digits by one, so the case $k=2$ reads $[a_1+1,a_2+1]$. We use sectional curvature $-1$.

For almost every $x$ with respect to both Gauss and Lebesgue measure, there is a deterministic constant $V_G$ such that

$$
\lim_{k\to\infty,\ k\text{ even}}\frac{T_k}{k}
=\lim_{k\to\infty,\ k\text{ even}}\frac{P_k}{k}=V_G.
$$

For every even $m\ge2$,

$$
\frac{\mathbb E_\mu P_m}{m}\le V_G\le
\frac{\mathbb E_\mu P_m}{m}+\frac{5v_3+6v_8}{m},
$$

where $v_3$ and $v_8$ are the volumes of the regular ideal tetrahedron and octahedron. This conservative bound alone cannot certify the decimal places reported in the numerical experiment.

## Cutting between blocks of arbitrary length

We use [Guéritaud's parameterization and Futer's appendix](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), in particular Table 1, §6 and Appendix A. Each block starts with a hinge layer $H$ followed by $a_j-1$ non-hinge layers $N$. Divide both layer parameters and angles by $\pi/2$. For three consecutive parameters $(u,v,w)$ in $[0,1]$, the angles of the middle layer are, up to permutation,

```math
\begin{aligned}
H &: (u+v-w,\ w+v-u,\ 2-2v),\\
N &: (u+w,\ 2v-u-w,\ 2-2v).
\end{aligned}
```

Admissibility means that all angles are nonnegative. The volume of a layer is a nonnegative concave function of its angles, continuous up to the boundary. The maximum of the sum on a cycle is $T_k$. Removing the hinge at a cut and fixing its parameter at 1 on both ends gives the open-chain maximum $P_k$. The missing layer can be reinserted as a flat layer since $|u-w|\le1$. This construction also works for several cuts.

### Volume inside one block

Between two consecutive hinges, the total volume of all non-hinge layers is at most $v_8$, irrespective of the block length $a$. Reflect the chain of parameters between the hinges and append the reflected copy to return to the start. At each hinge the two neighboring parameters now agree, so the hinge is admissible. Each non-hinge layer contributes twice its original volume. The total is at most $T(a,a)<2v_8$ by Theorem B.1 of the cited paper.

### Simultaneous cuts

Partition the cycle into $r$ pieces $I_j$, each containing a positive even number of blocks. Write $P(I_j)$ for the corresponding open-chain maxima. Then

$$
0\le T_k-\sum_{j=1}^r P(I_j)\le rC,\qquad C=5v_3+6v_8.
$$

Inserting flat layers gives the lower bound. For the upper bound, take the optimal cyclic parameters $b_i$ and set $b'_i=(1-\lambda_i)b_i+\lambda_i$. At each hinge let $\lambda_i=(2/3)^{d_i}$, where $d_i$ is the shortest distance to a cut in blocks. Give every non-hinge layer of a block the larger of the weights at its two bounding hinges. At a cut we now have $b'_i=1$.

The new angles of layer $i$ are a convex combination of the original angles with weight $1-\lambda_i$ and auxiliary angles with weight $\lambda_i$. To obtain the auxiliary angles, set the central parameter to 1 and use the neighboring values

$$
u_j=1+(\lambda_j/\lambda_i-1)(1-b_j),\qquad j=i\pm1.
$$

For a non-hinge layer the two values lie in $[0,1]$, so the auxiliary angles are nonnegative. At a hinge the ratio of adjacent weights lies in $[2/3,3/2]$, and so do the two values. Their absolute difference is at most $5/6$, which suffices for nonnegative angles. The auxiliary values only enter the angle calculation for one layer. All actual parameters $b'_i$ lie in $[0,1]$.

By concavity the loss in each layer is at most $\lambda_i$ times its original volume. For one cut the sum of hinge weights is at most $1+2\sum_{d\ge1}(2/3)^d=5$. Counting the common non-hinge weight once per block gives at most $2\sum_{d\ge0}(2/3)^d=6$. For multiple cuts the maximum of the separate weights is at most their sum. Each hinge has volume at most $v_3$, and the reflection argument bounds the non-hinge volume in a block by $v_8$. This proves the claimed bound.

## Ergodic average

Fix even $m$. Split the cycle into $b=\lfloor k/m\rfloor$ pieces of length $m$ and, if necessary, an even remainder shorter than $m$. Average the estimate over all $k$ starting positions. Rotation preserves the cyclic maximum. The full pieces contribute, on average, $b$ times the average of $P$ over all cyclic windows of length $m$. By Theorem B.1 and the flat-layer construction the remainder contributes at most $m v_8$.

Divide by $k$ and take limits. At most $m-1$ windows cross the end of the word. The function $P_m$ is bounded by $m v_8$, so Birkhoff's theorem for the [ergodic Gauss map, Theorem 4.2.1](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=68) gives, almost surely,

$$
\frac{\mathbb E_\mu P_m}{m}
\le \liminf \frac{T_k}{k}
\le \limsup \frac{T_k}{k}
\le \frac{\mathbb E_\mu P_m+C}{m}.
$$

The intersection of these full-measure events over even $m$ still has full measure. The widths of the deterministic intervals tend to zero. The one-cut bound transfers the limit to $P_k/k$. The argument uses bounded window volumes and therefore works even though a single digit has infinite mean.

## What the conjecture involving π means

Let $q_k$ be the denominator of $[0;a_1,\ldots,a_k]$ and $\lambda$ the larger eigenvalue of the monodromy. With $`M(a)=\left(\begin{smallmatrix}a&1\\1&0\end{smallmatrix}\right)`$ we have $M(a)M(b)=L^a R^b$. The upper left entry of the product is $q_k$ and dominates all other entries. Hence $q_k\le\lambda\le2q_k$. Increasing each end digit by one gives a denominator $q'_k\in[q_k,4q_k]$, since each modified factor grows entrywise by at most a factor of two. It follows from [Lévy's theorem, Proposition 4.2.1](https://webspace.science.uu.nl/~kraai101/LectureNotesMM-2.pdf#page=70) that

$$
\frac{\log\lambda}{k},\quad \frac{\log q_k}{k},\quad \frac{\log q'_k}{k}
\longrightarrow\frac{\pi^2}{12\log 2}.
$$

Write $L_0=\pi^2/(12\log 2)$ and $\ell=2\log\lambda$. For almost every real number along even prefixes, the length limit and the one-cut bound $0\le T_k-P_k\le C$ give

$$
\frac{T_k}{\ell}\to\frac{V_G}{2L_0},
\qquad
\frac{2P_k}{\log q'_k}\to\frac{2V_G}{L_0}.
$$

Substituting the conjecture $V_G=\pi^3/(24\log 2)$ would give $\pi/4$ and $\pi$, respectively. Both predictions use the same proposed value. Sampling a uniform coprime numerator at a fixed denominator requires a separate argument, as in §7 of the [working draft](../../../research/gauss-volume-review.pdf).
