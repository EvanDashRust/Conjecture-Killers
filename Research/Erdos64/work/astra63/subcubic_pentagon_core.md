# A subcubic direct core among pentagons suffices

30 December 2026 UTC. Strict descent. The essential step after choosing a matching is to open a residual cycle at an edge away from a site that can supply both incident seams. A cycle without such a site has an exact factor-two projection.

## Statement

Take the full triangle–pentagon assembly of [the signed contact certificate](pentagon_supplies.md#1-a-local-certificate). Write F for its direct P–P graph. Assume every T has at most one P contact. Write K for the 2-core of F, obtained by repeatedly deleting sites of current degree at most one. Suppose \(\Delta(K)\le3\), with the empty core allowed.

**Then the assembly cannot be dyadic-free through the least unrestricted minimum-degree-three order \(N_3\).** There is no restriction on the T–T graph, including its components having no P contact. In F arbitrarily many adjacent degree-three sites in the core are permitted, as are higher-degree sites created by the trees outside the core. The assumptions and conclusion apply to a designated spanning triangle and pentagon factor of a cubic graph.

Suppose to the contrary that a dyadic-free such assembly has order \(n\le N_3\). The graph F is simple and has no dyadic by the [direct P price test](pentagon_supplies.md#2-an-explicit-family-without-a-preassigned-certificate). In particular, a ring of k direct P visits with k dyadic can use price \(2k\) if all turns are adjacent or \(4k\) if there is a diagonal. For one diagonal the latter uses the fact \(2k\not\equiv0\bmod3\). This argument uses the two available scales, including on an odd number of diagonal turns.

## 1. Saturating all degree-three sites in K

If K is nonempty, each of its components has at least two bivalents. Otherwise the component itself, or two copies joined at their single bivalents, would form a smaller dyadic-free graph of minimum degree three. The joining edge is a bridge. Both orders are at most \(2|V(F)|\le2n/5<N_3\). Likewise each side of any bridge of K contains a vertex of degree two in K. If it had none, on losing the bridge that side would have exactly one bivalent, and the same two-copy comparison would apply.

Take two copies of K and join corresponding bivalents. The resulting cubic graph has no bridge. Each cross edge has another cross edge between the same two copies of the component. Each old bridge can be bypassed by going through the other copy via cross edges on the two sides. Old nonbridges keep their old cycles.

Thus there is a perfect matching. For clarity, after any set S of vertices is removed each odd component sends an odd number of edges into S by the cubic degree sum. It sends at least three by bridgelessness. The total is at most \(3|S|\), giving [Tutte's criterion](https://iuuk.mff.cuni.cz/~ipenev/KGLectureNotes.pdf#page=156). Restriction to one copy gives a matching M of K covering every degree-three site of K.

## 2. Opening the cycles that use a single end of a dimer

Initially omit the seams of M. Every component of \(K-M\) is a path or a cycle. A site with no omission can put its negative contact on any one incident seam, by the center choice of the three-site path in the signed certificate. A site with one omission can similarly put a negative pair of contacts on the end of the two-site replacement containing any specified retained seam. Thus every path can be oriented consistently with a negative sign at the head of each edge.

Consider one cycle C of \(K-M\). If some one-omission site z has the two C contacts at the **same end** of its replacement, assign that end both negative signs. Omit any edge of C not incident to z. This creates a path through z. Orient it from both ends toward z. The endpoints have at most two omissions and need supply no negative sign on this path. At each other site except z there is still at most one omission and just one desired negative contact. At z both requests are met by the chosen pair. This covers every retained edge of the path. No new omission changes any other component of \(K-M\).

On each cycle where there is no such z, make no further omission. Orient it cyclically and assign the negatives as on a path. At a site with no omission put the center specifically at the incoming contact. The two cycle contacts there use the center and an end. At a site with one omission the two contacts use different ends by hypothesis. In either case the path in the replacement between the two contacts uses exactly **two logical vertices**.

The edges of F outside K constitute trees, each attached to at most one core site. Otherwise a cycle or a path linking two core sites would survive pruning. Orient these edges away from the core, rooting each free tree arbitrarily. Make no omission there. Each noncore site then has at most one negative requirement and can use its center for this. At core sites the extra tree contacts impose no sign condition.

## 3. The comparison

We have met the first two conditions of [the certificate](pentagon_supplies.md#1-a-local-certificate). Its simple cubic graph J is nonempty and smaller than the physical graph. Any dyadic in J visiting at least two T vertices lifts by its actual signed menus. A cycle with only one T would have to use two edges from that T to P, impossible.

An internal cycle in a P replacement could only be a triangle. Any other circuit using only P sites projects to a nonempty closed trail of distinct direct seams. All possible cyclic components of the retained direct graph are the cycles kept intact in §2 with attached trees. Thus the projection traverses exactly one such cycle once, without revisiting a site in the cyclic list. Its logical length is twice the number of P sites in that cycle. It cannot be four, since F is simple. At every higher dyadic length the direct cycle in F would itself be dyadic, also impossible.

Consequently J is dyadic-free, the final contradiction. This uses no formal assumption on the existence of a Hamiltonian path or of a matching whose removal is a forest. The proof applies component by component even to a disconnected direct graph. The local passage calculations of the signed certificate are included in the [independent checker](check_five_socket_orientation.py) and [receipt](check_five_socket_orientation.txt).
