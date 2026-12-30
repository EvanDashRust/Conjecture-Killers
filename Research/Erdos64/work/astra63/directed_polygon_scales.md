# Arbitrary receiving multiplicities for long polygon turns

30 December 2026 UTC. This extends [the arbitrary-ratio theorem](unbounded_polygon_scales.md) to fractional selections of directed physical paths. Here direction specifies **where incidences are charged**. Every path can be traversed either way. There is no occupancy bound at receiving sockets.

## Statement

Take pairwise vertex-disjoint polygons of total order S, all of lengths at least \(2^{100}\). Use a collection of distinct simple paths joining different polygons. Their interiors are pairwise disjoint and miss all polygons, and they share no edges. Endpoints can coincide. The ambient graph is simple. For each direction of each path take any nonnegative weight. Call \(2^k=b\) the scale of the tail polygon, i.e. the largest power of two not exceeding its length. On directions of positive weight require

* path length at most \(b/64\),
* at most one total unit of outgoing weight at each physical vertex,
* at most
\[
                 m(A,B)=\frac{\min(b,n_B)}{10^{24} k^3}
\]
total weight from each fixed tail polygon A to each fixed head polygon B, where \(n_B\) is the length of B.

If there is no dyadic simple cycle then
\[
                        \text{total directed weight}<9S/20.             \tag{1}
\]
For example, if at least \(9S/20\) sites each have an available exit to a polygon of the same or larger scale, one such exit per site suffices provided the pair quotas are met. Multiple arrivals, even at a single high site, are allowed. Another sufficient condition at one site for sending a full unit is that the sum of pair quotas toward its distinct possible heads is large enough **after** the other sites' selections. These conditions concern a simultaneous weighting, not separate optimizations at conflicting contacts.

The original undirected proof has a different counting advantage for edges joining widely different scales. For comparable scales the directed form allows weights in **both** directions. For instance, if each path satisfies the length bound in both directions, no two paths share an endpoint, and the multiplicities meet the smaller of the two directed quotas, then \(9S/40\) paths suffice.

## Proof

At each scale b independently select every polygon in this scale as active with probability \(1/8\). Use only positive-weight directions from active to **nonactive** polygons. The latter include every polygon in other scales. Partition each into windows of at most \(b/32\) consecutive vertices as before, with the minimum number of windows. If the whole polygon fits, it can still be used as a single path by cutting one edge. These are the passive sites. The active blocks and parameters \(L,N,H\) are exactly those of [the scale proof](unbounded_polygon_scales.md#1-sparse-choices-on-a-short-block). Every usable undirected link occurs at most once in this test.

Keep an arbitrary nonempty subfamily of the usable links. Suppose that

1. each active block with positive weight has outgoing weight greater than \(3D/8\) for its size D, and
2. each passive window on a polygon B with positive weight receives more than \((H+5)m(A,B)\), where the expression depends only on B and the active scale.

The earlier path proof applies with the following details.

* When extending at an active site, the old and blocked neighbors cost at most \((H+4)b/(10^{24} k^3)\) in weight. Also discard the current entrance socket, at cost at most one, in case more than one link uses it. The earlier numerical bound still leaves at least \(0.36D\) **distinct** positions since \(1\le b/(10^{24}k^3)\) and a position carries at most one unit. The online choices therefore apply. At a passive site the old and blocked neighbors cost at most \((H+4)m(A,B)\), always leaving a link to a new permissible neighbor.
* A passive passage can be a single vertex. At a blocked site the chosen tree paths to the terminal seam can also meet at their initial contact. If two incoming links use that same contact, their connecting tree path is trivial. In the inner return the parity calculation via two distances to the common terminal seam remains valid since their common tail is counted twice. In the outer return, use a single vertex of the path terminal if its two links coincide there. At tips on an internal site use the same first-hit rule even when the third contact already lies on the chosen path. The site indices are all distinct, so a trivial passage still visits just one physical site once. A cycle using many links remains simple since their interiors and edges are disjoint. All distances in the nested-return calculation count the actual lengths of the corresponding links.
* With s internal active visits and the same twenty extra sites, the estimate for the base price now reads
\[
                 v\le (2s+2)b/32+40b+(2s+22)b/64
                                      \le sb/8+100b.
\]
No other price estimate changes.

Consequently the subfamily cannot satisfy both conditions at once. Remove the contacts of one failing block or window successively and charge each removed direction by its weight. The expected total active charge over all scales is at most \(3S/64\). At scale b a polygon B has at most \(33n_B/\min(b,n_B)\) windows if passive. Thus the total passive charge, even before taking an expectation, is at most
\[
        33S\sum_{k\ge100}\frac{H+5}{10^{24}k^3}
                    \le0.066S\sum_{k\ge100} k^{-2}\le0.066S/99.
\]
Each prescribed direction has probability at least \(7/64\) of being used in its tail scale. It requires the tail to be selected and, only if the head has the same scale, the head to be unselected. Linearity of expectation now bounds the total directed weight by
\[
                \frac{64}{7}\big(3/64+0.066/99\big)S<9S/20.
\]
This proves (1) without a maximum-degree or order-minimality condition.

The [finite checks](check_polygon_scales.py) with their [receipt](check_polygon_scales.txt) include nested physical returns with coincident contacts. These are separate from the written proof.
