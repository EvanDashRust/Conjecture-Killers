# Branching is necessary in the tree of cubic two-edge cuts

**Consequence of the [arbitrary-string theorem](unbounded_strings.md) and the [finite mean-layer bound](mean_connected_layers.md), under their written dependencies.** Use finite connected simple bridgeless cubic graphs H. The number of vertices in a minimum-cardinality truncated-degree core is not a hypothesis.

For each fixed integer r there is a finite \(M_r\) with the following property. Root the decomposition described below at any one atom. If H has no dyadic, and the rooted tree on atoms has Strahler number at most r, then either

* \(|H|\le M_r\), or
* H has a bounded physical subgraph failing one of the specified local tests, giving a **strictly smaller unrestricted counterexample**.

In particular the second alternative is excluded at a minimum-order counterexample to the unrestricted problem that is cubic and bridgeless. There is no comparison against an infinite sequence of minima. The \(M_r\) are unevaluated, so this does not exclude a given finite least example. Atom sizes, degrees in the decomposition tree and numbers of components around a single series class can all be unbounded in the hypotheses.

## Decomposition and connectivity

Two distinct edges are in the same series class if they are a two-edge cut. This is the equality relation on their cycle-membership functions in a bridgeless graph. Indeed a cycle must use both members of such a cut or neither. Conversely if every cycle through one uses the other, deleting the latter makes the first a bridge. A nontrivial class \(\Xi\) of q edges cuts H into q connected pieces arranged cyclically, with the edges of the class joining successive pieces. To see this delete one class edge e. The bridges are precisely the remaining class edges and all separate the ends of e. Their block tree is a path. The pieces after removing those bridges are themselves bridgeless, with two distinct ports and all nonports cubic. A singleton is impossible by the degree sum at the two exits. A repeated port would give a bridge by cubicity.

Cap each piece by an edge between its ports, keeping a possible parallel edge as a separately labeled edge. Each cap is loopless, cubic and bridgeless. The new marker belongs to no two-edge cut, since deleting it leaves the bridgeless piece. For edges inside a piece, cycle co-membership in the original graph is precisely that in the cap. A cap cycle through the marker lifts by a path through the other pieces. Conversely a physical cycle using the two exits compresses to a cap cycle. Every edge internal to a piece belongs to a cycle staying there, so two such edges from different pieces cannot belong to a common series class.

Split recursively along nontrivial classes, recording a class node of degree q, keeping any previous markers on their own sides. The previous markers never get split into two, because they cannot be members of a later class. Each step reduces the number of vertices in every resulting cap. This gives a tree with two sorts of nodes, class nodes and final cubic atoms. The latter are 3-edge-connected, hence either triple edges or simple 3-connected cubic graphs by the elementary [two-edge argument](serial_reassembly.md#the-branch-without-a-bivalent-vertex). All vertices of H belong to atoms, with no duplicates. Each incident class of an atom corresponds to one distinct marked edge in that atom. Restoring a class deletes its marked edges and joins the corresponding ports cyclically in the recorded order. In this description an atom at a class can itself have other incident classes, represented by replacing their slots by actual paths of pieces before making the cyclic joins. This follows by induction reversing the splits.

Root the bipartite tree at an atom. For the rank calculation give each nonroot atom as parent the next atom toward the root, skipping its class node. Preserve the class grouping and cyclic orders for the graph. An atom together with its descendants forms the physical side of its parent class, with exactly two exterior edges, ports at the parent marker, and internally bridgeless. At the root it gives H itself. All descendants around one child class of q members occur as \(q-1\) such two-port sides in series in a single slot of the parent atom. The two outer attaching edges and all intermediate joins are counted once. The other vertices have no further contacts with this series string.

Define a leaf to have rank zero. An internal atom has rank the largest rank of its children, plus one if two or more children attain that largest value. Thus at rank r at most one child has rank r. A maximal descent following equal-rank children is a path of atoms, called a spine. All other children of spine atoms have strictly smaller rank. This is the Strahler number convention used here.

## Induction with bounded lower-rank pieces

Inductively assume a bound \(P_{r-1}\) for the physical order of every rooted lower-rank subtree. Begin at \(r=0\) with no lower-rank children and \(P_{-1}=4\). All tests are on H or its physical subgraphs. If a needed test fails we use the failure alternative detailed at the end. This assumption on **lower** ranks is not made on the same rank or on the order of H.

Fix a rank-r subtree and let its spine have m atoms. At each spine atom mark the incoming class if present and the class of the equal-rank child if present. There are at most two marked slots. Every other filled slot at that atom is a string of arbitrarily many lower-rank subtrees, each a connected two-port graph of order at most \(B=\max(4,P_{r-1})\). Its completion is 2-connected by the cubic cap property. Delete the marked slots and omit their expansions. This leaves exactly the situation of [the arbitrary-string theorem](unbounded_strings.md), with at most two omissions. The physical graph in that theorem occurs in H with all the claimed star and privacy properties. A slot's longest and shortest lengths count the actual joining edges. Thus the order of every spine atom is at most
\[
                         A=\max(2,\lceil3C(B)\rceil),
\]
with the triple-edge case included separately. This estimate concerns the atom alone. In particular it does not presume that a very long string in a bridge slot of an open atom is bounded.

## Paying for every string, including bridges of open atoms

Retain the whole spine and suppress every off-spine subtree in its parent class to one two-port transit. The resulting logical graph Y has as vertices all spine-atom vertices, at most \(Am\) of them. Each ordinary edge of Y is bare or a string of the same bounded constituents as above. In a class linking successive spine atoms the two circular arcs between them give **two distinct** links, each possibly bare. All other off-spine classes give single links inside one spine atom. Only the original parent class of the subtree is omitted if present. Links have distinct ends. Parallel links are allowed. They are indispensable even when the spine has only two atoms.

Y is bridgeless. Before compression the whole subtree is internally bridgeless. A bridge in Y would give a bridge at the first edge of its physical expansion, since no other attachment is available on the interior. The estimate (4) of [arbitrary strings](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) applies to Y including a two-link circuit. Two bare parallel edges are impossible in H. With a nonbare link the two passages between the same pair of distinct ends give a simple physical cycle. Thus every edge has probability one half in the uniform even edge set and (4) bounds the **total** number of lower-rank constituents by
\[
                      C_1(B)|E(Y)|,\qquad
                 C_1(B)=2(BQ+1)+Q,\quad Q=64(B+1)^3 .
\]
No charge for a long bridge slot of an individual atom is left unpaid, because the averaging uses the entire subtree. With \(|E(Y)|\le 3Am/2\), the physical order of the subtree is at most
\[
                     Jm,\qquad
              J=\left\lceil A(1+3B C_1(B)/2)\right\rceil .     \tag{1}
\]

## Finite bound along the spine

For each spine atom except the first take its entire descendant vertex set. These are strictly nested two-edge shores, with pairwise disjoint cuts since successive spine edges use distinct classes. Between two consecutive cuts the layer is connected. Indeed its spine atom with the two distinguished slots deleted is connected by 3-edge-connectivity, including the dipole case. Every off-spine slot is filled by a connected string, and the two partial strings left on deleting the next spine subtree run from the remaining atom to the two cut edges. Each nonempty partial string is attached to that atom. There are no further vertices in the layer.

When \(m\ge4\) this gives \(h=m-2\ge m/2\) connected layers. Their total physical order is at most \(Jm\) by (1), so their mean order is at most \(2J\). Use the [finite mean-layer theorem](mean_connected_layers.md). Either there is the small cubic construction on at most \(768J+2\) sites, or
\[
                          m\le H_*(2J)+2 .
\]
The latter bound works also when \(m<4\). Thus we may take
\[
                 P_r=\max(P_{r-1},\ J(H_*(2J)+2)).
\]
The induction is on rooted rank and is valid for every subtree, with all estimates at a given stage depending only on earlier bounds.

## Exact scope of the alternatives

At each of the finitely many stages through r, the only graph comparisons needed for the arbitrary-string theorem are the tests for constituents up to order B and the pocket tests at \(Q=64(B+1)^3\). If one fails there is a one-defect obstruction of order at most \(3Q\), by [the transfer](cubic_pockets.md#two-local-conditions) and the detour and terminal comparisons stated there. This yields an unrestricted minimum-degree-three counterexample on at most \(6Q-1\) vertices. A rung failure in the mean-layer step instead gives the explicit bridgeless cubic construction of order at most \(768J+2\). Take \(M_r\) to be at least \(P_r\) and every one of those finitely many order bounds. At \(|H|>M_r\) every failure alternative is a strict decrease. No extension of the comparison to a larger infinite family or to a different rank is needed.

At a minimum **only among bridgeless cubic graphs** the unrestricted decrease from the bounded constituent tests need not contradict that minimum. The [separate finite cubic alternative](pocket_amplification.md) uses only the bridgeless cubic class, with a different conclusion.

The result sharpens the obstruction from a single bounded core to one requiring large branching in the exact cubic cut structure if the indicated local tests are met. It does not preclude large Strahler numbers. A high-rank tree contains arbitrarily deep binary subdivisions as the rank grows, but this fact gives neither simultaneous sibling transits nor equality of their physical prices.

## Effective variant with a specified atom bound

If all atom orders are at most a given integer \(A_0\ge2\), the same induction is effective. Take \(A=A_0\) at each stage. No appeal to the unevaluated string theorem or to any geometric limit is needed. Use only the elementary sums (2) and (4) of [the cost calculation](unbounded_strings.md#the-cost-of-a-long-part-of-a-string) and the finite layer arguments. In particular the total number of pieces around one series class is still unrestricted.

At the constituent stage it suffices to have no one-defect obstruction through B. Indeed for a dyadic-free full constituent of order \(b\le B\), [the detour theorem](detour_margin.md) gives the required plus-two inequality. If the difference gcd is not one, the square-free fixed-pair lemma in a nonbridge block shows that all its terminal paths have one parity. Every block is on its terminal chain. An odd cycle in one block gives both parities by two disjoint links from the chain ends to that cycle and a choice of its two arcs. Hence the constituent is bipartite. Its two degree-two ports are in opposite parts by summing degrees on the two sides, so all passages are odd. Adding one bivalent joined to both ports gives a one-defect obstruction on \(b+1\) sites. In fact the [terminal gcd comparison](terminal_comparison.md#no-fixed-congruence-for-terminal-lengths) already gives an obstruction on at most b sites under this gcd failure. Either use that comparison or allow the extra site in this stage's explicit bound.

Thus the effective variant may use \(2B+1\) in place of \(6Q-1\) in the failure threshold. A mean-layer failure still supplies a smaller bridgeless cubic graph at the stated bound. These recursive numbers are extremely large. This is a finite descent-or-bound, not a verification of all remaining orders.

## Local checks

The [checker](check_cut_branching.py) checks through pairs and cap parity on small cubic fixtures, recovers the series classes by edge deletions in explicit splices, and tests the clock, density and reserve inequalities. The [receipt](check_cut_branching.txt) is a local check only. No enumeration of large host graphs or validation of the geometric limit arguments is claimed.
