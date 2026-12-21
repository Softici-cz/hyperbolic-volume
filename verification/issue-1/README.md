# Verification notes for issue #1

**English** · [Česky](README.cs.md) · [Issue #1](https://github.com/Softici-cz/hyperbolic-volume/issues/1) · [Draft](../../research/gauss-volume-review.pdf)

An AI-assisted check (Claude, 21 December 2026) of the draft *Hyperbolic volume along typical continued fractions*, revision b2b45ac. It covers the cited statements, the two normalizations behind $\pi/4$ and the numerical claims. It found no gap in the argument and one error in a repository script. It is not a referee report: the proof was not checked line by line and no mathematician has reviewed these notes.

## Cited statements

Read in the versions listed. Numbering follows those versions.

| Source | What it states | Use in the draft |
|:--|:--|:--|
| Masai, [arXiv:2108.06059](https://arxiv.org/abs/2108.06059), Cor. 4.7 | For a uniquely ergodic lamination, convergence in the Thurston boundary gives a limit in the Bers boundary for every base point. | Matches §3. The Veech dichotomy supplies unique ergodicity. |
| Same, Thm. 3.4 | First variation $-\mathrm{Re}\langle q_Y(X),\dot\sigma\rangle$ with no further constant. | Matches §4. The theorem does not mention holomorphic dependence, which is Bers' classical result and needs its own citation. |
| Same, Prop. 6.18 | $V_R(b,\psi^{-n}b)/n\to\mathrm{vol}\,M(\psi)$ for closed surfaces of genus at least 2. | Matches (2). |
| Same, Rem. 6.7, Thm. 7.6 | $V_R\ge0$ with equality only on the diagonal. | Matches the minimum used for the sign in (3). |
| Futer–Kalfagianni–Purcell, [arXiv:math/0612138](https://arxiv.org/abs/math/0612138), Thm. 1.1 | Disjoint horoball neighborhoods, slopes longer than $2\pi$, lower bound with exponent $3/2$. | Matches (1). |
| Guéritaud, [Geom. Topol. 10](https://msp.org/gt/2006/10-3/gt-v10-n3-p01-s.pdf), Thm. B.1, p. 1278 | $2n\,v_3\le\mathrm{Vol}<2n\,v_8$ for a bundle with $n$ pairs of syllables. | Gives $T(a,a)<2v_8$ in §6. Numerically $T(900,900)=7.327676<2v_8=7.327725$. |
| David–Kim–Mor–Shapira, [arXiv:2401.15586](https://arxiv.org/abs/2401.15586), Thms. 1.1–1.2 | Fixed denominator, uniform coprime numerator. Word frequencies and length over $\log q$ converge in probability, with a polynomial bound on exceptions. | Matches §7, including the expansion that does not end in 1. |
| Masai–Matsuda, [arXiv:2612.08535](https://arxiv.org/abs/2612.08535), Conj. 7.2 | Bounded difference of renormalized and convex core volume is conjectural for punctured surfaces. | Confirms why §2 passes to closed covers. |
| Wolpert, [arXiv:math/0508470](https://arxiv.org/abs/math/0508470), §5 | $\omega_{\text{Kähler}}=\tfrac12\sum d\ell\wedge d\tau$ and $\int_{\mathcal M_{1,1}}2\omega_{\text{Kähler}}=\pi^2/6$. | Gives Riemannian area $\pi^2/12$ in §5. |

Loustau–Sanders, Theorem 5.11, was not opened. The derivation below replaces it.

## The two normalizations

**Weil–Petersson area.** Gardiner's formula $d\ell[\mu]=\tfrac2\pi\mathrm{Re}\int\mu\Theta$ can be checked on the hyperbolic cylinder. In $w=\log z$ the cylinder is a flat strip of height $\pi$ and circumference $\ell$ with $\Theta=dw^2$. The stretch $v\mapsto(1+\varepsilon)v$ has $\mu=-\varepsilon/2$ and changes $\ell$ by $-\varepsilon\ell$, as the formula predicts. A unit shear has $\mu=i/(2\pi)$ and the same pairing with $\Theta$ as $(i/\pi)\rho^{-2}\bar\Theta$, so the twist field is $t=\tfrac i2\,\mathrm{grad}\,\ell$. Hence the Riemannian area form is $\tfrac12\,d\ell\wedge d\tau$. McShane's identity gives $\int d\ell\,d\tau=\int_0^\infty 2\ell/(1+e^\ell)\,d\ell=\pi^2/6$ over the modular quotient, so the area is $\pi^2/12$. This agrees with Wolpert §5. Dividing by the hyperbolic area $\pi/3$ gives $\pi/4$.

**Equation (3).** Ahlfors–Weill gives the Beltrami coefficient $\mu(z)=-2y^2\varphi(\bar z)$ for a Schwarzian $\varphi$. This is consistent with the derivative $-\tfrac6\pi\int\mu(\zeta)(\zeta-z)^{-4}$ of the Bers embedding and the reproducing constant $12/\pi$. The Schwarzian therefore responds with factor $1/2$ to the dual differential. With coefficient one in the first variation this gives $|D_1D_2W[e,e]|=\tfrac12h_m$. Coefficient one also reproduces, with Nehari's bound $3/2$, the constants $3\pi|\chi|$ of Kojima–McShane and $3\sqrt{\pi(g-1)}$ of Schlenker.

One point stays open. Remark 15 of [arXiv:1503.07981](https://arxiv.org/abs/1503.07981) states the Hessian on a Bers slice as $1/8$ of the Weil–Petersson metric in a tensor normalization. I could not convert that convention unambiguously. The experiment excludes any other power of two in the final constant.

## Numerical checks

[angle_model.py](angle_model.py) implements the layered angle model of §6 from the draft alone, with SciPy and no code from `gauss_volume.c`.

| Check | Result | Files |
|:--|:--|:--|
| Model against `gv word` on four words | Agreement to 9 digits | [cut_check.py](cut_check.py) · [output](cut_check.txt) |
| Estimate (5) on 400 random draws of short words | $\max(P(uv)-P(u)-P(v))=3.77$, $\max(T-P)=3.63$, minimum 0, against $C=27.06$ | same |
| $T-P$ on six Gauss words of length 10 | 1.25 to 2.40 | [gauss_words.py](gauss_words.py) · [output](gauss_words.txt) |
| $2P$ against SnapPy for nine words, one of odd length | Agreement to $3\cdot10^{-11}$ for the link of determinant $q'$ | [link_check.py](link_check.py) · [output](link_check.txt) |
| $\mathrm{Lip}(Lf)\le\tfrac78\mathrm{Lip}(f)$ in §8 | Largest ratio 0.757 over 360 test functions. The analytic bound $5/8+1/4$ also checks. | [transfer_check.py](transfer_check.py) · [output](transfer_check.txt) |
| Control variate of §10, seeds 617 and 618 | $\beta=0.36990072$, variance 0.73484927 to 0.25688490, reduction 65.0% | [control_variate.py](control_variate.py) · [output](control_variate.txt) |

Draws with more than 70 layers were skipped in the test of (5). These are small samples that support the estimates and prove nothing.

```sh
gcc -O3 -march=native -o gv ../../experiments/issue-17-entropy-volume/gauss/gauss_volume.c -lm
python3 cut_check.py 400 ./gv
python3 gauss_words.py
python3 link_check.py
python3 transfer_check.py
python3 control_variate.py ./gv
```

Versions used: Python 3.13, NumPy 2.5.3, SciPy 1.18.1, SnapPy 3.3.2, spherogram 2.4.1.

## Correction to the SnapPy link check

`experiments/issue-17-entropy-volume/gauss/snappy_check.py` built the link as `RationalTangle(p, q').numerator_closure()` for $p/q'=[0;a_1+1,a_2,\ldots,a_k+1]$. That closure has determinant $p$, so the first digit was dropped. For the word $(1,1)$ it returns a non-hyperbolic link in place of the figure-eight knot. The link of determinant $q'$ is `RationalTangle(q', p).numerator_closure()`, which agrees with $2P$ in the table above. The older `verification/issue-17/snappy_check.py` already used that form.

| Digits | Samples | Mean $\mathrm{vol}-2T$ before | Mean after | Range after | Mean vol | Mean $\pi\ln q'$ |
|--:|--:|--:|--:|:--|--:|--:|
| 20 | 150 | −9.060 | −3.893 | −7.168 to −2.316 | 70.17 | 74.35 |
| 40 | 80 | −9.050 | −4.038 | −7.151 to −2.372 | 144.25 | 146.94 |

[Output of the corrected runs](snappy_link.txt). The mathematical statement is unaffected, since the difference is bounded in either case. Both Gauss READMEs now quote the corrected means.

## Not verified

- The continuity of $B$ in §3 when both endpoints move, beyond Corollary 4.7.
- §9, which was read as a sketch only.
- The conversion of conventions for (3) noted above. This is the first item to put to a specialist.
