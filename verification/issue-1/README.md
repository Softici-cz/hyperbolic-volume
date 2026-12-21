# Verification notes for issue #1

**English** · [Česky](README.cs.md) · [Issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1) · [Draft](../../research/gauss-volume-review.pdf)

The [original review](https://github.com/Softici-cz/hyperbolic-volume/issues/1#issuecomment-7900933185) of revision b2b45ac used Claude. It identified a reversed rational tangle in the SnapPy experiment and raised a question about the Hessian in equation (3). Draft 2 incorporates these findings and a second pass with ChatGPT. **The proposed exact value still needs independent mathematical review.** The [first run and scripts](https://github.com/Softici-cz/hyperbolic-volume/tree/41fc67e3cf4d52e42941b9347874519b5b7446ed/verification/issue-1) remain available for comparison.

## Cited statements

The theorem numbers below refer to the linked versions.

| Source | What it states | Use in the draft |
|:--|:--|:--|
| Masai, [arXiv:2108.06059](https://arxiv.org/abs/2108.06059), Cor. 4.7 | For a uniquely ergodic lamination, convergence in the Thurston boundary gives a limit in the Bers boundary for every base point. | Matches §3. The Veech dichotomy supplies unique ergodicity. |
| Same, Thm. 3.4 | First variation $-\mathrm{Re}\langle q_Y(X),\dot\sigma\rangle$ with no further constant. | Gives the real pairing used in §4. The Bers embedding supplies holomorphic dependence separately. |
| Same, Prop. 6.18 | $V_R(b,\psi^{-n}b)/n\to\mathrm{vol}\,M(\psi)$ for closed surfaces of genus at least 2. | Matches (2). |
| Same, Rem. 6.7, Thm. 7.6 | $V_R\ge0$ with equality only on the diagonal. | Matches the minimum used for the sign in (3). |
| Futer–Kalfagianni–Purcell, [arXiv:math/0612138](https://arxiv.org/abs/math/0612138), Thm. 1.1 | Disjoint horoball neighborhoods, slopes longer than $2\pi$, lower bound with exponent $3/2$. | Matches (1). |
| Guéritaud, [Geom. Topol. 10](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), Thm. B.1, p. 1278 | $2n\,v_3\le\mathrm{Vol}<2n\,v_8$ for a bundle with $n$ pairs of syllables. | Gives $T(a,a)<2v_8$ in §6. Numerically $T(900,900)=7.327676<2v_8=7.327725$. |
| David–Kim–Mor–Shapira, [arXiv:2401.15586](https://arxiv.org/abs/2401.15586), Thms. 1.1–1.2 | Fixed denominator, uniform coprime numerator. Word frequencies and length over $\log q$ converge in probability, with a polynomial bound on exceptions. | Matches §7, including the expansion that does not end in 1. |
| Masai–Matsuda, [arXiv:2612.08535](https://arxiv.org/abs/2612.08535), Conj. 7.2 | Bounded difference of renormalized and convex core volume is conjectural for punctured surfaces. | Confirms why §2 passes to closed covers. |
| Wolpert, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470), §5 | $\omega_{\text{Kähler}}=\tfrac12\sum d\ell\wedge d\tau$ and $\int_{\mathcal M_{1,1}}2\omega_{\text{Kähler}}=\pi^2/6$. | Gives Riemannian area $\pi^2/12$ in §5. |

[Loustau–Sanders](https://brice.loustau.eu/ressources/BiLagrangian.pdf), §4.5, equation (10), gives the holomorphic embedding. Theorem 5.11 gives its derivative at the origin. The dual metric in §4.3 fixes the squared norm used in equation (3).

## The two normalizations

**Weil–Petersson area.** Gardiner's formula $d\ell[\mu]=\tfrac2\pi\mathrm{Re}\int\mu\Theta$ can be checked on the hyperbolic cylinder. In $w=\log z$ the cylinder is a flat strip of height $\pi$ and circumference $\ell$ with $\Theta=dw^2$. The stretch $v\mapsto(1+\varepsilon)v$ has $\mu=-\varepsilon/2$ and changes $\ell$ by $-\varepsilon\ell$, as the formula predicts. A unit shear has $\mu=i/(2\pi)$ and the same pairing with $\Theta$ as $(i/\pi)\rho^{-2}\bar\Theta$, so the twist field is $t=\tfrac i2\,\mathrm{grad}\,\ell$. Hence the Riemannian area form is $\tfrac12\,d\ell\wedge d\tau$. McShane's identity gives $\int d\ell\,d\tau=\int_0^\infty 2\ell/(1+e^\ell)\,d\ell=\pi^2/6$ over the modular quotient, so the area is $\pi^2/12$. This agrees with Wolpert §5. Dividing by the hyperbolic area $\pi/3$ gives $\pi/4$.

**Equation (3).** Ahlfors–Weill gives the Beltrami coefficient $\mu(z)=-2y^2\varphi(\bar z)$ for a Schwarzian $\varphi$. This is consistent with the derivative $-\tfrac6\pi\int\mu(\zeta)(\zeta-z)^{-4}$ of the Bers embedding and the reproducing constant $12/\pi$. The Schwarzian therefore responds with factor $1/2$ to the dual differential. With coefficient one in the first variation this gives $|D_1D_2W[e,e]|=\tfrac12h_m$. Coefficient one also reproduces, with Nehari's bound $3/2$, the constants $3\pi|\chi|$ of Kojima–McShane and $3\sqrt{\pi(g-1)}$ of Schlenker.

**The slice and the two ends.** Following the [second reading](https://github.com/Softici-cz/hyperbolic-volume/issues/1#issuecomment-7902074507) and [issue #3](https://github.com/Softici-cz/hyperbolic-volume/issues/3), draft 3 adds a [standalone calculation](../../research/hessian-normalization.pdf) with [source](../../research/hessian-normalization.tex). Write $B=\int|\mu|^2\,dA_h$ for the squared norm at curvature $-1$. The full trace norm squared of the corresponding metric tangent is $8B$. Equation (3) predicts a slice Hessian of $B/2$. On a slice the difference of the two end tangents is $u$. The pair $(u,-u)$ gives $2u$, changing its squared norm by a factor of four.

**Open comparison.** [Guillarmou–Moroianu–Schlenker, Proposition 7.1](https://www.imar.ro/~sergium/fisiere/renormvolume.pdf#page=43) gives $1/8$. With the full trace pairing of §2, equation (63) and the area calculation in the companion note both suggest $1/16$. [Moroianu, Remark 14](https://www.imar.ro/~sergium/fisiere/hessian.pdf#page=12) also gives $1/8$. Agreement would require its squared norm to equal $4B$ on a slice in our variables. That identification and the two-end use of equation (21) need independent review. The calculation does not establish an error in either source.

## Numerical checks

For the seven-digit windows, the [eight output rows](../../experiments/issue-17-entropy-volume/gauss/sensitivity.txt) span $8.20\cdot10^{-6}$, about 12.6 times the baseline jackknife standard error. The rows use shared data. See the [experiment](../../experiments/issue-17-entropy-volume/gauss/README.md) for the separate, smaller run and the limitations of that comparison.

[angle_model.py](angle_model.py) implements the layered angle model of §6 from the draft alone, with SciPy and no code from `gauss_volume.c`.

| Check | Result | Files |
|:--|:--|:--|
| Model against `gv word` on four words | Absolute difference below $10^{-8}$ | [cut_check.py](cut_check.py) · [output](cut_check.txt) |
| Estimate (5) on 400 draws | 378 cuts, range 0.792768–3.629372. Among them, 202 even cycles, range 1.014942–3.632385. Both satisfy the bound $C\approx27.05788$. | Same check |
| $T-P$ on six length-10 prefixes from uniform $x$ | 1.25 to 2.40 with digits capped at 12 | [gauss_words.py](gauss_words.py) · [output](gauss_words.txt) |
| $2P$ against SnapPy for nine words, including one of odd length | Both closures agree with $2P$ within $10^{-8}$ | [link_check.py](link_check.py) · [output](link_check.txt) |
| Gauss transfer operator in §8 | Largest sampled ratio 0.757078 on 331 tests, below $7/8$ | [transfer_check.py](transfer_check.py) · [output](transfer_check.txt) |
| Control variate of §10, seeds 617 and 618 | $\beta=0.36990072$, variance 0.73484927 to 0.25688490, reduction 65.0% | [control_variate.py](control_variate.py) · [output](control_variate.txt) |

The cut test skips 22 draws above 70 layers. The first run initialized its minimum at zero and accepted outputs even when optimization failed. The revised solver handles single blocks exactly, evaluates the Lobachevsky function via the dilogarithm, supplies the analytical gradient and checks feasibility and convergence. The table gives observed extrema for the rerun. With the optional SnapPy check enabled, all 667 distinct non-flat open words agreed with the calculated link volumes within absolute tolerance $10^{-7}$. This broader test accepts solutions with negatively oriented tetrahedra. The nine-case test requires positive orientations. These are numerical diagnostics.

The transfer test uses 300 trigonometric functions, 30 absolute-value functions and the identity once. The original loop repeated the identity 30 times. The revised sum assigns the omitted probability beyond 20,000 branches to zero, preserving constant functions.

## Reproduction

Run these commands from this directory. The last two lines rebuild the PDF with XeLaTeX.

```sh
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
gcc -O3 -march=native -o gv ../../experiments/issue-17-entropy-volume/gauss/gauss_volume.c -lm
python3 cut_check.py 400 ./gv --snappy
python3 gauss_words.py
python3 link_check.py
python3 transfer_check.py
python3 control_variate.py ./gv
cd ../../research
xelatex gauss-volume-review.tex && xelatex gauss-volume-review.tex
pdflatex hessian-normalization.tex && pdflatex hessian-normalization.tex
```

The rerun used Python 3.12, NumPy 2.3.5, SciPy 1.17.0, SnapPy 3.3.2 and Spherogram 2.4.1. Rounding can vary by platform. The [Gauss experiment](../../experiments/issue-17-entropy-volume/gauss/README.md#additional-checks) lists the separate commands for the 20- and 40-digit samples.

## Correction to the SnapPy link check

`experiments/issue-17-entropy-volume/gauss/snappy_check.py` built the link as `RationalTangle(p, q').numerator_closure()` for $p/q'=[0;a_1+1,a_2,\ldots,a_k+1]$. That closure has determinant $p$, so the first digit was dropped. For the word $(1,1)$ it returns a non-hyperbolic link in place of the figure-eight knot. The link of determinant $q'$ is `RationalTangle(q', p).numerator_closure()`, which agrees with $2P$ in the table above. The older `verification/issue-17/snappy_check.py` already used that form.

| Digits | Samples | Mean $\mathrm{vol}-2T$ before | Mean after | Range after | Mean vol | Mean $\pi\ln q'$ |
|--:|--:|--:|--:|:--|--:|--:|
| 20 | 150 | −9.060 | −3.893 | −7.168 to −2.316 | 70.17 | 74.35 |
| 40 | 80 | −9.050 | −4.038 | −7.151 to −2.372 | 144.25 | 146.94 |

[Results for the corrected runs](snappy_link.txt). The change affects the link comparison. The bundle solver, the variance estimate at fixed digit count and the cutting argument are independent of this SnapPy script.

## Questions for a reviewer

- **§3.** Check the passage from a fixed segment to moving endpoints using a Lipschitz bound uniform in the backwards point.
- **§§4 and 11.** Compare the real pairing, the tensor norm and the second-order area term together.
- **§§8–9.** Check the uniform martingale error, the lower bound on variance and the total variation bound for separated blocks. The variance at fixed denominator remains open.
