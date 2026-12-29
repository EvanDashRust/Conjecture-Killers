# Spacing and simultaneous one-edge extension of oriented shore arms

29 December 2026 UTC. Use [the oriented shore construction](oriented_shores.md), with a fixed bound K on the orders and degree sums of the selected J's. This application is at orders \(n\le N\), with \(n\) sufficiently large in terms of K so that \(2K+3<N\). If N is finite the same conclusions hold whenever the explicit comparisons used below are smaller than N.

## Available prices, in either orientation

Write \(P_i=J_i+x_i\) for the original closed piece with bivalent poles \(x_i,y_i\), and \(L_i\) for its raw menu between them. These are actual graphs of order at most \(K+1\), all other sites full. The chosen exterior seam \(y_iw_i\) realizes between \(x_i,w_i\) every length in
\[
                                 L_i+1 .
\]
The physical interiors of these channels are contained in disjoint \(J_i\)'s. The numeral one counts only \(y_iw_i\), since the two possible edges from \(x_i\) into \(J_i\) are already in the raw graph. This formula is symmetric on reversing a whole channel. No fixed entrance at \(x_i\) is required for the following arithmetic choices.

Each of \(L_i,L_i+1,L_i+2\) contains a power of two at least four. For \(L_i+1\), add the absent \(x_i y_i\), which raises both poles to degree three. For \(L_i+2\), add a fresh bivalent between the two poles. Both comparisons force a dyadic containing the new connection. For \(L_i\), identify the two poles, coalescing a possible duplicated edge. There is at most one common neighbor by square exclusion, and only that neighbor could newly be bivalent. The forced dyadic must use the merger and cross from one original pole to the other. It cannot use the coalesced edge because that would permit a lift using just one old pole. This gives the assertion. There is also a prescribed-entrance unit change by the original shore argument, but the entrance is not prescribed in the three power choices.

## The exterior metric

Take a subfamily in which one side of the \(x_i,w_i\) list lies in a set Y of h sites and the opposite list is injective. Write \(a_i\in Y\) and \(q_i\) for the opposite endpoint. Take Y to consist of names on its own side only, so that it misses the other list and every J. Let
\[
                      F=X-\bigl(Y\cup\bigcup_i V(J_i)\bigr).
\]
The following removals leave the metric measured in this original F, even when some arms are subsequently discarded.

* All but \(O_K(h)\) indices have no \(q_i\)-neighbor in Y. Otherwise one per index extends the channel by one unit, giving a dyadic by \(L_i+2\). A return to the same Y site would be a forbidden cycle. All other paths have private interiors, so [fixed-power projection](two_direction.md#two-local-comparisons) gives the bound. All the powers here are bounded in terms of K.
* The number of indices incident with an adjacency \(q_i q_j\) is \(O_K(h)\). Indeed the path between the label ends through this edge has price set containing
\[
                                L_i+L_j+3 .
\]
The three units are precisely \(y_iw_i,\ q_iq_j,\ y_jw_j\), in either orientation. Use [the two-body spacer test](folded_spacers.md#four-exact-offsets) on fresh disjoint copies of \(P_i,P_j\). It has order \(|P_i|+|P_j|+1\le2K+3<N\). The order-licensed test gives a dyadic in that sum. If \(a_i=a_j\), the two **original** physical channels meet only at that one label, so it is a real forbidden cycle. Otherwise a maximum matching of the endpoint adjacencies gives a family of projected power paths with private interiors. Its size is \(O_K(h)\). Add the endpoints of that matching to the label set. Every unmatched vertex incident with an adjacency now gives one more power access to the enlarged set, again by \(L_i+2\). This proves the bound for all incident vertices, allowing unbounded endpoint degrees.

* Group indices by a chosen common power \(D_2\in L_i+2\). There are \(O(\log(2K))\) groups. Within any one group discard a further \(O_K(h)\) indices. The remaining q sites have pairwise distance at least three in F. For the new assertion take a maximal disjoint family of three-site paths \(q_i,t,q_j\) with ends in this group after the adjacency removals. Each side to t has the **same** power price \(D_2\); their sum \(2D_2\) gives a power opening or a forbidden cycle. The paths have disjoint interiors off Y by the matching and the definition of F. There are \(O(h)\) such triples. Add all their vertices to Y. Among remaining endpoints outside the triples, those adjacent to any new label number \(O(h)\) by the same one-step projection. Remove these and the triple endpoints. A surviving common neighbor would now give another disjoint triple.

All projection graphs used here are simple at each fixed power by the parallel-path test. A dyadic cycle would lift with that multiplier, so the graph is 2-degenerate by the order comparison. The tested interiors omit the actual labels except at their ends, and where the projection is nonempty its label set omits at least one physical vertex. Thus every projection uses order strictly below N.

## Actual simultaneous extensions

In a bank of linear order with \(h=o(n)\) and \(o(n)\) original low sites, one can keep a linear subfamily with the following stronger conclusion. For every \(q_i\) choose one actual further neighbor, or two when \(q_i=w_i\). All chosen further neighbors are different and outside every retained J, both endpoint lists and Y. Each of the associated one-step extensions retains the same power \(D_2\) and a unit change. Only one choice per arm is asserted to be usable at a time.

To prove this, remove the \(o(n)\) q sites below degree three. At each full \(q_i=x_i\) there are exactly two incident edges to its own J, and at \(q_i=w_i\) exactly one. After the Y-neighbor and adjacency removals choose one or two distinct further neighbors as indicated. If such a neighbor belongs to another selected \(J_j\), draw an arrow from i to j.
 This graph has outdegree at most two, so its underlying simple graph is 4-degenerate. Keep a largest class of a five-coloring, then a largest \(D_2\) group there. Recompute the exterior by deleting just this subfamily's J sites and the original Y. The chosen further neighbors now lie in this exterior. Apply the spacing result in the recomputed graph to lose only \(O_K(h)\) more arms. The remaining chosen further neighbors are pairwise distinct, as asserted. More generally every surviving q has a private neighborhood in this exterior. A common additional forbidden set of \(o(n)\) sites can be avoided in the choice by enlarging the labels in the first test and discarding any arms meeting the set internally or at their injective ends.

## Additional distances using the same principle

For an index type with common raw menu L put
\[
                \mathcal D_L=\{r\ge0 : L+1+r
                      \text{ contains a dyadic}\}.
\]
It contains 0 and 1 and is unbounded. Whenever \(r\in\mathcal D_L\), a maximal disjoint family of paths of exactly r edges from the q sites to any fixed sparse label set off the channels costs only \(O_{K,r}\) times the number of labels including Y. Indeed add the first channels and project at the same dyadic. In this assertion the paths must avoid all tested channel supports internally and be private outside the label set. If the path interior contains another q endpoint not in use, there is no extra interference. For each \(d\ge1\) with
\[
                           (L+L+2+d)\cap\{4,8,16,\ldots\}
                                    \ne\varnothing ,
\]
the same projection bounds every disjoint family of length-d paths between distinct q's in the exterior. This applies in particular to \(d=2r\) for positive \(r\in\mathcal D_L\). These are exact-distance path tests, which do not by themselves imply separation at every intermediate radius.
