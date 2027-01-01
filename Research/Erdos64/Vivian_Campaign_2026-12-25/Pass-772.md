# Pass 772 — Forty-bit full-band threshold by an exact arithmetic base and improved exponent

1 January 2027 UTC. **Open.** [Pass 771](Pass-771.md) gave a sublinear bound for retained parallel contacts in arbitrarily large same-band triangle cells, proving fixed expansion for \(P\ge2^{88}\). Here a small arithmetic recurrence on interval widths (not a graph census) improves the universal line-set exponent from \(17/40\) to \(21/50\) and its constant from 8 to 6/5. The full same-band expansion theorem, with arbitrary reconnections, now holds for **\(P\ge2^{40}\)**, and the expansion constant is explicit. This is a reduction by 48 powers of two in the conservative band threshold.

## 1. An exact finite base for the line-set theorem

As in Pass 771, an admissible finite set of integers T has the property that every distinct difference plus two avoids all real dyadic bands \([2D/3,D]\). Put \(W=\operatorname{diam}(T)+2\), and let F(w) be the following monotone integer upper bound on the cardinality of every admissible set of width W≤w.

For w<2 set zero; at w=2 set one. If w itself is forbidden, set \(F(w)=F(w-1)\), since integer widths of nonsingleton sets must be allowed. In the small bands \(P<16\) use \(F(w)\le\lfloor2(w-2)/15\rfloor+2\) as the assigned conservative base. The proof in Pass 771 was that any two consecutive coordinate gaps have sum at least fifteen. All these small assigned values are retained as upper bounds, not assertions of exact optima.

For an allowed w in a band \(P<w<4P/3\), \(P\ge16\), use the exact left/middle/right cluster decomposition of Pass 771. If the true width equals w and no middle cluster exists, the child widths (including their additive two) are integers \(x,z\ge2\) with \(x+z<w-P+4\), i.e. \(x+z\le w-P+3\). This is the strict left-right diameter inequality of that proof before dropping the actual parent span.

If all three child clusters exist with widths \(x,y,z\), then
\[
 x+y<P/6+4,\quad y+z<P/6+4,\quad x+y+z<w-P+8 .
\]
All child widths are genuinely smaller than w. Hence \(F(w)\) can be chosen to be the maximum of:
* \(F(w-1)\);
* every \(F(x)+F(z)\) under the two-child constraint;
* every \(F(x)+F(y)+F(z)\) under the three-child constraints.

Everything here is an upper bound: a combination of widths might not correspond to any realizable geometry, which only makes the bound more conservative. In the implementation, monotonicity allows saturation of the sum constraint in a pair when feasible. For the three-child branch fix y, put \(B=\lceil P/6+4\rceil-1\), cap each outer width by \(B-y\), and enumerate pairs of widths with sum \(\min(2(B-y),w-P+7-y)\). Compare all their values. This is exact upper-bound arithmetic. It tests no candidate graph or coordinate-set realization.

The [arithmetic replay](check_pass_772.js) evaluates every integer w from 2 through 4096 and verifies, by exact integer comparison,
\[
                  (5F(w))^{50}\le6^{50}w^{21}.
\]
This certifies the base bound \(F(w)\le(6/5)w^{21/50}\) through every base width. The bound is not dependent on a sampling of line sets.

## 2. Improved analytic exponent

We now prove the same bound for every W independent of order or diameter:
\[
                      \boxed{|T|\le(6/5) W^{21/50}.}         \tag{1}
\]
Proceed by induction on integer W. The previous paragraph supplies all base widths. For W>4096, the dyadic band base P is at least 4096. Retain the exact child-cluster inequalities of Pass 771, and write \(\alpha=21/50\).

If the middle cluster is absent,
\[
 \sum W_i^\alpha\le 2^{1-\alpha}(P/3+4)^\alpha
                       <P^\alpha<W^\alpha.
\]
At the worst scale P=4096 the exact fiftieth-power inequality is
\[
                   2^{29}(4096+12)^{21}<(3\cdot4096)^{21}.
\]
It holds by integer arithmetic and improves thereafter.

If there are three clusters, put \(T_0=\sum_i W_i\), \(B_0=P/6+4\). The same Cauchy-Schwarz bound as Pass 771 gives \(\sum\sqrt{W_i}\le\sqrt{5B_0}\). Combine
\[
 \sum_i W_i^\alpha
    \le \min\{3^{1-\alpha}T_0^\alpha,\ 3^{1-2\alpha}(5B_0)^\alpha\},
 \qquad W>P+T_0-8 .
\]
The first ratio relative to \((P+T_0-8)^\alpha\) increases, and the second decreases. Their crossing is \(T_*=5B_0/3\); the worst ratio is bounded by
\[
 3^{29/50}\left(\frac{5P+120}{23P-24}\right)^{21/50}.
\]
It decreases in P. At P=4096 the exact fiftieth-power ratio is less than one, verified by
\[
              3^{29}(5\cdot4096+120)^{21}
                          <(23\cdot4096-24)^{21}.
\]
Thus \(\sum W_i^\alpha \le W^\alpha\). Multiplication by the common 6/5 base constant and induction on strictly smaller cluster widths completes (1). The finite base is needed only because the improved exponent has a smaller asymptotic contraction margin (about 0.998813 in the three-cluster case at the initial scale). No enumeration of arbitrary graphs, coordinate sets, or large-diameter intervals is involved.

## 3. Sharper parallel multiplicity and full-band bound

Use the same physical triangle-cell model as Pass 771, with all common-band cycle lengths \(P<L<4P/3\), compatible interval sampling, and arbitrary intercell port multiplicity. The actual increasing/decreasing subsequence proof still holds: order the retained parallel pairs by one coordinate, and in a monotone subsequence use x+y or x−y. Every pair of its new coordinates has its difference plus two equal to a genuine short-short two-cell Q-cycle length, hence the line set is admissible.

For \(P\ge128\), the range width of such a subsequence is at most \(8P/7+2\le7P/6\). By (1) and the product bound for increasing/decreasing lengths, the retained parallel multiplicity m satisfies
\[
                m\le(6/5)^2(7P/6)^{21/25}
                   \le\boxed{(42/25)P^{21/25}}.             \tag{2}
\]
This stronger exponent/constant combination substantially lowers the explicit onset of the general full-band expansion theorem.

For \(P\ge2^{40}\), \(P^{4/25}>64\), so \(B=(42/25)P^{21/25}\le (21/800)P\). Retain all actual contacts by the same independent cyclic-interval sampling, then choose one representative per retained cell pair. Its compatible simple contact graph has only triangle cycles by Pass 769, so the original retained contact count is at most \((3/2)B(k-1)\). With marginal retention probability at least 9/49 this bounds all actual intercell ports by
\[
                        \sum_i p_i\le (49/3)B(k-1).
\]
The private distance-two power-eight arc packing remains exactly the same as in Pass 771. Write \(s=|S|\), \(u=3\sum_i L_i\). At true minima its boundary charge gives
\[
\begin{aligned}
 10s &\ge \tfrac12\sum_i L_i-\tfrac{49}{3}B(k-1)-1\\
     &\ge \left(\tfrac12-\tfrac{49B}{3P}\right)\sum_i L_i
      \ge \frac{57}{800}\sum_i L_i .
\end{aligned}
\]
The dropped positive end constant covers the one possible degree defect. Consequently for the whole range of common bands \(P\ge2^{40}\),
\[
                     \boxed{|N_H[U]|\ge(1+57/24000)|U|
                                         \ > (1+1/425)|U|.}
\]
This has no upper cell-size bound, no maximum exterior degree restriction and no restriction on actual parallel contacts or port distances. Larger P gives a better coefficient through (2); the earlier stronger numerical estimate from Pass 771 is still valid at its own larger threshold.

The same structural limitation remains: this is a full same-band cell tiling theorem, not a classification of all slowly growing regions or a result for arbitrary mixed bands. Nevertheless the onset scale has dropped from \(2^{88}\) to \(2^{40}\) using exact low-scale arithmetic plus a rigorous asymptotic contraction, not by comparing random graph samples.

[Control and arithmetic DP](check_pass_772.js), [receipt](check_pass_772.txt): every base integer width through 4096, exact rational contraction inequalities and boundary arithmetic. No graph-order search, new radius-floor bound or unrestricted expansion/closure. Native Dot compute only.
