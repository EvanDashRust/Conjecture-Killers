# An induced ring of overlapping 2-connected cells cannot be long

2 January 2027 UTC. This lower-side transfer uses all the closed cells. Shared labels can have arbitrary multiplicity and degree. The two end labels of a variable visit are selected together with the activation, with the adjacent joins chosen afterwards. No short intrinsic distance between the many feet of an omitted label is assumed.

## 1. Result

Let X be simple and dyadic-free of order \(n\le2N\), with the strict numerical comparisons below N. Use [the finite private lemma](finite_private.md#1-local-lemma), bisection in X at \(T=n^{o(1)}\), and generation of its binary cycle space by simple cycles of length at most \(s=n^{o(1)}\). These last two are [ambient inputs](metric_damage.md#4-application-to-damage) in the growing physical minimum with at most one low site. We do not assume either input on the overlap graph.

Take 2-connected physical subgraphs K of X, possibly overlapping. In each mark all sites
* lying also in another listed cell,
* missing any X incidence, or
* low in X.

Let R bound their individual mark counts, with \(R\ge1\). Use either of two simple graphs F on the cells.

1. Adjacent means intersecting.
2. Adjacent means intersecting **or joined by a true X edge**. In this version assume sites of degree at least four in X are independent.

Suppose each cell has order at least \(C(1+R)\) for a sufficiently large absolute C. Then
\[
 \boxed{\quad\text{the maximum length of an induced cycle of F is at most }
                                   R^4 n^{o(1)}.\quad}       \tag{1}
\]
In particular it is subpower at subpower mark counts, with no lower power required for the cell sizes. A local version suffices. One can count only the intersections with **other members of that ring**, still including every missing incidence and every X-low site.

The bound is on **induced** cycles. It is not a circumference bound for F and does not give a width bound on X without a further argument.
## 2. Distinct middle contacts

Consider an induced cycle of length l tending to infinity. Keep the listed cells in cyclic order. For every consecutive pair use their full intersection, or if disjoint in version 2 choose just one physical joining edge. The contact set on one side of a connection is the intersection or the single endpoint of that chosen edge. A contact site cannot lie also in the cell of the next connection on the other side. For an intersection this would give an intersection of nonneighbors. For the chosen edge this would give a physical adjacency of nonneighbors in version 2.

Call a cell good if one can take two different sites there, one from each contact set. All cells are good in version 1. A failure in version 2 requires two chosen edges using exactly the same site. That site has at least two internal neighbors and two different outside neighbors, the latter in disjoint nonneighbor cells of the induced cycle. Consecutive failures would therefore give an X edge between two degree-at-least-four sites, excluded.

Take a maximal list of good centers with mutual cyclic separation at least four. Consecutive centers have distance at most eight, since at distance at least nine there are two consecutive positions at least four away from either end. Thus the triples centered on these cells are separated by connector chains of one to five cells each. Each triple and each connector is a connected edge subgraph H consisting of its cells and its chosen internal connections. Different triples are disjoint, and so are different connectors.

For any of these H the mark sets in its member cells together cover all missing incidences and X-low sites, and both its outside contact sets A,D. In particular \(b\le5R\). Those sets lie together in one inside forest component as in [the wave §1](expander_cell_wave.md#1-an-inside-forest-for-all-substitutions). Indeed the complementary chain with its joining edges connects all these sites, and meets H only in those contacts. The connection edges between H and this chain, when required, use no H edges. Any H edges shared by the chain and H have both ends in the marked set, so the same inside forest assertion applies.
## 3. One simple physical cycle with frequent choices

In each triple take the [middle-cell crossing](expander_cell_wave.md#4-a-middle-cell-giving-the-size-test) at \(k=1\). Its actual endpoints in A and D are fixed across the two options. The triple's middle is good and disjoint from both outer contact sets by §2. The size test holds by choice of C. Thus both options cost \(O(s(R+\ln(2n)))\), differ by one, and apart from their actual ends avoid A and D.

Complete each connector after these choices by taking the shortest internal path between the now prescribed contact sites. They may coincide, with path length zero. The complementary connection in §2 and the forest bound give cost at most \(5sR\). Include every chosen joining edge at a triple-connector boundary.

Every simultaneous choice is a simple physical cycle. Indeed a triple's open passage avoids the entire pair of contact sets through which it can meet the connectors. Nonneighbor cells do not share vertices, and the triples together with their used tips are mutually disjoint. The connectors use disjoint vertex sets. If the two tips of one connector coincide there is only one common site at that join, with a zero-length internal path. Two neighboring triples cannot both use this same site, since they are disjoint. Each passage is used once and no orientation or price change moves any join.

Take the lower price in each triple, giving length \(M\ge l/8\) by the number of nonempty triple traversals. Group each triple with the following connector, assigning the boundary edges once as well. These are active windows of length \(O(s(R+\ln(2n)))\) covering C in [the surviving-unit test](expander_surviving_units.md#2-two-variations). The alternate route may share internal sites with its own passage and cannot meet any other passage away from shared ends. This is exactly the allowed substitution there.
If (1) fails, take a sequence with \(l\ge R^4n^\eta\) at some fixed \(\eta>0\), passing to a subsequence with \(\ln R/\ln n\to x\). We may assume \(R\le n\). Choose fixed \(\delta>x\) and \(\epsilon\) with \(4\delta<\epsilon<4x+\eta\). Then \(M\ge3n^\epsilon\) and the active window lengths are \(o(n^\delta)\), impossible. This proves (1).
See [the finite controls](expander_ring_checks.py) and [receipt](expander_ring_checks.txt) on forest projection, marker reach, folded triples, cumulative losses and simultaneous unit insertions. The ordered-strip controls in [the two-thirds edit](expander_metric_optimal.md#5-the-actual-loss) remain relevant for the ratio proof. These checks do not verify the asymptotic graph hypotheses.
