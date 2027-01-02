# An exponential bound on the greatest clean price

2 January 2027 UTC. We strengthen [MarkedClean](MarkedClean.md) using only its terminal comparison, decomposition and fork arguments and [RigidFans](RigidFans.md). No new asymptotic input is needed.

## 1. Rate

Under the exact hypotheses of MarkedClean §1, with k different prices, at most d exceptional open vertices and either or both poles possibly blocked, the longest price m satisfies
\[
                      \boxed{m\le 2^{10000k}(d+1)^{100}.}       \tag{1}
\]
In particular \(\ln(2+m)=O(k+\ln(2+d))\). The constants here prioritize straightforward induction.

Write \(A=2^{10000}\). The case \(k=1\) was proved with the smaller bound \(10^{12}(d+2)^3\) in [MarkedClean §2](MarkedClean.md#2-one-price). Assume \(k\ge2\) and (1) at every smaller cardinality and every d. Put
\[
                       D=2^{-2000}A^k(d+1)^{100}.
\]

## 2. Charging the real children on one path

At a node of cardinality k, consider any one opening route on the skeleton, possibly with one link forbidden. Suppose the used children all have cardinalities \(k_i<k\). On these **same** children we can vary prices independently, with true terminal lengths from the parent. Hence
\[
                         \sum_i(k_i-1)\le k-1.                  \tag{2}
\]
For the nonconstant children this gives
\[
                 \sum_{i:k_i>1} A^{k_i}\le 3 A^{k-1}.
\]
Indeed for \(k=2\) the sum is empty. Otherwise with positive increments of sum at most \(k-1\) and cap \(k-2\), concentrating the increments increases the sum. Equivalently merge any two whose sum is at most \(k-2\) (their new exponential pays both), and otherwise move mass up to the cap. The upper bound \(A^{k-1}+A^2\) suffices.

Write \(d_i\) for the exceptions internal to each link. Their sum is at most d. Thus the total maximum of all nonconstant links on the route is at most \(3 A^{k-1}(d+1)^{100}\). Constant links containing an exception or incident to a blocked terminal contribute at most \(10^{16}(d+1)^3\) by the one-price bound, since their count is at most \(d+2\) and their open exceptions are disjoint. These bounds charge W in RigidFans §2. The remaining constant links are actual paths of at most three steps.

At a series node without a saturated child the remaining constant runs together cost at most \(3(k+2d+4)\), including breaks at exceptional joins. At a parallel node without such a child take just the greatest alternative. At a rigid node with no such child use RigidFans (1) with u equal to the full maximum. In every case the maximum is at most D, since
\[
 12 A^{k-1}(d+1)^{100}+4\cdot10^{16}(d+1)^3+
                  10^{45}(k+d+10)^{40}+3(k+2d+4)< D .
\]
For example \(k+d+10\le (k+10)(d+1)\), and even \(2^{1000k}\) dominates the entire numerical polynomial coefficient for \(k\ge2\).

Following saturations as in CleanPrices §4 now gives width at most D throughout. If a rigid maximum is above \(2D\), delete the unique saturated link. The bypass rule there gives \(u\ge m/2\), and all its used children have smaller cardinality. The preceding calculation applies to the remaining longest price by RigidFans §2. This contradicts \(u>D\). Thus all rigid maxima are at most \(2D\).

## 3. No repeated multiplication for the exceptional vertices

The two flanks at any saturated series step are individually constant-price networks, including their series joins, so by the one-price bound together they cost at most
\[
                          U=2\cdot10^{12}(d+2)^3 .
\]
We count an empty flank as zero. In particular \((d+4)U<D\). The large fork argument of MarkedClean §4 applies at maximum above \(5D\). Each alternative has a continuing saturated parallel grandchild and together the two movements cost at most U. One can descend through the branch with fewest internal exceptions until none remain within at most \(d+1\) steps. If at any point the maximum was at most \(5D\) the desired bound already follows. Entering from an initial series root costs at most one more U. At zero internal exceptions, two blocked poles reduce to at most one by one more step, or one has already stopped at small maximum.

For clarity put \(D_0=2^{-2000}A^k\), the value of D with zero exceptions. When there are no blocked poles or exceptions and the maximum is above \(5D_0\), the clean degree argument of CleanPrices §5 forces exactly two branches with both movements positive and at most three. The at-most-two-bivalents estimate there is below \(5D_0\). Use ForkDepth with price parameter \(5D_0+10\) to bound such a parallel root by \(10^{18}(5D_0+11)<10^{20}D_0\). The argument is local to all descendants. Their decrement sets are identical at every continuing step and have width at most \(D_0\).

For one blocked pole and no internal exceptions a parallel maximum \(m'>10^{24}D_0\) is impossible. As in MarkedClean §4, down to the first maximum at most a power in \([m'/4,m'/2]\), both continuing branches at each split must keep the blocked pole. Otherwise the preceding clean bound would apply to a new clean grandchild losing at most U, here evaluated at zero exceptions. Thus all movement is on the unblocked side. The one-sided mark test of MarkedClean §2 gives the contradiction.

The maximum originally considered is therefore at most \(5D+10^{24}D_0+(d+4)U<A^k(d+1)^{100}\). This proves (1).
