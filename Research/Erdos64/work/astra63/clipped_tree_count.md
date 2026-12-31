# Clipped local width for trees on an arbitrary path

31 December 2026 UTC. The intersection charge below extends the [longest-path tree normalization](tree_normalization.md) to either sign of a change. In particular one tree may occur in arbitrarily many disjoint intervals of the reference path. A diameter counted on such intervals cannot just be summed without controlling intersecting choices.

## 1. A finite intersection charge

Let P be a finite simple path and take pairwise disjoint trees outside P, meeting P just at their leaves. Different trees have disjoint sets of leaves. Work with positive integer edge lengths and count all genuine simple end-to-end prices in the union. Let K consist of their savings from the price of P, of either sign and including zero. Write
\[
                     M=\operatorname{diam} K,\qquad g=\gcd K
\]
when K is not a singleton. On a closed interval I of P use all available simple paths between its ends formed with that segment of P and tree paths between leaves in I, never visiting other P sites outside I. Put \(d(I)\) equal to their price diameter divided by g. Each such path individually extends to the ends of P.

Take a list B of P sites of mutual spacing at least \(g/2\) in physical coordinates, and put \(r(I)=|I\cap B|\). Then in **any** family of pairwise disjoint closed P intervals
\[
                       \sum_I\min(d(I),r(I))\le 30 M/g .          \tag{1}
\]
The proof uses actual pair substitutions, with no assumption on whether a tree path is shorter than the rail.

Order the intervals by position and choose two extremizing traversals of each, attaining its diameter. Join two indices by a conflict edge if some chosen traversal at one intersects some chosen traversal at the other. Such an intersection occurs on two tree parts of a common tree. Their leaf ends are \(a<b<c<d\) in P order, with the pair a,b in the earlier interval and c,d in the later. Write
\[
                   s_{uv}=v-u-\operatorname{dist}_T(u,v)
                      \qquad (u<v)
\]
for a true single substitution. By splitting the two tree parts at one intersection,
\[
                    s_{ad}+s_{bc}-s_{ab}-s_{cd}\ \ge\ 2(c-b).
\]
Indeed the sum of the two new tree distances is at most the sum of the two old ones by using the rejoined walks and erasing repeats. This is an equality in a subdivided star. At least one of the four absolute savings is at least \((c-b)/2\), and, being nonzero, is at least g. Thus on the hull of this pair of intervals the diameter divided by g is at least \(\max(1,(c-b)/(2g))\). By spacing this pays at least one fifth of the sum of the clipped bills of **all strictly intermediate** intervals.

One needs a cover in which simultaneous witnesses on separated hulls cannot meet in their trees. A minimal interval cover alone would not give this. Use the following forward selection.

## 2. A simultaneous cover

Start at the earliest index \(r_0\) with a conflict to its right. At step j take
\[
        r_j=\max\{b>r_{j-1}:(a,b)\text{ is a conflict with }a\le r_{j-1}\}.
\]
Choose an edge \((l_j,r_j)\) attaining it. If no such edge exists stop this component at \(r_{j-1}\) and start afresh after it. The skipped indices have no conflicts, and no conflict joins distinct components of the sweep. Here component means an interval of this sweep. For \(j\ge2\) one has \(l_j>r_{j-2}\), by the preceding maximum. For all j every index through \(r_j\) has no conflict to the right of \(r_{j+1}\) if that step exists, or past the component otherwise.

Take the selected edges in each residue class of j modulo three. They have disjoint hulls. Further, the original extremizing traversals at the endpoints of any two such edges are disjoint from each other. Indeed \(l_{j+3}>r_{j+1}\), and no index through \(r_j\) has a conflict that far. The four possible tree parts used in a pair calculation all lie in the union of the two corresponding original intersecting tree paths, by uniqueness in the tree. A chosen single replacement for each such hull is therefore physically available simultaneously. The sums of the absolute savings so chosen in a residue class are at most M, since each can independently be taken or omitted.

All indices strictly between \(r_{j-1}\) and \(r_j\) are inside the selected hull for j. The three residue classes thus pay their total clipped bill at cost at most \(15M/g\). The remaining \(r_j\)'s, including \(r_0\), have conflicts only between consecutive members within a sweep component. Use either parity separately, placing skipped indices with one of them. The respective maxima and minima now compose on the whole path, costing at most \(2M/g\) more. This proves (1), with room.

Define a cumulative measure \(\mu\) on P by the prefix optimum of the left side of (1), taking successive differences and zero before the path. Then
\[
               \mu(P)\le30M/g,\qquad
               \mu(I)\ge \min(d(I),r(I)).                        \tag{2}
\]
Indeed one can retain the optimum strictly before I and use I as well. In particular at a site b with \(\mu(I)\le\epsilon r(I)\) on every interval containing it, \(\epsilon<1\), one has
\[
           |\text{any local saving on }I|\le g\mu(I)
                           \quad\text{for every }I\ni b\in B .    \tag{3}
\]
The clipping has disappeared at all such good sites. By the depth-two interval cover of the intervals failing goodness, at most \(60M/(g\epsilon)\) marked sites fail.

## 3. Normalization of grouped triples

Suppose each tree has a collection of ordered triples of pendant leaves \(a<b<c\) with disjoint closed ranges **within that tree**. All three pair substitutions have nonzero saving, with no prescribed sign. Use all available leaves in forming K. Require additionally that both gaps in each triple be at least \(g/2\), and that its marked middle b have distance at least \(g/2\) from every other marked middle of the same tree. Then with t triples,
\[
                                   t=O(M/g).                     \tag{4}
\]
For different trees their middle sites automatically have distance at least \(g/2\). Otherwise the earlier middle's right gap and the later middle's left gap interlace, and twice the positive overlap is divisible by g by testing the reversal and the two single changes.

Apply [the arbitrary-tripod sweep §3](arbitrary_tripod_count.md#3-the-remaining-normalization), with B the marked middles, \(\epsilon=10^{-6},D_0=2^{18}\). We verify all uses of disjointness and (3). For a good middle, both adjacent rank counts are at least \(1/\epsilon\) by the nonzero changes. Take middles for which the left rank L is no greater than the right rank R. Group by the dyadic floor D of R. In a bin of \(D/256\) consecutive middle ranks two such middles at this scale must be from different trees since the right gaps overlap. Their right endpoints are in reverse order, since otherwise a strict interlacing reversal and the two individual substitutions force twice the overlap at most \(16\epsilon Dg\). All these changes sit on intervals containing a good middle. The same [balanced comparison](arbitrary_tripod_count.md#3-the-remaining-normalization) permits at most one such middle with \(L\ge D/64\) in each bin.

The remaining sweep uses [the tree modifications](tree_normalization.md#the-chain-test-with-shared-owners), now for absolute savings. Color whole trees. A later witness with its left span covering a surviving earlier middle strictly is from a different tree. In testing a chain joining two red middles \(b_i<b_j\), the helpers are from earlier red scales or the short blue spans. Choose a shortest chain. It has hull of fewer than D middle ranks, each helper has rank below \(D/32\), and its last right tip is below \(c_j<c_i\). The following details ensure (3) is available each time.

* A helper from i's tree cannot occur since the helper span must meet \([b_i,b_j]\) inside the i triple's range. At the first helper from j's tree with left end p, replace the j route by the tree path from p to \(c_j\). This span contains \(b_j\) and has rank at most \(3D\). If \(p<b_i\), direct interlacing with the i span contradicts (3) by its large overlap. Otherwise keep only the preceding chain up to p, a strict interior point of its last span. The j route and all retained helpers now have different owners, apart from possible repetitions among the helpers themselves.
* Merge all uses from the first to last of a repeated helper tree into its true single route from the first left to the last right endpoint. Each merged span contains an original good middle, so (3) continues to hold. These spans stay inside the old chain hull and still connect the needed points. After trimming to a shortest chain they have depth at most two and every helper has a different owner. Therefore their total **absolute** savings are at most \(2\epsilon Dg\), by (3) on each and the measure of the old hull, which contains \(b_i\).

The true [nested-return switch](tripod_normalization.md#a-chain-through-two-nested-returns) thus pays twice \(c_j-b_i\) by the two single absolute savings, the helper absolute savings, and the absolute saving of the switch. The last test is on a hull with fewer than \(6D\) ranks, containing both good middles. The sum is at most \(20\epsilon Dg\), whereas \(2(c_j-b_i)\ge(D-1)g\). This is impossible. No sign from longestness is required.

The merger count of the cited arbitrary-tripod sweep now applies without a change. It covers fewer than half the original t sites in the two orientations if all but a sufficiently small fraction of B are good. Thus \(t=O(M/g)\) by the bad-site count of §2. This argument uses (3) only on intervals containing good middles. It never sums unsigned local diameters by assuming repeated owner tests are simultaneously available.
