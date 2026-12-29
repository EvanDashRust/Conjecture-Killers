# Projection at a chosen price scale, with spacing on just one side

29 December 2026 UTC. This is a relative-width extension of [adjustable projection](adjustable_projection.md). All selected circuits will be closed trails of the actual compressed graph. No zero-price physical edge is assumed.

Use an edge-priced graph of maximum degree four with distinct incidences at a vertex and no loops. Gap prices are at least \(100b\), \(b\ge1\). At each internal visit of a walk there is an independent reference charge at most \(21b\) for its unordered pair of incidences. The specified simultaneous realization convention is that of [geodesic contacts](GeodesicContacts.md#independent-prices-for-two-passages-through-a-flexible-site). Assume, for some \(K\ge\max(100,b)\), the following condition.

> Every nonempty closed trail of reference \(F\ge K\) admits all even integers within \(F/K\) as prices of genuine simple cycles. No such price is a power of two of size at least four.

An ordered bin is a consecutive list of visits to vertices on a trail, retaining the intervening gap edges. The visits and edges allocated to the bins are disjoint as occurrences and edge identities, with complementary port assignments on any two visits at a site, including at bin ends. Some sites may occur twice, even on the same original trail. Coordinates on a bin are cumulative references at arrivals. Up to the charge at an end, a turn in a bin has cost the coordinate difference of its two selected visits.

Take \(t\) bins of coordinate span at most \(Ur\), where \(r\ge10^7K^3\), \(U\to\infty\), and
\[
                      \log_2 K=o(\sqrt{\log_2 U}).
\]
The bins are colored red or blue. Each specified link between bins is a site occurring on one red and one blue list, with one particular occurrence in each. No occurrence is used by two links. On every red bin the specified visits have pairwise coordinate separation at least \(r\). No lower separation besides positivity is needed on a blue bin. Suppose each pair of bins carries at most
\[
                       U\,2^{-c\sqrt{\log_2 U}}
\]
links, for a fixed \(c>0\). Then for some \(c'>0\) depending only on \(c\), the total number of links is
\[
                    O\left(tU\,2^{-c'\sqrt{\log_2 U}}\right).       \tag{1}
\]

## A simple graph with well-separated red tips

Write \(\ell=\log_2 U\). If (1) fails at \(c'=c/200\), take a dyadic multiplicity class \([q,2q)\) with at least \(tU\,2^{-2c'\sqrt{\ell}}\) links. The \(O(\ell)\) possible classes are absorbed here. Put \(z=U/q\), so \(z\ge 2^{c\sqrt{\ell}}\).

At each red bin choose a tip of a remaining pair, keep its link and remove all options on that pair. Delete from further consideration the red tips within \(qr/10\) of that chosen position. Repeat until exhausted. Each choice accounts for \(O(q)\) original links of this class, by the initial spacing. This yields a simple bipartite graph on the bins with average degree \(d\ge z^{.97}\) eventually. Its work tips on a red bin have separation at least \(qr/10\). Subsequent subdivisions inherit this order and spacing.

For the combinatorial selection only, draw distinct formal paths for the bin lists, with different vertices for different visits, and one formal edge for a chosen link. A simple cycle in this drawing lifts to a closed trail of the actual graph. At a selected link join the incidence used from one list to the incidence used from the other list at their actual common vertex. The pair of occurrences has now been used, and no edge of the original graph is traversed twice. Other meetings use at most two transitions, since the bin intervals are disjoint as occurrences. In particular a repeated bin on the formal cycle causes no conflict. Every turn goes between distinct tips, hence uses an actual gap.

If the formal cycle has \(h\) links, let \(S\) be the sum of the coordinate spans of its turns. Its actual reference \(F\) satisfies
\[
                   |F-S|\le 100bh,\qquad
                   hqr/20\le S\le hUr .                         \tag{2}
\]
Each red turn pays at least \(qr/10\), and the only charge differences are at the two ends of each selected turn. The error is at most \(S/(100K)\) by the stated lower bound on \(r\).

## Applying the two projection constructions

Here we give the price details to accompany the two combinatorial constructions in [adjustable projection](adjustable_projection.md#cleaning-the-logical-graph). The graph is simple with distinct ordered tips. The preliminary subdivision to maximum degree at most \(2d\) costs at most twice the vertices, and the original parity thinning is unnecessary because of the closed-trail assumption. Take the expanding connected graph there on \(s\) bins, \(L=\lceil\log_2(2s)\rceil\). All degree and expansion estimates there apply. Put \(B_*=\lceil10^4 Kz\rceil\). Then
\[
                         d^{9/7}\gg B_* \log_2^6(2B_*).
\]
This follows from \(\log K=o(\log z)\). All comparisons below use the true price units.

**When \(L\le C\log_2^2(2B_*)\).** Use [the reserve and long work cycle construction](adjustable_projection.md#when-l-is-at-most-k-log²2b) on the formal graph. It uses only orders, adjacency, and the [physical projection lemma](projection_cycles.md) on the drawing. Thus there is a work cycle with \(h\gtrsim d^{9/7}\) links. One can close an arc of this cycle through \(O(L^3)\) further bin turns in omitted intervals and the reserve. In detail the retained work incidences have reserve tips on both sides within the adjacent omitted turns by the spacing in rank of the work list. The two stubs are disjoint. The reserve route uses a shortest path in its graph of bins and hence does not revisit a reserve bin.

Cyclically shift the list of turn spans so each initial sum of \(j\) spans is at most \(jS/h\). Choose the largest power \(P\le S/2\), and stop at the first crossing of \(P\). This uses at least \(h/4\) spans and overshoots by at most \(Ur\). Also \(hqr/20\gg Ur\), so this stops short of the full list, with more than one turn unused. As there, retain the indicated links and intervening turns, dropping the final outgoing turn for the stubs. The reclosed cycle has turn sum within \(O(Ur L^3)\) of \(P\). This error is \(o(P/K)\) since \(h\gg K z L^3\). By (2) on the reclosed cycle the true reference interval includes \(P\).

**When \(L>C\log_2^2(2B_*)\).** Use the [depth-first path construction](adjustable_projection.md#when-l-exceeds-k-log²2b) there with \(C\) sufficiently large. It uses just the expansion and degree bounds. This gives a simple bin path of \(p=\lfloor\sqrt s\rfloor\) edges and \(\Omega(p/L^2)\) distinguished sites on it, any two admitting a return of \(O(L^3)\) edges internally outside the path. Thin the distinguished set to index spacing at least four at a constant loss. Use the cumulative coordinate spans of path turns before each index as prefix coordinates, with contribution zero at the first and last bin. For a pair of retained indices the difference \(\Delta\) of those coordinates has separation at least \(qr/10\), due to an intervening red turn. The path between the two bins and a short return give a cycle whose span sum differs from \(\Delta\) by at most \(C_1 Ur L^3\), allowing both endpoint turns. Thus for all powers \(P\ge100 C_1 K Ur L^3\) one has
\[
                           |\Delta-P|>P/(100K),                  \tag{3}
\]
or (2) and the available width would realize the power.

Place the distinguished coordinates in a half-open dyadic interval of length at most \(4pUr\). Repeatedly split every parent of length \(2P\) into \(M\) children, \(M\) the next power of two above \(400K\), as long as \(P\) meets the threshold in (3). At most half the children can be occupied by pairing children separated by exactly \(P\). There are at least \(c_1 L/\log_2(2B_*)\) rounds by the size of \(p\) and the bound on the threshold, starting with the least dyadic length strictly above \(pUr\). Terminal lengths exceed \(qr/10\), so the spacing gives at most
\[
                    O\left(p z\,2^{-c_1 L/\log_2(2B_*)}\right)
\]
distinguished coordinates. This contradicts \(\Omega(p/L^2)\) when \(C\) is sufficiently large, by comparing logarithms. The absolute growth at the threshold dominates \(\log_2 z\) and \(2\log_2 L\), and the exponent grows faster than those terms thereafter.

Both cases force a forbidden power, proving (1). The argument has used no fictitious price for a link at a shared site. A link in the drawing specifies a turn in the actual closed trail.
