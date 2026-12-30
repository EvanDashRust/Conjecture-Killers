# Explicit loss and short-cycle packing in all subcubic graphs

30 December 2026 UTC. Finite consequence of the [uniform path theorem](uniform_path_edges.md), including disconnected graphs, bridges and arbitrary sets of deficient sites. This has no order-minimality condition.

## Result

Let G be a finite simple dyadic-free graph of maximum degree at most three, order n and total deficit
\[
                               z=\sum_{x\in V(G)}(3-d_G(x)).
\]
Put \(g=2^{202}\). Then

1. If \(n>0\) and the girth is at least g, then \(n<10^4 z\), with infinite girth allowed.
2. Every set X meeting all cycles of length at most g satisfies
\[
                               n\le 10^4 z+30001|X|.
\]
3. Every inclusion-maximal packing of vertex-disjoint cycles of length at most g, covering together s vertices, satisfies
\[
                               n\le 10^4 z+10001s .
\]

In particular if G is cubic, any such maximal packing covers at least one vertex in 10001 and contains at least \(n/(10001g)\) cycles. These constants are explicit. The conclusion forces a substantial collection of short cycles in a hypothetical obstruction, but does not rule out all configurations of such a collection.

## 1. Removing bridges

Assume the girth bound of item 1, \(n>0\), and \(z\le n/10^4\). Delete all bridges simultaneously. Every remaining nontrivial component is bridgeless with minimum degree two, since nonbridges belong to cycles. Let c count such components and r the isolated vertices. We have \(c\le n/g\). Contracting the nontrivial components gives a forest with the old bridges as edges. The sum of two minus degree over this forest is nonnegative. Isolated sites of the bridge deletion have their original degrees in this forest, so their contribution is at most \(z-r\), and each contracted component contributes at most two. Hence the number of bridges is at most \(r+c\), with
\[
                                r\le z+2n/g.
\]
The nontrivial components together have at most
\[
                        v\le z+2(r+c)\le3z+6n/g
\]
vertices of degree two in the bridge deletion. Here v is the total bivalent count, since each lost bridge charges at most one new deficit at either end.

## 2. Getting genuine polygons with many matched vertices

In a component that is a cycle, keep this cycle. In any other nontrivial component suppress maximal chains through bivalents to single edges. The result is a bridgeless cubic multigraph. There is no loop: a cycle returning to the same branch with no other branch on it would leave the third incident edge a bridge. Parallel edges can be retained. Take a perfect matching. This follows from [Tutte's criterion](https://iuuk.mff.cuni.cz/~ipenev/KGLectureNotes.pdf#page=156) just as in [the cubic proof](subcubic_pentagon_core.md#1-saturating-all-degree-three-sites-in-k): each odd component of a vertex deletion sends at least three edges back, with multiplicities, so their number is at most the size of the deleted set.

The complementary two-factor of the multigraph expands to vertex-disjoint simple cycles in the original graph, including when a digon expands. Keep all these cycles. Of the matching edges keep only those that were real single edges, not paths with any internal vertex. Their ends belong to the retained cycles and the matching edges are outside those cycles.

Only the r isolated vertices and at most v internal sites of suppressed matching paths have been omitted. The number N of retained cycle vertices is at least \(n-r-v\). The unmatched sites among them number at most \(3v\). The bivalents account for at most v, including the cycle components, and each discarded matching edge costs its two ends and contains at least one of the v bivalents. Thus
\[
          N\ge n-4z-8n/g,\qquad 3v\le 9z+18n/g<10^{-3}N.
\]

Take \(b=2^{200}\). Cut the retained cycles without overlap into paths of orders between b and \(2b-1\). There is no matching edge internal to such a path and no two matching edges between the same two paths. Either configuration closes a cycle of length less than \(4b=g\). Now \(b/(10^{50}\cdot200^2)>1\), so [the uniform path theorem](uniform_path_edges.md#1-result) applies and contradicts avoidance. This proves item 1.

## 3. Counting the cost of short cycles

Delete X as in item 2. The remainder has girth greater than g and deficit at most \(z+3|X|\). Apply item 1, allowing the empty remainder separately, to prove item 2.

For item 3 use the set of sites of the packing. Its deletion costs at most s new deficits since each site has already spent two incidences on its cycle. By maximality the remainder has no cycle of length at most g. Item 1 now gives the stated sharper bound.

The statements are unchanged if the threshold g for the packing is replaced by any larger threshold. The same constants then concern the covered **mass**, with the count of cycles obtained by dividing by the new threshold.
