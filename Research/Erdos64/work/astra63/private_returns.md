# A simultaneous forest from reserved return ears

29 December 2026 UTC. Written packing argument with a separate finite replay. This uses only a maximum-cardinality packing of vertex-disjoint simple cycles in a finite simple graph. For the logical application use the actual opening. Every expansion used below respects [private slots](general_pole_geometry.md#physical-bodies-and-decomposition). There is no interchange of minimum classes.

## Independent check of Alice's bound

A return to a packed cycle has two different contacts on that cycle, no edge of that cycle and open interior missing the **whole** packing. Suppose the returns have pairwise disjoint interiors and all contacts distinct. Two nonalternating pairs close on disjoint rim arcs, augmenting the packing. If all pairs alternate, cutting at the two occurrences of one name leaves the same permutation of the other names on both sides. Otherwise two of the remaining pairs fail to alternate. In particular four pairs would give the order \(a b c d a b c d\) after restriction. Use the two short \(ab\) arcs with the \(a,b\) ears and the two short \(cd\) arcs with the \(c,d\) ears. The arcs have no common vertex and none traverses an open ear interior. This gains one cycle. Three is sharp topologically since the surviving core is \(K_{3,3}\), which has no two disjoint cycles even after subdivision. This verifies [Alice's argument recorded by Vivian](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-410-Addendum.md).

The independent [Python check](check_private_returns.py) uses two induced color classes of vertices and a component test for a cycle in each, retaining parallel edges in the compressed core. The presence of two disjoint cycles is equivalent to success of at least one such coloring. Of 15, 105 and 945 matchings at sizes three, four and five, exactly 1, 0 and 0 escape. It also directly tries disjoint choices of arcs at **both** ends of three pairs between two parents, for all orders on the other parent modulo rotation only. At sizes 6 through 9 it finds 90, 116, 2 and 0 exceptions, agreeing after reversal with [Pass 411](https://github.com/EvanDashRust/Conjecture-Killers/blob/f3eb6c5e/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-411.md). See [receipt](check_private_returns.txt). This latter test counts the specified three-pair exchange only.

## All choices at once

Take \(s\ge1\) of the parents and reserve **one** return at each. Their open interiors must be disjoint across all reservations and avoid the whole packing. At each such parent the two open arcs between its reserved contacts are its two sides. For each choice of one side per parent, the graph induced on the following vertices is a forest.

* Take all sites outside the original packing and outside the open interiors of the reserved ears.
* Add all the vertices of every chosen open side. Do not add either endpoint of any reservation.

Indeed replace every designated parent by its ear closed on the **other** arc. These replacements are simultaneously disjoint, and together with the unchanged parents they form a packing of the same cardinality. The displayed graph is the complementary graph of this packing. Any cycle would augment it.

Consequently a family of actual paths between **different** designated parents, contacting only side interiors, has size at most
\[
                              4(s-1) .                              \tag{1}
\]
Require edge-disjoint paths with pairwise disjoint open interiors in the exterior left by the reservations. Contacts on a parent are allowed to coincide. Choose each side by an independent fair bit. Every path survives with probability \(1/4\). Contract the nonempty kept sides and suppress path interiors in the surviving union. This is still a forest, including the test for parallel edges. There are at most \(s-1\) paths left. Take expectations. This gives a bound four for two such parents in place of eight. A repeated contact does not need a fictitious pair of separate copies. A turn there has length zero. The same proof works on every nonempty subset of the designated parents.

The last control enumerates the 4096 abstract banks on three parents with one possible edge per pair of sides of different parents. Nine maximum banks of size eight pass the eight forest tests. This is sharpness for that test alone. No realization by an avoiding graph is inferred.

## A bound without disjoint routing inside the exterior

Let \(W\) be the exterior in the first bullet. For a tree component \(T\) of \(W\) let \(d_T\) be the number of actual edges from \(T\) to side interiors. Let \(m\) count direct edges between interiors of different parents. Omit from the sum precisely the components with \(d_T=2\) whose two contacts lie on the same parent. Then
\[
                 m+\sum_T^{*}(d_T-1)_+\ \le\ 4(s-1).              \tag{2}
\]
To prove this, contract the chosen nonempty sides and the \(W\) trees. If \(b_T\) contacts of \(T\) survived and \(m'\) direct edges survived then
\[
                      m'+\sum_T (b_T-1)_+\le s-1 .
\]
For instance discard the isolated \(W\) nodes and count edges minus the remaining tree nodes in this forest. If every side is empty, the left side is zero. For \(d_T=2\) with contacts on different parents the expected summand is \(1/4\). For \(d_T\ge3\) it is at least \(d_T/2-1\ge(d_T-1)/4\). Direct edges have expectation \(1/4\) each. The omitted two-contact trees must touch opposite sides, since two contacts on one side would give a cycle. This proves (2) without assuming the availability of simultaneous paths through the same tree.

One can handle the exceptional trees if all their contacts are distinct across the bank. On each parent their returns are private from the reserved ear and one another. Hence there are at most two such trees per parent by Alice's result. With repeated endpoints, if one endpoint is shared on a side this last argument is unavailable. In particular (2) alone gives no bound on the number of trees joining a fixed pair of high vertices on opposite sides.

## Dependencies

No shortness, minimal weight, bounded degree, dyadic access or bound on \(s\) was used. The required simultaneously reserved ears need not exist for every parent. There is no bound here on all connections paying a reserved contact or meeting a reserved interior. Any use after a packing exchange must specify which original supports were removed. All statements here are written proofs or finite checks, with no Lean certification.
