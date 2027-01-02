# Dominant displacements or two orientations of a turn

2 January 2027 UTC. This variant of the [many-ear selection](expander_ladder_ranges.md#2-common-length-and-multiplicity) keeps the actual permutation on each parent. A long displacement with its surplus rungs either makes a local two-track crossing, or has two alternative **same-end** traversals. Closing the latter in pairs permits [promotion on disjoint cycles](cycle_promotion.md). A shortest large-jump argument which simply requests prescribed opposite ends on an arbitrary two-rail matching would fail for reverse orders.

## 1. Result and notation

Use the same 2-connected graph K of circumference p, the same retained set of terminals A, and the same witness T and P as [the ladder argument](expander_ladder_ranges.md#1-result). The bound
\[
      \#\{\text{paths of order at least }p^{1/2-a}\}
                             < p^{1-b}
\]
for every disjoint family between A sites holds at all sufficiently large terminal counts whenever
\[
                          a,b>0,\qquad a+2b<1/2 .                \tag{1}
\]
This finite graph assertion does not assume the subpower puncture property.

Assume a contrary sequence and write \(R=1/2-a>2b\). Apply [the common-multiplicity and parent selection](expander_ladder_ranges.md#2-common-length-and-multiplicity) through the score cutoff in §3 there, **before** selecting any decreasing sublist. The discard of the P-edge-rich paths still works since \(R>b\). Retain the following data on a subsequence, writing \(s=p^{\sigma+o(1)}\) for the number of ear occurrences per original path, \(0\le\sigma\le b\).

* There are m disjoint parent intervals on P, each of score at most \(L=O(p/m)\), with N rungs between its two halves, thinning a band \([N,2N)\) to exactly N. All rungs are mutually vertex-disjoint, otherwise off P, and have weight at least \(r=p^{R-\sigma+o(1)}\). The maximizing score bounds every real through traversal across the parent by L when it avoids the rest of P. Every path in T has weight at most \(5p/2\).
* We have \(mN=p^{1-b+\sigma+o(1)}\) and \(L\ge r\) by a one-rung traversal. In particular
\[
           N\ge p^{R-b-o(1)},\qquad
              \frac{L}{rN}\le p^{-(R-b)+o(1)} .                 \tag{2}
\]
* The first tips of the rungs are representatives for [the group form of cycle promotion](cycle_promotion.md#1-statement) with parameter \(B=O(s)\). The original projected disjoint paths are their groups and each group meets a different A site. They need not stay intact during a promotion.

Fix \(0<\epsilon<(R-2b)/4\) and put \(D=\lceil s p^\epsilon\rceil\). Then
\[
                        N/D\to\infty,\qquad
           \frac{L D}{rN}\le p^{-(R-2b)+\epsilon+o(1)}=o(1)      \tag{3}
\]
with fixed power slack in both comparisons.
## 2. Cover the displaced positions

In one parent number both sides from outside toward their common center. Thus P visits
\[
                  x_1,\ldots,x_N,\ y_N,\ldots,y_1 .
\]
Write \(\pi\) for the permutation of rung ends, with edges from \(x_i\) to \(y_{\pi(i)}\) denoting the whole real rungs. For every displacement of magnitude \(d=|i-\pi(i)|\ge D\) use the closed rank interval J between its two indices. Call it dominant if there is no such interval meeting J whose length is greater than \(2d\).

Every one of these intervals lies within a fixed dilation of some dominant interval, since following larger intersecting intervals more than doubles the length at each step. The sum of all earlier lengths in such a chain is strictly below the length of its last member. For a dominant J of length d, enlarge by \(2d\) on either side. Choose disjoint enlarged intervals greedily longest first, doing this within each parent. By threefold dilation they cover the original dominant enlargements, and hence every original displaced interval. In particular the number of x ranks with displacement at least D is \(O(\sum d)\) over the chosen intervals in that parent. Use the enlarged intervals clipped to the available indices as slabs for the actual traversals.

Fix one chosen interval. Interchanging the two sides if necessary let its rung run from \(x_i\) to \(y_j\) with \(j=i+d\). At least d other rungs go from an \(x\)-rank greater than i to a \(y\)-rank less than j, since there are \(j-1\) lower \(y\)-ranks and at most \(i-1\) can be used from x ranks below i. Call them surplus rungs. Each of their rank intervals meets \([i,j]\), so each has displacement at most \(2d\) by dominance. In particular all their tips lie inside the same enlarged slab. Use any d of them.
## 3. A local pair of alternatives

Trim the x side and y side separately to the extreme contacts of the d surplus rungs. Denote their ends in inward order by \(x_-,x_+\) and \(y_-,y_+\). Call a path rich if it carries at least \(d p^{-o(1)}\) whole surplus rungs, where we use half of the explicit bound in [the almost-linear two-order traversal](../../astra63/almost_linear_rungs.md#1-statement). The estimate is uniform since \(p^{\epsilon}\le d\le O(p)\). Either

1. a rich path joins \(y_-\) to \(x_+\) inside these two trimmed sides and rungs, or
2. there is a rich path joining \(x_-\) to \(y_-\), and another joining \(x_+\) to \(y_+\), used as **alternatives**.

For the proof take a long traversal from \(x_-\) to \(x_+\) given by the cited result. It has a least y-coordinate among all its visits to that side. Split the traversal at that site. Its two halves retain all the whole rungs between them. Either half can be extended to \(y_-\) by the unused outer y tail. Hence case 1 holds or the first path of case 2 is available. Use the other long traversal from \(y_-\) to \(y_+\), now splitting at the **largest** x-coordinate visited and extending to \(x_+\). This gives case 1 or the second path of case 2. Neither comparison requests a prescribed cross-end traversal from the cited theorem.

In case 1 use that whole traversal and the rung \(x_i y_j\) simultaneously. This gives two disjoint tracks from the two outside ends of the slab to its two inside ends. Indeed use the x side from outside to \(x_i\), that rung, then the y side inward from \(y_j\). The other track starts on the y side leading to \(y_-\) and ends by continuing from \(x_+\) on the x side. The trimmed x side uses only indices above i and the trimmed y side only indices below j. Thus both tracks are simple and mutually disjoint.

Install all such pairs in the parent, continuing between them along both original sides. At the end join the two inward tracks by the old center. This gives one parent traversal of weight at least \(r p^{-o(1)}\sum d\) over the first kind, hence that sum is at most \((L/r)p^{o(1)}\).

In case 2 either of the indicated traversals extends inside its slab to the corresponding **two outer ends** or **two inner ends**, by the portions beyond the two extreme contacts on that side. In particular the sum d for a single case-2 slab is at most \((L/r)p^{o(1)}\), by using just the outer-end traversal and the unchanged exterior of this slab toward the parent ends.

## 4. Promotion of the remaining slabs

Within each parent pair the case-2 slabs consecutively from outside to inside. Omit at most one in each parent. Use the inner-end path in the outer member of each pair, and the outer-end path in the inner member. Join them by the two side intervals between these slabs. This gives one simple cycle per pair. The cycles are disjoint within and across parents since the paired ranges are disjoint. They need not coexist with the case-1 test.

Mark the whole surplus rungs used on each such cycle. Every cycle carries at least \(D p^{-o(1)}\gg s\) marks, exceeding \(10^{20} B\) with the original \(B=O(s)\) at large p. Apply [cycle promotion](cycle_promotion.md#1-statement) with the original groups. A true cycle in T has weight at most p, so the sum of the d on all paired slabs is at most \((p/r)p^{o(1)}\). The omitted slabs and all first-kind slabs cost at most \(m(L/r)p^{o(1)}\), within the same bound.

By §2 there are therefore at most \((p/r)p^{o(1)}=o(mN)\) ranks of large displacement over all parents. Drop parents losing more than a tenth of their ranks. This loses only \(o(m)\) parents.
## 5. Independent representatives after thinning

On each remaining parent group the x ranks consecutively into full blocks of \(10D\) ranks, ignoring one shorter block. Since \(D=o(N)\), a constant proportion of the \(N/D\) blocks have at least D good ranks. Take the larger parity class of those full blocks, using parity of the original block index. They are separated by full blocks, so any chosen good tips, one in each, are in increasing y order in the inward coordinates. Retain the same \(k\asymp N/D\) such blocks per parent.

Apply Hall to **all these blocks in all retained parents**. Each block has at least D candidates, and each original path contributed at most s occurrences over the entire family. Thus any j blocks see at least \(jD/s\ge j\) original paths. Select one rung per block with its assigned path different throughout. In P order these k-rung ladders are nested as required by [the rank-interval proof](expander_ladder_ranges.md#4-deep-tips-with-different-original-witnesses). Every left tip can be linked disjointly to a different A site using its own initial approach on the projected original path. The resulting retention coefficient and the cycle-promotion parameter for subsets of these **selected** rungs are absolute relative to the input retention constant. They no longer include s. We have
\[
                L/r=o(k),\qquad p/(kr)=o(m)
\]
by (3), and k grows polynomially.

Use W equal to P and the **selected** ladder rungs only from now on. All links, detours and prefix steps can run through earlier unselected rungs. Whenever we use a portion off W it is a true path and is treated only by its actual ends and price.
## 6. Exit count and the final slab

Split the ladders into equally many sources and destinations up to one omission. As before we have \(\Omega(mk)\) disjoint paths in T between their left tips of ranks at least \(3k/4\). Here \(m\ge p^{R-b-o(1)}\) by the bound \(N\le p^{1+o(1)}/r\).

Read the first departures from W sites of a source ladder to W sites outside that ladder. Keep one per source having such a departure from rank at least \(k/4\). By [the disjoint pairing on the outer path](expander_ladder_ranges.md#5-pair-incoming-contacts-on-one-destination-ladder), we retain a positive proportion of these as mutually disjoint ears on \(P'\), the path replacing each selected ladder interval by its outermost rung. For clarity take separately arrivals on \(P'\) and arrivals in other ladders. For the latter color the ladders in two colors to avoid using a source as a destination, use one covering path off \(P'\) per receiving ladder, and pair arrivals consecutively on it, extending a sole arrival to its own outer rung. Each of the resulting ears contains an open source approach using at least \(k/10\) whole **selected** rungs.

Pair the consecutive tips of all retained ears along \(P'\), using the disjoint closed rail portions between those paired tips. Together with the ears this gives vertex-disjoint simple cycles. Each contains at least one ear, hence \(k/10\) whole selected rungs. Mark the rungs of the source approaches only. Their different original path groups give the fixed promotion coefficient of §5, so every cycle meets the needed mark threshold. By [promotion](cycle_promotion.md#1-statement) there were at most \(O(p/(kr))=o(m)\) starting ladders with such departures.

Thus in one source ladder at least three of its paths must reach a rank below \(k/4\) before departing it. Apply [the short-slab argument](expander_ladder_slab.md#5-application-to-retained-ladders), since \(L/r=o(k)\). The ranks there refer only to the k selected tips and rungs. This contradicts maximal score on the parent interval and proves (1).

## 7. Consequence with the puncture condition

The [conditional diameter renewal](expander_puncture_width.md#3-producing-and-renewing-the-small-diameter-support) now gives
\[
                       \boxed{w\le (1+\Delta(X))^{3/2} n^{o(1)}} .
\]
Indeed if \(\Delta(X)\le w^\delta\) with \(1/2<\delta<2/3\), take \(\lambda_0>\delta\) sufficiently close that \(\delta+\lambda_0<4/3\) and \(2\delta+\lambda_0<2\). At \(\rho=\delta+\lambda_i>1\), choose \(b\) just above \(1-1/\rho\) and a just below \(1/2-2b\). The next matching exponent can approach
\[
                       \rho(1/2-1/2+2-2/\rho)=2\rho-2.
\]
Thus the uniform available decrement is at least \(2-2\delta-\lambda_0>0\). Choose a fixed small positive slack in the next exponent. The remaining steps are exactly the earlier finite iteration, using the new exponent until it falls below \(1/2\). The degree conclusion has the same extra inputs as that iteration. It does not apply in the alternative where a small deletion creates a polynomial surviving distance.
[Finite checks](expander_ladder_promotion_check.py) and [receipt](expander_ladder_promotion_check.txt) test the coverage by dominant intervals, traversal orientations, mixed losses on short slabs and the diameter recurrence. The [basic ladder controls](expander_ladder_ranges_check.txt) cover the long-jump replacements separately.
