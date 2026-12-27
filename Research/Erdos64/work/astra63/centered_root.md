# A bounded root difference or a bounded exact obstruction

This is a finite replacement for [the fixed-root step](fixed_root_difference.md). It uses the rooted open SPQR and peripheral-cycle facts of that note and [the uniform clean bound](exact_two_sites.md). The graph step alone makes no assertion about which differences a gate can use. That distinction is needed when applying it to a failed nonbridge.

## The finite statement

Take any integer \(H\ge3\). A series-parallel piece here is a two-terminal union of simple passages, with every passage of the same length l. A bounded obstruction in B is such a subgraph E with
\[
                    H<l\le3H,\qquad |E(E)|\le4^{3H}.
\]
Poles are exempt from any star condition. Require each internal bivalent of E to be bivalent in B. There is no requirement on the ambient degrees of the other sites. In particular high-degree branching sites can have omitted edges.

Let B be finite, simple and 2-connected with fixed root u. Then for any other vertex t, one of the following holds.

1. Two simple u,t path lengths differ by a positive integer at most \(6H\).
2. Their entire menu is constant of length at most H.
3. B contains a bounded obstruction E, avoiding u,t internally. Orient E and measure i from its first end along its passages. There are constants L and R such that, **for every internal vertex at position i**, there are simple root paths of lengths
\[
                    L+i,\qquad R+l-i,\qquad
                    0< R+l-L-2i\le6H .                    \tag{1}
\]
The constants are the lengths of two fixed outside approaches to the poles of E, missing E internally apart from possible visits to its poles. The left approach misses the right pole. They need not be disjoint. No short stem bound is needed.

In the second case B has circumference at most \(2H\), since every cycle has two disjoint links from u,t and the longer arc then fits in a u,t path. Actual through lengths can be very large in cases 1 and 3.

## Choosing a whole subseries

Use the standard rooted decomposition at an extra virtual ut edge. An opened node has two actual poles and two disjoint exterior approaches from u,t to them, missing its interior and each other's pole. All its terminal traversals extend between the same approaches. Every nonpole site is internal to the opened piece, with all B incidences present before any pruning. Use [the exact decomposition](exact_line.md#parallel-parts-and-the-unused-branch) on constant pieces. It requires only the equal-length condition up to splitting into series and parallel parts, with **no binary assumption yet**. In a parallel part the alternatives are the different components after removing its poles with the incident edges restored, or direct edges. Each nonsingleton alternative is a series of at least two shorter parts. Otherwise its interior would admit two disjoint crossing paths and still be connected after deleting its poles, contradicting equality by the crossing-path argument. Disjoint approaches pass to a chosen child by following a fixed through route to the child's poles.

A series of exact constituents of lengths at most H has cuts at spacings at most H. In a closed coordinate interval of length \(3H\) select the first cut no earlier than the start and the last cut no later than the end. The selected whole subseries has length greater than H, since each loss is strictly less than H. Every position on every traversal strictly between the selected ends is in the open interval. Equal passage lengths give a consistent coordinate on each exact constituent by its series-parallel decomposition.

In an exact subseries of length l that is too large in **order**, prune recursively to two alternatives at every parallel constituent. Every remaining internal bivalent was already bivalent. Indeed each interior site incident with a parallel constituent as its pole still has two incidences from that part and at least one more from another part. The remaining bivalents lie between two bare edges. A pole shared with an enclosing part all the way to the exterior is one of the exempt poles. Bound the number of edges by \(4^l\) inductively. A series of at least two shorter parts of total length l has at most \(4^{l-1}+4\) edges by convexity and combining summands. A parallel part has two such alternatives, with \(2(4^{l-1}+4)\le4^l\) for \(l\ge2\). At length one the graph is a single edge. This proves the fixed order bound without any use of comparisons on the discarded alternatives.

## Exact parallel constituents

Suppose some exact parallel part of length greater than H occurs. Take a shortest one with disjoint exterior approaches. Orient its poles a,b by the approach from u to a. Within an alternative each constituent of its flattened series has length at most H, by minimality at nested parallel parts. Take the shortest suffix in whole constituents of length larger than H. Its length l is at most \(2H\).

For a vertex of this suffix at relative position i take a through route of the alternative visiting it. The u approach followed by the prefix to this vertex gives one path. Instead traverse any different full alternative from a to b and go backward within the suffix to the vertex. The price difference is \(2(l-i)\), positive and at most \(4H\) for every internal position. These are (1) with L the cost to the beginning of the suffix by the first route and R the cost to b by the other. Prune only the witness subseries as above. The two path witnesses need remain in B, not in the pruned subgraph.

## The first varying part

Suppose now no such long exact parallel part occurs and case 1 fails. An exact whole u,t network after the preceding step is a parallel part by 2-connectivity, giving case 2. If it varies, take a deepest varying node. It cannot be series. Each link is exact and is a series of single edges and exact parallel parts of length at most H. The total length of one such link has not been bounded.

At a parallel node use two different lengths \(d>e\) with \(d-e>6H\). A traversal of each makes a cycle of length \(2s=d+e\). From the approached pole the coordinate interval \([s-3H,s]\) lies on the longer link, since \(d-e>6H\). Take the whole subseries there. For every interior site use a through route visiting that site and the two arcs from the approached pole around the cycle. The positive difference is twice its distance in coordinates before s. Initial arcs outside the chosen subseries give L and R in (1), including the same u approach.

At a rigid node let the capped skeleton be R with opening edge ab, approached from u at a. Choose an induced cycle through a avoiding b with connected complement, as in [the peripheral argument](fixed_root_difference.md#a-simple-innermost-skeleton). Expand using one through route per link. Put \(2s\) equal to its expanded length, allowing half-integral s. At each original skeleton vertex other than a the two arcs can be continued to b by a single common tail avoiding the rest of the cycle. Indeed the cycle is induced, the vertex has degree at least three, and the complement containing b is connected. Expansion uses the private interior of each chosen link. Add the disjoint exterior tails to u,t. Consequently any skeleton vertex other than a at positive coordinate distance at most \(3H\) from s would give case 1. If \(s\le3H\) this is already impossible since at least two other original vertices occur and at most one is at s. Otherwise the whole interval \([s-3H,s]\) lies on a single link, with an original vertex allowed at s. Choose the bounded subseries and repeat the two-arc construction there. Changing the traversal through a selected vertex does not change any link length. This proves the finite statement.

## Consequence and required input

Take H at least the uniform clean exact bound of [the two-site comparison](exact_two_sites.md). Suppose every bounded obstruction with (1) has an actual clean choice at its internal bivalents. Thus each such bivalent has an ordinary D,V,W decoration to the common apex, including the fixed data on V, private off the apex, and the chosen fold on E is simple and dyadic-free. Then case 3 is impossible. On a block of circumference greater than \(2H\), **every vertex other than u** has a root difference between one and \(6H\).

The needed local input is only on the pruned, bounded-order E, using any one set of decorations. One is allowed to use different routes of B for the two prices at each base, possibly of very large total cost. But bounded differences need not have gcd one or two. For example at distance j before the far pole in an exact parallel alternative the two indicated prices differ by \(2j\), and they may be the only two prices. A transfer that knows only adjustable gates for gcd one or two must supply an extra argument to conclude that such a site can be decorated and folded. Nor does this lemma itself discard a failed descendant at that site. The uniform bound on H here is for clean exact pieces. No bound on a general marked rigid piece is being assumed.
