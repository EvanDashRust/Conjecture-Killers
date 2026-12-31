# Half prefixes with long bare spacers and arbitrary shared receivers

31 December 2026 UTC. This extends [width prefix §7](width_prefix_half.md#7-application-to-individual-slot-arms-at-repeated-labels). The key calculation is a three-reflection test in which **the other two stations' spacer costs cancel**. Those costs need not be sublinear and can be incomparable with a station's local spacing.

## 1. Terminal-path scope

Take the [lowest macroscopic opening of a width failure](width_rank_budget.md#4-consequence-for-a-hypothetical-width-failure), with common circumference scale M and common starting width \(w=o(M)\). For any simple logical path P in this opening use private logical arms from distinct starts on P to actual labels disjoint from the starts. An arm uses no P edge, meets P only at its designated ends, and its supports meet the others only at repeated labels. Assume there are \(o(M)\) off-P labels. There is **no** sparseness hypothesis on the on-P labels. Each arm can have an arbitrary number of logical steps. Write
\[
         \lambda_i=\#\{\text{bare steps}\},\quad
         b_i=\sum_{\text{nonbare steps }e}p_e,\quad
         p_i=\lambda_i+b_i
\]
on it, with all options on the whole slots available. Fix any \(\theta<1/2\) with \(\theta\ge0\).

**Claim.** For each fixed \(c>0\) only \(o(M)\) arms have both
\[
                    p_i\ge cM,\qquad \lambda_i\le\theta b_i.   \tag{1}
\]
No upper cutoff on individual slot prices is required. This includes all arms with \(b_i/M\to\infty\), since every simple logical path has \(O(M)\) steps. An arm could consist of one large slot and a long bare approach, with its total price well above the common circumference scale.

## 2. Adding the nonbare prefixes

Use the full price menu \(A_i\) from the nonbare steps of an arm, **without** its bare spacer. For any cutoffs t of size \(O(M)\) satisfying \(1\le t\le b_i\), we have uniformly
\[
                          |A_i\cap[1,t]|\ge t/2-o(M).          \tag{2}
\]
This does not assert that the sum on an arbitrary arm embeds into the original terminal menu. Use [width rank (2)](width_rank_budget.md#2-a-uniform-logical-path-consequence-without-enclosing-the-root): all nonbare steps of maximum at most w cost \(O(w)\) in total, and there are only boundedly many remaining ones. Freeze the first set at their minima. Each remaining slot has minimum \(o(M)\) by [the minimum check](width_prefix_half.md#7-application-to-individual-slot-arms-at-repeated-labels), and each one's own width is at most w by individual inclusion. Its maximum is at most \(O(M\log^C(2M))\) and its own logical scale is \(o(M)\).

It suffices to check t bounded below by a positive multiple of M along a subsequence. The summed true minima are then below t, so assign targets to the remaining slots between their minima and maxima, totaling t after paying the frozen terms. Targets \(o(M)\) may be paid at a minimum at a loss of \(o(M)\) in the count. For each other target use [the prefix theorem](width_prefix_half.md#1-statement), since it is comparable with M. Pass to subsequences for the bounded number of ratios as necessary. Add the counts minus one by integer sumset addition and restore the fixed terms. These choices on a single simple arm are independent. This proves (2) without a common maximum for the menus being added.

## 3. The restored orientations

Assume \(\Omega(M)\) stations satisfy (1). Only boundedly many labels need be considered, after dropping \(o(M)\) stations. The argument in [width prefix §7](width_prefix_half.md#7-application-to-individual-slot-arms-at-repeated-labels) works here directly: take one ear per on-path label and one pair per off-path label with at least two retained arms. Each such ear costs at least w in clipped nonbare price since \(b_i\ge cM/(1+\theta)\). Disjoint spans and the two orders at each stabbing point give a bounded count. The other off-path labels cost \(o(M)\) stations. Thus choose a fixed label per graph and one side of it when it lies on P, retaining \(\Omega(M)\) starts. Use the actual P realization at minima; the coordinates \(x_i\) on it are distinct integers in an interval of length \(O(M)\). Write \(i<j\) in this order. For any pair, every price in
\[
                   A_i+A_j+\lambda_i+\lambda_j+x_j-x_i        \tag{3}
\]
is a true simple cycle length. When the common label lies on P it is outside the intervening segment.

There exists a dyadic D, comparable with M, and a further set of \(\Omega(M)\) starts such that on every pair
\[
    \delta M\ \le\ R_{ij}=D-\lambda_i-\lambda_j-(x_j-x_i)
                                \ \le\ \min(b_i,b_j),           \tag{4}
\]
for some fixed \(\delta>0\). To verify this write \(b_i\ge c'M,\ \lambda_i\le C_0M\), with \(c'=c/(1+\theta)\). Choose a small fixed \(\sigma>0\) such that
\[
                            12\sigma <(1-2\theta)c'.
\]
Group by windows of length \(\sigma M\) in both \(x_i\) and \(\lambda_i\). There are boundedly many groups and no upper bound on \(b_i\) is needed. In a largest group put \(l=\min_i\lambda_i\) and \(b=\min_i b_i\), so \(l\le\theta b\). Take D the least power at least \(2l+5\sigma M\). Then \(D<4l+10\sigma M\). The lower bound in (4) holds with \(2\sigma\); the upper follows from \(D-2l<2l+10\sigma M\le b\). These powers exceed four eventually.

## 4. Three reflections remove the unequal spacers

For \(i<j\), on the entire integer interval \([1,R_{ij}-1]\), membership in \(A_i\) is complementary to membership at \(R_{ij}-s\) in \(A_j\), outside \(o(M)\) exceptions uniformly. The two memberships never occur together by (3), and the two counts on this interval sum to at least its length minus \(o(M)\) by (2) and (4).

Fix the first and last indices i,k of the selected group. For each intermediate j put
\[
             c_j=D/2-\lambda_i-(x_j-x_i).
\]
For any integer \(|e|\le\sigma M/4\) the successive reflections through pair sums \(R_{ij}, R_{jk}, R_{ik}\) are
\[
 \begin{aligned}
      c_j+e
         &\longmapsto D/2-\lambda_j-e\\
         &\longmapsto D/2-\lambda_k-(x_k-x_j)+e\\
         &\longmapsto c_j-e .
 \end{aligned}
\]
Every argument is positive for large M, since \(D/2\ge l+5\sigma M/2\), and each of the displayed pair sums is exact. Thus each comparison is in its tested interval. Each argument varies with slope one or minus one in e, so the exceptional e at the three steps total \(o(M)\) for each j. The single sign of membership in \(A_i\) must reverse between \(c_j+e\) and \(c_j-e\) for all other e. The spacers at j and k have disappeared from both the resulting center and the tested distances.

There are \(\Omega(M)\) distinct such centers in an interval of length \(\sigma M\). Restrict to a subinterval of length at most \(\sigma M/8\) with \(\Omega(M)\) centers. The three-midpoint count of [width prefix §2](width_prefix_half.md#2-an-observation-on-a-single-row) is impossible, since at each center only \(o(M)\) of the positive tested distances have equal membership. This proves (1).

The conclusion also holds when the bare spacers consist of any independently fixed physical paths, provided the arm choices still have the privacy of §1, the spacers cost \(O(M)\), and the same arbitrary-path and label counts apply to their projected routes. It does not license an unrelated return passing through another selected support. The threshold in (1) is sufficient for fitting a single common dyadic into (4). There is no assertion here that failure beyond that threshold is possible.
