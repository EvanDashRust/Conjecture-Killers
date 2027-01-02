# Short price restrictions at the alternating high poles

2 January 2027 UTC. Use [the matching of failed sites](expander_ap_poles.md#7-what-near-saturation-forces) with [the strengthened menu test](expander_ap_paired.md#2-apply-to-the-matching-of-failed-sites), including the genuine edge-minimum condition for consecutive high sites. Powers therefore need not be uniformly small in this obstruction.

## 1. Statement

Let m count total rail edges, b the number of rails, Y the actual exterior list. Put
\[
             E=m/g+b+|Y|\ln^2(2n)+(b+|Y|\ln(2n))H
\]
at the price cap H of the matching estimate. There is one matched family outside \(O(E)\) sites with a set V of distinct high poles. Each \(v\in V\) has its single power p in its own designated alternative, avoiding the missed opposite pole. Use also the other genuine v-to-label prices avoiding that opposite pole. Powers and comparisons use different sites of V, so between sites the open supports are always disjoint. Write \(N_v\) for this latter menu including p. Only the selected powers must be through H. For any fixed integer K,
\[
 \begin{split}
  \#\{v\in V:N_v\text{ contains an odd price through }K\}
                          &\ll_K E ,\\
  \#\{v\in V:p_v\le K\}   &\le m/4+O_K(E).
 \end{split}                                                     \tag{1}
\]
Thus on a sequence with \(E=o(m)\), for all but a vanishing fraction the supplementary odd price in [the direct-edge test](expander_ap_paired.md#3-an-alignment-and-a-supplementary-price) must be unbounded. At least half the high poles need growing individual powers as well. The conclusions are uniform in a fixed K before taking the order limit. The stronger [cycle argument below](#3-a-short-cycle-at-the-served-pole) removes every bounded-price case with only the error term, even without the edge tie-break.

## 2. Additional entries on the same supports

Remove the \(O(E)\) exceptional positions from the matching conclusion, as well as all matched pairs incident with a rail end. On every uninterrupted run the sites of V alternate with missed cubic sites, except for \(O(E)\) further breaks. To see this directly no two of V are adjacent. Their count is \(m/2+O(E)\), so the number of edges unaccounted for by their two rail incidences is \(O(E)\). On an alternating run their coordinates have one parity. Every retained power is even, since the route goes into the alternative and costs at least two.

Use the coordinates i of V and \(p_i\) their power choices. Take the first dyadic U above \(2(H+K)\). The entries
\[
                               i+p_i,\qquad i-p_i+U
\]
fill all but \(O_K(E)\) of the buckets in their full rail ranges of total order \(m+O(bU)\). Indeed as in [the image inequality](expander_ap_poles.md#6-paying-several-failures-at-one-pole), pairing in any bucket gives true power openings and the total repeated count is \(O(U|Y|)\) by disjoint-span projection. The count of entries is \(m+O(E)\).

At each i with an odd price through K choose one such \(a_i\), using the same alternative, and form \(i+a_i\). Each of these further entries has multiplicity at most K. It cannot coincide with an original entry at the same position because \(a_i\) is odd, U is large and \(p_i\) is even. A match with \(j-p_j+U\) has \(j<i\) and gives a power at U. A match with \(j+p_j\) with \(j<i\) gives a power at \(2p_j\). The number of positions lost to all these matches is \(O_K(U|Y|)\): one pair per affected i suffices, each original entry can appear in at most K pairs, and the span packing and projection argument works price by price with this multiplicity.

In the remaining match with \(j+p_j\) one has \(j>i\), \(0<j-i=a_i-p_j\le K\), and that difference is odd. This is impossible within one alternating run. Thus such i are within K sites of the ends of runs or in the exceptional list. The empty buckets of the original scheme can cover only \(O_K(E)\) further positions. This proves the first part of (1).

For the second part, use just the stations with \(p_i\le K\), now with offset the least dyadic above \(2K\). Drop \(O_K(E)\) positions within offset distance of an end or a run break. Every entry stays in its own run and has the parity of that run's V sites. At most \(m/2+O(E)\) buckets are available altogether. Repeating the small-price projection gives the asserted estimate.

The same argument as in the first part also shows the following. If \(P_0\) is a fixed price and only \(O(E)\) stations of V have power below \(P_0\), there are \(O_{P_0}(E)\) stations whose true menu contains a price below \(P_0\), of either parity. For the added entries use one such price per station. The case \(j>i\) now costs only a bounded multiple of the assumed small list since \(p_j<P_0\). Thus on any nearly saturated sequence having a first bounded power with a positive limiting frequency, almost every occurrence of that first power is a **minimum** of its actual menu. This uses the finitely many earlier frequencies tending to zero and the same bounds with their counts added to E.

## 3. A short cycle at the served pole

There is a stronger conclusion on the matched alternatives of [the refined count](expander_ap_paired.md#2-apply-to-the-matching-of-failed-sites). It only needs the successful individual folds and the stated image budgets, not the exclusion of adjacent high sites. For each integer \(K\ge 2\),
\[
 \begin{split}
                 \#\{v\in V:p_v\le K\}&=O(KE),\\
           \#\{v\in V:\min N_v\le K\}&=O(K^2 E).                \tag{2}
 \end{split}
\]
The constants are absolute at the fixed coefficients in the earlier tests. In particular, at nearly every such v the entire incident menu, and not merely its power, must escape every fixed bound when \(E=o(m)\).

Here is the extra restriction. Take g above \(4K+20\); otherwise the bounds follow from the sizes by increasing the constant. In a matched alternative U write x for its failed pole, v for the served one. Suppose \(p_v\le K\). By [the two initial incidences](expander_ap_poles.md#4-a-single-successful-alternative) there are two actual paths of price \(p_v\) from v to the merged z starting with the two different edges at v. Both avoid x. They meet internally because otherwise their union gives a forbidden cycle of length \(2p_v\) in the successful fold.

Follow the first path to its first internal site on the second, and take both initial portions up to that site. They are disjoint away from their ends and form a simple cycle through v missing x of length at most \(2p_v\). This cycle is entirely in the **bare** U. Before z a decoration can be entered only by its own joint. If a common interior site were in a decoration both paths would already have passed through that joint. Neither path can leave a decoration again without reaching z or repeating its joint. The two paths were not presumed shortest, nor were their terminal choices interchanged.

Any first-hit path in U from x to this cycle ends at a site other than v, since the two ordinary incidences at v are already on the cycle. Its continuation by either cycle arc to v is a proper through path of U. Their prices differ by at most \(2K\), so the signed test inherited by fixed extension forces **equality**. The first hit must be the unique antipodal site on that cycle. Thus every path from x to the cycle passes through that same site. It is the entrance u of the last block of U containing v. Indeed this block contains the whole cycle, and if u were a different site, a path from u to the rest of the cycle avoiding the antipodal site would exist by 2-connectivity. The same argument excludes x belonging to that block. By [the prefix restriction](expander_ap_poles.md#5-where-a-single-power-can-remain) the path to u before the final block costs at most two. Hence U has an ordinary through price at most \(K+2\).

For each prescribed small price a through \(K+2\) count the parallel decisions admitting it on the indicated U. This is the same selected-tree charge as for price three in the cited proof. The parent is variable since the remaining last block is rigid. In each unary run the maxima at these decisions strictly decrease, and subtracting the **same** a gives top-price differences. Those are g-separated. There are at most \(3p/g\) such unary nodes on a rail of length p, besides at most \(2p/g\) leaves and branching nodes. Summation over a and all rails proves the first bound in (2). It also bounds the number of matched alternatives admitting **any** cycle through v of length through \(2K\) missing x inside U. The first-hit proof applied directly to that cycle still works.

For the second bound discard the first list of (2), and at every other affected v use any price \(a_i\le K\). Apply the argument of §2 without parity, since \(a_i\ne p_i\) here. The remaining collision \(j>i\) would have \(p_j<K\), so when the small powers are retained in the original comparison, this costs at most \(K\cdot O(KE)\) positions. The enlarged offset \(U=O(H+K)\) costs \(O(K^2 E)\) in the other errors. This proves the second assertion.

In fact the same bound holds for the price menu from the **missed** x to z avoiding v. Discard the matched pairs with \(p_v\le K\) and otherwise choose one such price a through K at i, the position of x. If x precedes v, give x the extra entry \(i+a\). It cannot coincide with either entry at its own v: the power there is greater than K and the second image is farther right than its position by more than K. If x follows v use \(i-a+U\), with the same exclusion by reflection. Apply the comparison separately in the two orientations. All other power offers in use are from different alternatives, hence private off the exterior labels. At each projected charge a fixed choice from one unused alternative is sufficient. This proves the same \(O(K^2 E)\) bound without invoking two simultaneous choices from a single open component.

[Checks](expander_ap_parity_check.py) and [receipt](expander_ap_parity_check.txt) exercise antipodal access, crossing orders of the two equal-price options, and the supplementary image collisions.
