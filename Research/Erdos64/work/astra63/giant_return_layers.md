# Quadratic price layers in the large-slot matching bound

31 December 2026 UTC. This improves the single logarithm of [minimum giant matching §10](minimum_giant_matching.md#10-a-logarithmic-bill-for-every-occurrence-of-a-large-slot) to a double logarithm. The marked-slot condition is the one that licenses the marked-path transversal. An aggregate nonbare bill also suffices for the counting version.

## 1. Result

Use the original notation \(p,d,H\) of [minimum pressure](all_minimum_pressure.md), including a real closing path of price \(\ell=o(H)\) at the original X, with \(d=o(H)\). Take a matching of returns on the minimizing tree as in [minimum giant matching §1](minimum_giant_matching.md#1-statement), with no margin hypothesis. Let \(q_i\) be the total maximum of return i. Let \(b_i\ge H\) be either one slot maximum in this return, or the sum of the maxima of its nonbare slots. We have
\[
                  \#\{i\}
        =O\!\left(\frac pH\left(1+\log\log(4+p/H)\right)\right)+o(d).
                                                                  \tag{1}
\]
The last error is at most one marked return per nonsignificant rigid owner. It can be dropped on just the significant list of [minimum pressure §3](all_minimum_pressure.md#3-a-linear-number-of-nonplain-small-moves-is-impossible). Consequently for \(dH/p\gg1+\log\log(4+p/H)\), where \(\gg\) denotes divergence of the ratio, one obtains cuts of **total** logical size \(o(d)\) hitting all returns containing a slot of maximum at least H, without a length restriction on the returns.

First remove the h exceptions of [minimum giant matching §4](minimum_giant_matching.md#4-along-the-owners-of-a-single-stabbing-point). At every point of the actual minimizing P, any one nested list stabbed there satisfies
\[
                              \sum_{\rm nested} q_i\le C p .       \tag{2}
\]
Indeed use the proof of that section directly with prices, in place of the count divided by a common threshold. At a through owner of a marked child the arbitrary-path bound outside the child is \(O(p_v-p_{w(v)}+d+\ell+1)\); the last three terms can be absorbed since at least one listed return of maximum at least H is used. The preferred-child and complementary cases pay by telescoping and geometric decrease respectively. The other returns are on the same physical P. This is not the assertion that all members of a nested list from several owners lie on one terminal passage.

## 2. Numerical centers and variations

Fix a dyadic D, \(D\le b_i<2D\), so \(D>H/2\). Use the indicated slot or list of slots as the variable part. In each return all other slots are held at maxima. Write \(w_i\) for the midpoint of the resulting actual price hull (it may be half integral). Then
\[
                   D/2\le q_i/2\le w_i\le q_i\le p .
\]
All variable menus have a unit change and excess cardinality and diameter at least a fixed positive fraction of D. This follows from the ordinary through count and the unit steps of the constituent nonbare slots, as in [the earlier estimate](minimum_giant_matching.md#9-removing-the-signed-margin-hypothesis).

On any nonempty list S of these returns, whenever their simultaneous installation with true exterior and remaining P pieces is licensed, the price set includes every integer within
\[
                   \alpha |S|D-C_0D
\]
of \(\sum_{i\in S} w_i+c_S\), for absolute \(\alpha>0,C_0<\infty\). Here \(0\le c_S\le d+\ell=o(D)\) is the mandatory added cost of the remaining P pieces and the closure **for that installation**. This follows by [uneven addition](uneven_sumsets.md#an-uneven-sumset-test), using the common scale of only the variable parts. Thus, even though \(c_S\) can change with S, for large H we obtain all integers within
\[
                       \alpha |S|D-C_1D                          \tag{3}
\]
of the unshifted sum of the centers, with \(C_1=C_0+2\). These are genuine cycles. The number \(q_i/D\) itself need not be bounded.

## 3. A subset-sum observation

Use a list of n packages with positive center weights \(w_1\le\cdots\le w_n\). Each package is a distinct single return or a distinct pair of returns using both their centers (the package weight is their sum). Suppose for each prefix of this sorted order we may also designate a fixed set of extra returns, disjoint from all its packages, called the anchors of that prefix, with combined center weight T at most half the total prefix weight. Assume **every subset** of the prefix packages is simultaneously installable with these anchors. We can ignore the empty installation. The hypotheses apply anew to each prefix, without having to keep anchors of a different prefix.

Put \(F_i=\sum_{j\le i}w_j\), \(F_0=0\), and let l be the last index with
\[
                          w_l>F_{l-1}/4 .
\]
Then
\[
                                  n\le C_2 w_l/D .                \tag{4}
\]
Here all weights are at least \(D/2\). Use the anchors for the **full list** and require the packages at indices \(1,9,17,\ldots\) through the first \(8\lfloor n/8\rfloor\) indices. The cost R of these required packages is at most \(F_n/8\) by monotonicity. The subset sums on the other indices go from zero to \(F_n-R\) with gap at most \(w_l\). Indeed in the increasing addition of one weight w, the largest new gap is at most the maximum of the old largest gap and w minus the sum of all preceding optional weights. For \(i\le l\) this is sufficient. For \(i>l\) the required weight before i is at most \(F_{i-1}/8+w_i\) by the completed blocks of eight and the possible last block. Thus the preceding optional total is at least \(7F_{i-1}/8-w_i\ge w_i\).

We have \(T+R\le (T+F_n)/2\). Choose a dyadic in \([(T+F_n)/2,T+F_n]\), a price at least four for large n. By the gap bound some required-plus-optional center total with anchors is within \(w_l\) of that dyadic. Its installation has at least \(\lfloor n/8\rfloor\) variable returns. For \(n>C_2 w_l/D\) with \(C_2\) a large enough absolute constant, (3) then contains the dyadic. This proves (4). The ordering here is of center weights, irrespective of P positions; it works only with the simultaneous license in this observation.

Now restrict all package weights to
\[
                          sD/2\le w_i\le 2s^2 D,\qquad s\ge1 .
\]
We claim
\[
                            \sum_{i=1}^n D/w_i\le C_3 .           \tag{5}
\]
In fact \(F_{l-1}<4w_l\le8s^2D\), so at most \(16s\) terms precede l. They contribute at most 32 to the sum. The rest contribute at most \(nD/w_l\le C_2\). Only the full list's anchor condition is actually needed for this layer estimate.

## 4. An increasing list in one quadratic layer

In a list with increasing first tips and increasing second tips, suppose \(sD\le q_i\le s^2D\), for fixed \(s\ge1\) or growing s. We claim
\[
                            \sum_{\rm list} D/q_i\le C_4 .        \tag{6}
\]
Use the [ordered overlap clusters of Vivian 400](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md), beginning a cluster at the earliest remaining interval and retaining all successive left tips before its right tip. In each cluster **all** the left tips precede **all** the right tips. Every other cluster has disjoint closed P hulls. Work separately with each parity of clusters.

Any odd number of selected returns in one cluster, in their original order, can be used by the alternating zigzag from the first selected left tip to the last selected right tip. The rest of P is unchanged. Thus choices at different clusters of this parity fit, even if no member of some clusters is used.

Within each cluster sort by \(w_i\) increasing. First take only its cheapest member as one package. These packages are independently optional across clusters and have no anchors, so (5) pays the sum of \(D/w_i\) for the cheapest members. This also bounds that sum for second-cheapest members if present.

Now in each cluster pair members number 2 and 3, then 4 and 5, and so on, omitting a last unpaired member if needed. Each pair is one package of weight the sum of its two centers. The weights are in the range of (5). For any tested list of packages take one anchor, the cheapest member, in each cluster represented. The anchor costs at most half of even a single package from its cluster. Taking any subset of the packages gives **odd** occupancy with this anchor, including at a cluster where no package was selected. Therefore (5) applies. For the two positions \(2j+1,2j+2\) in a cluster, if present, the reciprocal sum is at most \(4/(w_{2j}+w_{2j+1})\), since both weights are at least half the displayed denominator. These pairs of charged positions, and the two initially charged cheapest positions, cover the entire cluster. This proves (6) for both cluster parities, since \(q_i\ge w_i\).

## 5. Counting the whole layer

Order the records of this D and quadratic layer by their first tips. Partially order them by simultaneous strict increase of both tips. Give record i weight \(u_i=D/q_i\). Let \(a_i\) be the largest sum of these weights on a chain strictly before i in this partial order, permitting the empty chain. The half-open intervals
\[
                              [a_i,a_i+u_i)
\]
are all in \([0,C_4]\) by (6). Comparable records have disjoint intervals. At any one point the active intervals thus give a decreasing list of right tips in left-tip order, hence a single nested family. By (2) their \(q_i\)'s sum to \(O(p)\). Integration over the auxiliary interval gives
\[
                            \sum_i u_i q_i=O(p).
\]
Every summand is D, proving \(O(p/D)\) records for this entire layer. This integration is an arithmetic argument with finite step functions. No path through all active records of different owners has been asserted.

Use \(s=2,4,16,256,\ldots\) up to \(p/D\), also applying the calculation on \(D\le q_i\le2D\) with (5)'s fixed-factor constants enlarged. This gives \(O(1+\log\log(4+p/D))\) layers. Sum over the dyadic \(D>H/2\), using geometric convergence, and restore the exceptions from §1. This proves (1).

For the marked-slot application, subdivide every slot with maximum at least H and use the [marked path cut](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-400.md) on the original logical rail at that owner. Omit or cut rail edges first, so only unused slots are tested. A contacted subdivision site can be represented by either of its logical endpoints when transferring the cut. The combined matching count over owners applies after including both terminal sites of each owner in its cut, as in [minimum matching §6](minimum_giant_matching.md#6-all-short-logical-encounters-and-their-cut). No sum of costs of physical slot interiors is needed for this cut.

The layer count is not a uniform bound on the number of occupied scales. It would be insufficient to take the same records as optional choices when they come from arbitrary overlapping intervals of distinct tip orders. The nested owners, ordered clusters and ordinary sumset payments address different restrictions.

[Finite checks](check_giant_return_layers.py) and [receipt](check_giant_return_layers.txt) exercise the mandatory subset-sum gap estimate, the cluster weight charge and the scheduling identity. No comparison or asymptotic result is computationally certified.
