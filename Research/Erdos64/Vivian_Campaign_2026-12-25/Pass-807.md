# Pass 807 — uniform superlinear balls at almost every root, without a quantitative power input

**Status: written variable-radius packing theorem conditional only on the separate explicit finite-test no_lines dependency of Pass 806 and its finite-margin/gcd inputs.** After the Pass 804 audit, Pass 712's explicit polynomial exponent and summable fixed-dyadic-scale estimate are not yet justified uniformly. The original user's fallback objective nevertheless survives in a stronger-than-linear form: an absolute unbounded multiplier of radius, simultaneously at **every completed sufficiently large radius of almost every root**. Crucially, this does not require summable decay of an unknown asymptotic error over dyadic scales. The new trick is to pack bad centers of different radii in one argument.

## 1. Input with absolute finite thresholds

Let H be an actual 2-connected true minimum, order n≤2N and at most d≤1 original low site. Use the uniform weak path theorem [Pass 806](Pass-806.md), proved from the finite-test no_lines statement. For every fixed γ>0 there is C_γ independent of n and N such that for m pairwise vertex-disjoint physical paths in H,
\[
  \sum_{i=1}^m |V(P_i)|\le \gamma n+C_\gamma(1+d+m+n/N)
                         \le \gamma n+C_\gamma(4+m).
 \tag{1}
\]
The path families qualify because H itself is 2-connected. This comparison requires neither the disputed uniform power saving from all_scale_paths nor the signed common-forest slope. The constants depend on the explicit finite-test thresholds supplied by no_lines for the chosen γ; they are unevaluated, not permitted to depend on N. If N is smaller than a fixed test threshold B in that proof, n/N pays n with the fixed coefficient B, as checked in Pass 806. No maximum-degree premise is used.

## 2. A variable-radius thin-center estimate

Fix a real A≥1 and exceptional fraction 0<λ<1. There is an absolute integer R=R(A,λ), independent of H and N, such that
\[
\boxed{ \left|\{v:\ \exists\ t\in\mathbb Z,\ R\le t\le\operatorname{ecc}(v),
                    \ |B_t(v)|\le A(t+1)\}\right|\le \lambda n. }
 \tag{2}
\]
The existential quantifier is across **all** completed radii, so (2) is not merely an estimate at one radius or over one dyadic annulus.

For each bad vertex v independently select one witnessed completed radius t(v)≥R with the indicated volume bound. Put \(r(v)=\lfloor t(v)/2\rfloor\). Among bad vertices choose a greedy maximal family of actual inner balls \(B_{r(v_i)}(v_i)\) by nonincreasing witnessed t, always removing all remaining bad candidates whose inner balls intersect the chosen ball. Because the graph is finite this terminates. The chosen inner balls are pairwise disjoint. Every excluded center u was removed by one with \(t(u)\le t(v_i)\) and intersecting inner ball, hence
\[
  \operatorname{dist}(u,v_i)\le r(u)+r(v_i)\le 2r(v_i)\le t(v_i).
\]
Thus the chosen **full** bad balls \(B_{t(v_i)}(v_i)\) cover all bad centers, including the selected ones. The full balls need not be disjoint; their sizes merely give an upper bound on the covered center count. In particular
\[
       |\mathrm{Bad}|\le\sum_i |B_{t(v_i)}(v_i)|
                      \le A\sum_i(t(v_i)+1).                  \tag{3}
\]

For every selected v_i take an actual shortest path from v_i to a site at distance r(v_i). This exists because t(v_i) is a completed radius. It stays within the selected inner ball. These paths are physically vertex-disjoint. Their total order and count are
\[
       S=\sum_i (r(v_i)+1),\qquad
       m\le \frac{2S}{R},\qquad
       t(v_i)+1\le 2(r(v_i)+1).
\]
Apply (1) to this actual mixed-radius family:
\[
  S\le \gamma n+4C_\gamma+\frac{2C_\gamma}{R}S.
\]
If R≥4C_γ, absorb the last term to obtain \(S\le2\gamma n+8C_\gamma\). If the bad set is nonempty, n≥R+1. Increase R so also \(R\ge8C_\gamma/\gamma\); then \(S\le3\gamma n\). From (3),
\[
       |\mathrm{Bad}|\le 2AS\le6 A\gamma n.
\]
Choose γ≤λ/(6A). This proves (2), including the case n<R where the bad set is empty. All cutoffs are chosen before the actual graph, through the finite-test constant at the chosen γ. Nothing depends on the unknown minimum N.

This is the ordinary greedy covering geometry with a crucial change from Pass 712: each center is allowed a **different** bad radius, and the disjoint paths have different lengths. In particular no union bound over all dyadic scales with an unknown non-summable asymptotic error is needed.

## 3. Simultaneous superlinear volume envelope

For any fixed \(0<\lambda<1\), choose multipliers \(A_j=2^j\) for j≥1 and exceptional fractions \(\lambda_j=\lambda 2^{-j}\). Use (2) with these constants, increasing the cutoffs R_j to be strictly increasing integers (and at least j). Define a graph-independent nondecreasing function
\[
 F_\lambda(t)=
 \max\big(\{1\}\cup\{2^j:R_j\le t\}\big),\qquad t\ge0 .
\]
Every R_j is finite, so \(F_\lambda(t)\to\infty\). The union of all exceptional sets for j≥1 has size at most \(\sum_j\lambda_j n=\lambda n\); no independence is required. Each of these events already concerns *every* large completed radius from its own cutoff onwards, not one designated scale. Consequently
\[
 \boxed{\begin{gathered}
 \text{At least }(1-\lambda)n\text{ roots }v\text{ satisfy}\\
 |B_t(v)|\ \ge (t+1)F_\lambda(t)
 \quad\text{simultaneously for every integer }0\le t\le\operatorname{ecc}(v).
 \end{gathered}}                                                \tag{4}
\]
For t before the first cutoff use the elementary geodesic lower bound |B_t(v)|≥t+1. For every later t, the largest eligible multiplier's event was excluded. This is a genuine **uniform superlinear local volume envelope** at almost every root, including every completed radius on a selected root, not merely a superlinear lower-order comparison for the entire graph.

If an ordinary low-degree root is needed, take λ<1/4 in an edge-minimized H: every vertex of degree≥4 has a neighbor of degree≤3 since no two high vertices are adjacent, and one low vertex has at most three high neighbors. At least n/4 vertices are low-degree, so one of the good roots has degree≤3. This last selection is optional; (4) itself requires no edge minimization.

### Order versus minimum radius

Let R_H be the actual graph radius (the minimum eccentricity). Every root has a completed radius at least R_H. Choosing a good root in (4) gives the absolute order envelope
\[
              \boxed{ n\ge (R_H+1)F_\lambda(R_H). }
\]
Unlike the trivial diameter/path bound, the multiplier tends unboundedly to infinity. Thus future improvements to a sufficiently large radius floor carry a rigorously superlinear order penalty even while the uniform power exponent remains disputed. No numerical evaluation of F_\lambda is claimed. Its growth may be arbitrarily slow with the currently known finite-test thresholds, so no particular polynomial, stretched exponential, or explicit numeric vertex-floor improvement follows.

Nor does a cumulative lower-volume envelope imply a fixed increment on successive radius blocks: a ball could grow early and then stall above the lower envelope. A proof of \(|B_{r+k}|\ge(1+\epsilon)|B_r|\) uniformly at every relevant scale is still missing. Unrestricted #64 remains open, and its numerical radius floor remains six.

## 4. Why this resolves a distinct quantitative-audit problem

In Pass 712 the power bound on separated paths yields a summable fraction of bad centers over dyadic radii. Replacing that power by the weak finite-test path bound at **fixed scales**, then summing those unknown errors, would be unjustified: their decay could be slower than any summable series on dyadic radius indices. Equation (2) avoids this entirely by selecting different witnessed bad radii and charging one disjoint geodesic family. It supplies a simultaneous superlinear fallback from the qualified, non-power estimates without pretending to restore the former polynomial exponent.

The only analytic path input here is Pass 806's explicit finite-test version. The greedy selection, mixed-radius cover, literal geodesic packing and final growing envelope use no signed menus, external returns, small-order graph census, branching or degree restriction. This is compatible with the user's priority to obtain generalized mathematical radial growth rather than brute-force floors. No unsupported quantitative rate is inserted.

## 5. Deterministic geometric controls

check_pass_807.js constructs 540 connected synthetic line-like, cycle, tree, hub and chorded-chain graphs with 57,042 sites. It chooses potentially different bad radii and checks the cover of 39,818 bad-center occurrences by 3,987 disjoint selected inner balls, 35,831 removed intersecting candidates, actual geodesics covering 26,727 sites, and the weighted mixed-radius bound. Maximum selected completed radius 199, 1,328 distinct-radius occurrences across selected families. Every geometric check passes. The synthetic hosts are not assumed dyadic-free; this tests the covering argument only, not the finite-test analytic theorem. No external scripts executed or end-to-end Lean proof claimed.
