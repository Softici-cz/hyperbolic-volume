# Fixed-denominator fluctuations of two-bridge volume: candidate extension

**Status (23 December 2026): AI-assisted proposal for independent verification, not an accepted proof.** This note starts from [draft 3, fe5a82a](https://github.com/Softici-cz/hyperbolic-volume/blob/fe5a82a986a2d4aadb5df1343d983477318f8420/research/gauss-volume-review.tex), specifically the cut estimate (5), §7 and §§8–9. It leaves the main draft, mean constant conjecture and Hessian issue #3 unchanged.

## 1. New arithmetic input and precise target

Kim and Lee, [*Fixed Denominator Central Limit Theorems*, arXiv:2612.32020v1](https://arxiv.org/abs/2612.32020v1) (19 December 2026; [PDF](https://arxiv.org/pdf/2612.32020v1)), establish the fixed-denominator CLT for continued-fraction length and bounded Lipschitz additive costs (Theorem A). In particular, Theorem D (§3.6 in the numbering of the results, Theorem 3.6), §4.3 / Theorem 4.4 and Remark 4.5, and Lemma 6.1 / Proposition 6.2 provide a possible route for the nonadditive volume functional. **Theorem A does not itself cover hyperbolic volume.** The suggested extension uses the proof mechanism, not a direct application of the theorem.

Fix an integer \(Q\), take \(A\) uniformly from \(1\le A<Q\) with \(\gcd(A,Q)=1\), and use the same two-bridge link convention \(Q/A\) and multiplicities as draft 3 §7. Let \(U_Q\) be its complement volume (zero in nonhyperbolic cases). Write

$$
L_0=\frac{\pi^2}{12\log 2},\qquad b=\frac{2V_G}{L_0},
$$

where \(V_G\) is the as-yet unspecified Gauss mean bundle volume per digit. Let \(\Sigma\) be the proposed fixed-digit covariance rate for \((T_k,\log q_k)\) in §8. The candidate conclusion is

$$
\frac{U_Q-b\log Q}{\sqrt{\log Q}}
\ \Rightarrow\ N(0,\sigma_Q^2),\qquad
\frac{\operatorname{Var}(U_Q)}{\log Q}\longrightarrow\sigma_Q^2,
\quad
\sigma_Q^2=\frac{(2,-b)\Sigma(2,-b)^\top}{L_0}.
$$

Here the subscript \(Q\) on \(\sigma_Q^2\) names the fixed-denominator regime, not dependence on a finite \(Q\). If §§8–9 establish positive definite \(\Sigma\), this coefficient is positive. The variance assertion requires more than the distributional limit; see §5 below. It does **not** require \(V_G=\pi^3/(24\log 2)\). Setting \(b=\pi\) would require the mean conjecture. The number 2.7549 in [the variance study](https://github.com/Softici-cz/hyperbolic-volume/blob/24072d0022d057424e3725c50d77fec01c74e78b/experiments/issue-17-entropy-volume/gauss/VARIANCE.md) is a numerical projection at \(b=\pi\), not a new fixed-denominator observation or a certified constant.

## 2. Deterministic two-ended split

Use \(P(w)\) for draft 3's open-chain volume (half the corresponding link volume when exterior digits are increased by one), with \(P(\varnothing)=P(a)=0\), and \(C\) the cut constant in (5). In particular, \(0\le P(uv)-P(u)-P(v)\le C\) and \(P(w)\le D|w|\), \(D=v_3+v_8\).

- Let \(w\) be the canonical positive continued-fraction digit word of \(A/Q\). If its length is odd, replace its last digit \(a\ge2\) by \(a-1,1\) to make an even word \(e\). The reverse word \(e^{\mathrm{rev}}\) represents \(B/Q\), where \(AB\equiv-1\pmod Q\).
- For a real or rational \(x\), let \(w_R(x)\) be its canonical prefix stopped at the last convergent denominator \(q_i\le R\) (the empty prefix has \(q_0=1\)); put \(P_R(x)=P(w_R(x))\). Lemma 6.1 gives a left and right stopped prefix of \(e\) and \(e^{\mathrm{rev}}\) at \(R=\sqrt Q\) with no overlap and at most one omitted central digit. The parity and reverse-canonical corrections preserve both stopped prefixes for \(Q\ge5\); the affected penultimate denominators exceed \(\sqrt Q\), as in Proposition 6.2.
- \(P\) is invariant under reversal by reflecting the angle chain and exchanging the two hinge angles; the non-hinge triple and flat boundary parameters stay unchanged. Applying (5) at the two cuts and using \(P\) of a singleton \(=0\) gives \(P(e)=P_{\sqrt Q}(A/Q)+P_{\sqrt Q}(B/Q)+O(C)\), with a uniform defect at most \(2C\).
- Draft 3 §7 folds \(A/Q>1/2\) to \(1-A/Q\), preserving link volume by reflection. Its digit change \([0;1,a_2,\ldots]\mapsto[0;a_2+1,\ldots]\) affects at most the initial two digits; the end adjustments for the link affect at most two singletons. The parity change at the other end also has a uniformly bounded price. For each edit split off the affected word, use (5), and bound the short piece by \(D\) times its length (or by (5) and the singleton identity). For words of length one or two the same bound follows directly. Thus no CLT for a conditioned half-population is needed.

Combining, for the full reduced-numerator population:

$$
U_Q = 2P_{\sqrt Q}(A/Q)+2P_{\sqrt Q}(B/Q)+O(1).
\tag{FD1}
$$

The uniform error is independent of \(Q\) and of digit size. Check (FD1) against the exact Schubert/link convention and reversal rule, not just against the digit arithmetic.

## 3. Short cutoffs and arithmetic decorrelation

For \(R=Q^{\theta/2}\), \(0<\theta<1\), the stopped-word cells in Kim–Lee Lemma 4.3 have only \(O(R^2)\) rational boundaries, with denominator at most \(2R\). On each cell \(P_R\) is constant. At a boundary the two stopped words share their initial segment and differ in a bounded number of terminal entries. By (5) and the per-digit bound, jumps of \(P_R\) are uniformly bounded, including at the boundary's canonical value. Endpoints of the circle can be assigned zero. In particular \(\operatorname{Var}_{\mathrm{tot}}(P_R)=O(R^2)\) (here total variation of a function, not statistical variance).

For any fixed real \(u\), apply Theorem D, with \(N=1\), to the exponentials of the two centered and normalized costs \(2P_R-b\log R\). They have sup norm one and total variation \(O(R^2)\), so the joint characteristic function factors up to \(o(1)\). This is an asymptotic independence assertion at **strictly shorter** cutoffs, not at \(\sqrt Q\).

For the marginal laws and removal of the cutoff, adapt the actual coupling in §4.3, rather than citing Theorem 4.4 as a theorem about \(P\). On its good event, \(|x_Q-U|\le H/Q\), where \(U\) is uniform on \((0,1)\), \(\log H=O((\log Q)^{1/3})\). At the reduced cutoff \(R/H\), the coupled interval crosses at most one boundary (uniform jump \(O(1)\)). Restoring \(R\) adds \(O(1+\log H)\) digits by the continuant growth bound; (5) and \(P(w)\le D|w|\) bound the change in \(P\) by \(O(1+\log H)\). Thus the absolute error divided by \(\sqrt{\log Q}\) tends to zero on the good event, for both \(R=Q^{\theta/2}\) and \(R=\sqrt Q\) on the same pair. The exceptional probability is \(O((\log Q)^{-8})\). Apply separately to \(A/Q\) and \(B/Q\), preserving their joint rational distribution; the continuous partners need not be independent.

## 4. Random time and candidate Gaussian law

Under Gauss measure define

$$
F_n=2P(a_1,\ldots,a_n)-b\log q_n,\qquad
s_b^2=(2,-b)\Sigma(2,-b)^\top .
$$

Since \(bL_0=2V_G\), \(F_n\) is centered up to a bounded expectation by the defect estimate. Draft (8), **if valid for this scalar functional**, gives \(F_j=M_j^{(n)}+O(1)\) uniformly over \(j\le n\), with bounded conditional second and fourth moments of its martingale increments (use the log-digit moment bound). Consequently deterministic windows of length \(h\) have a centered-increment maximum of \(L^2\) size \(O(\sqrt h+1)\), by Doob's inequality applied to (8). The analogous fourth-moment maximum through length \(n\) is \(O(n^2)\) for the fourth moment.

Let \(n_R\) denote the stopping index in §2. By Lévy's law \(n_R/(\log R)\to1/L_0\) almost surely for continuous Gauss or Lebesgue input. Replace \(n_R\) by \(\lfloor\log R/L_0\rfloor\) in the centered \(F\) process: restrict to a deterministic window of radius \(\delta\log R\) about that index, bound the increment maximum as above, and let \(\delta\downarrow0\) after \(R\to\infty\). The complement has probability tending to zero. The same argument can be made in \(L^2\) using the fourth maximum and Cauchy–Schwarz. This is not a direct substitution of a random time into a scalar CLT.

The overshoot satisfies \(0\le\log R-\log q_{n_R}\le\log(a_{n_R+1}+1)\). The deterministic Fibonacci upper bound \(n_R=O(1+\log R)\) and exponentially decaying log-digit tails give \(\|\log R-\log q_{n_R}\|_4=O(1+\log\log R)\); the overshoot is negligible on the \(\sqrt{\log R}\) scale. Hence \(2P_R-b\log R=F_{n_R}+b(\log q_{n_R}-\log R)\) has the proposed CLT and the fourth-moment bound. For Lebesgue input, the moment bounds follow from its bounded density relative to Gauss. For the distributional limit, discard an initial fixed number of digits, use the bounded concatenation defect for \(P\) and \(\log q\), then let that initial length tend to infinity using §8's relative-density mixing; the discarded contribution is negligible on the CLT scale. This last change of starting law should be checked explicitly.

In particular each continuous stopped cost at \(R=Q^{\theta/2}\), divided by \(\sqrt{\log Q}\), has asymptotic variance \(\theta s_b^2/(2L_0)\). The coupling of §3 transfers the marginal laws to the two rational coordinates, and Theorem D makes their shorter-cutoff limits independent. Their sum has variance \(\theta s_b^2/L_0\).

To go from \(\theta\) to 1 use the *same* coupling at both cutoffs. The difference of the two centered continuous costs is bounded by the maximum centered increments between deterministic times within \(o(\log Q)\) of \(\theta\log Q/(2L_0)\) and \(\log Q/(2L_0)\), plus the two overshoots. Doob's bound and the LLN (with a fourth-moment bound on the complement) make the normalized difference small in probability, indeed in \(L^2\), as \(Q\to\infty\) followed by \(\theta\uparrow1\). Apply this to both marginal coordinates; no independence at the full cutoff is assumed. By (FD1) this suggests the stated Gaussian law with variance \(s_b^2/L_0\).

## 5. Separate second-moment obligation

For actual convergence of \(\operatorname{Var}(U_Q)/\log Q\), establish uniform integrability of the squares. One route:

1. Under continuous input the deterministic bound on the number of digits and the fourth-moment maximal bound above give \(\mathbb E|2P_R-b\log R|^4=O((\log Q)^2)\) at \(R\le\sqrt Q\) in the stated cutoff range. The overshoot has the log-log moment bound.
2. On the good coupling event the rational/continuous difference is \(O(1+\log H)=o(\sqrt{\log Q})\); on the complement the rational centered cost is deterministically \(O(1+\log Q)\) and the probability is \(O((\log Q)^{-8})\). This gives bounded fourth moments for the **normalized rational** costs.
3. By (FD1) and the sum inequality, the normalized full volume statistic has bounded fourth moments. Thus its first two moments would converge along with its distribution. The actual variance coefficient, not just a Gaussian-in-law coefficient, then follows.

All of these steps need separate verification. The arithmetic preprint is recent and its results are used as supplied, not independently proved here.

## 6. Reproduction and reviewer checklist

Run the exact integer arithmetic fixture from the repository root:

    node verification/fixed-denominator/check-split.js

It checks all reduced fractions for denominators 5–1000, both parities, the reversed numerator identity, canonical prefix invariance, the lower-half reflection and the split gap. Output (executed independently in JavaScript):

    {"denominators":"5..1000","fractions":304186,"gaps":[41008,263178],"odd":152093,"reverseNoncanonical":152093,"fold":152093}

This is **not** a volume solver or an empirical CLT test.

**Argument review (independent of this fixture):**
- Confirm the uniform geometric defect and the actual link convention in (FD1), including odd, singleton and reflected cases.
- Prove the stopped-word jump bound and the coupling restoration for the nonadditive \(P\); check the cited arithmetic hypotheses.
- Verify the random-time replacement from (8), the starting-law transfer, and full-cutoff increment bound. Review the fourth-moment argument separately for variance convergence.
- Derive the coefficient from the two half cutoffs without imposing \(b=\pi\); check all factors of 2 and \(L_0\). Record any gap and which conclusion it affects.

**Computation review:**
- Independently reproduce the integer split fixture; compare actual volume splits with the existing geometric solver on predeclared small denominators, including near-cut boundary cases. Check the same calculation as the production experiment.
- If testing the statistical prediction, sample reduced numerators at several fixed denominators (including composites), use direct two-bridge volumes, and report denominator-specific sample sizes, exclusions, mean and variance/\(\log Q\) with appropriate uncertainty. Keep distinct denominator families and methods separate; do not pool variable-denominator draws and call it a fixed-denominator result.
- Treat 2.7549 as an existing projected benchmark, not a target to fit. Compare the observed coefficient to an independently estimated \(\Sigma\) and \(b\), with uncertainty. Distinguish finite-window numerical effects, the volume cap, and actual fixed-denominator convergence.

No new volume measurements, proof of the \(\pi/4\) mean, normalization verdict, or human peer review is claimed here.
