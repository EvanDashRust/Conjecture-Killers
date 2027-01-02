# Private components beyond a small boundary in the union of short returns

2 January 2027 UTC. Working after deletion can destroy generation by short cycles. We bound the remaining codimension on **every block at once**, then apply it to the part through the specified sites. The return budget increases additively at each step, regardless of how many routes are already present.

## 1. Rank after any physical deletion

Use a simple dyadic-free graph X of order \(n\le 2N\), the numerical one-defect comparison strictly below N, and the [fixed-power rank estimate with global logs](restart_power.md#3-a-hierarchy-of-rank-bounds-with-a-direct-start) on 2-connected physical blocks at these orders. Let G be any subgraph with z actual vertices of degree below three. For \(D\ge n^\delta\) integral at fixed \(\delta>0\), write \(\tau_D\) for the codimension of the span of simple cycles through length D in the binary cycle space. Then
\[
                        \boxed{\tau_D(G)\ll_\delta
                                     (1+z)\ln(2n)/D.}           \tag{1}
\]
No omitted-incidence count is used here.

Use the block tree in each component with edges. At each articulation insert its site node and also use site nodes at all low vertices, counting a site only once. Leaves are site nodes or block nodes with at most one marked or articulation site. A bridge cannot be such a leaf since every degree-one site of G is marked. A leaf block consumes an original low site or uses at least \(N-1\) vertices off its sole attachment, by the strict one-defect comparison on the block. These interiors are disjoint. An isolated nontrivial block with no attached node is itself a minimum-degree-three test. Thus the total number of leaves and isolated nontrivial blocks is \(O(1+z)\). This also bounds the sum over block nodes of the excess of their tree degrees over two when positive. A block A has \(z_A\) internal lows only at marked or articulation sites, so
\[
                 \sum_A (z_A-2)_+\ll1+z .
\]

Apply the rank estimate to every nonbridge block of order above D with fixed exponent \(Q>3/\delta\), using its own low count and order. We may replace a block logarithm by \(\ln(2n)\). The term \(O_\delta(nD^{-Q}\ln^{O_\delta(1)}(2n))\) is uniformly \(o(1)\), as is the contribution from two low sites. Absorb these terms on the left whenever the codimension is positive by integrality. Smaller blocks have zero codimension. Simple cycles stay in one block, so summing proves (1).

## 2. The entrance set and its return core

Let T be a set of sites in G covered by k disjoint paths in \(G[T]\), using just T and including possible singletons. Write \(m=|T|\). Use a price R with \(R/(D\ln(2n))\to\infty\). Suppose between any two different T sites there are no two simple paths of consecutive lengths through R with interiors in \(G-T\). A single edge is permitted.

Let F consist of all sites and edges on simple paths joining different T sites, together with T. Paths may pass other T sites. Every component of \(G-V(F)\) adjacent to F has just one joint in F. This is the [return core property](../transversal.md#2-connecting-a-set-of-sites-to-itself), or follows by adding a new root adjacent to all T and taking the blocks there. Each edge of a nonbridge block at the root lies on a simple cycle through the root. A bridge block there contributes just its site of T. A new edge between retained sites would belong to one of the blocks at the root, so F is induced on its sites. Since each omitted component attaches at at most one joint, restriction of cycle parities onto F gives
\[
              \tau_D(F)\le\tau_D(G),\qquad
              z(F)\le 2z+4
\]
where the second inequality concerns low counts. A newly low site lost at least one component with a low site in G, or an interior of order at least \(N-1\). Restore the joint on that component and prune it if it is a leaf to see the latter claim. This is [the one-joint argument](expander_reverse_width.md#1-a-descent-with-an-explicit-lower-bound).

Let \(J_t\) be the union of T and all simple paths between two different T sites, internally off T, of price through t. For some \(R/4\le t\le R/2\), writing b for the number of sites of \(J_t\) missing any F incidence, we claim
\[
 \boxed{\quad |V(J_t)|\ll 1+m+z,\qquad
      b\ll_\delta k+(1+z)\ln(2n)/D+(1+m+z)D/R .\quad}            \tag{2}
\]
In particular after costing b additional sites we retain a whole part of this graph with no further F exits. The other contacts in G lead only to the one-joint components of §2. We do not charge an arbitrary number of different neighbors of a joint as different boundary sites of \(J_t\).

## 3. Boundary and growth

For \(1\le t<R-D\), every component with edges of the edge complement \(E(F)-E(J_t)\) meets \(V(J_t)\) in at least two distinct sites. Indeed take any of its edges on a simple path with distinct ends in T. Use the excursion containing the edge between successive visits of that path to \(V(J_t)\). All its edges lie in the same complement component.

Let \(b_t\) be the number of F-frontier sites of \(J_t\). By the [binary incidence proof](expander_front_rank.md#1-lower-bound-for-any-edge-wave) the rank of the mixed parities is at least \(b_t/2-k\). This proof applies to disconnected F as well: the bipartite incidence graph has at most k nodes from \(J_t\), at most \(b_t/2\) nodes from the complement and \(b_t\) edges. Include isolated T sites among the nodes on the first side. Pairing a prescribed even set inside each component still works.

Every short F generator of length at most D sharing an edge with \(J_t\) is contained in \(J_{t+D}\). Indeed take the T path witnessing the old edge. The cycle meets this path at least twice. Insert the excursion between successive path hits that contains a given new edge, replacing the old subpath between its two distinct ends. It may meet T internally. Split at all T visits. The resulting simple paths still have distinct tips and length through \(t+D\). This accounts for the given edge, with no assumption about simultaneous substitutions. Consequently
\[
             |E(J_{t+D})|-|E(J_t)|
                          \ \ge\ b_t/4-k/2-\tau_D(F)/2 .        \tag{3}
\]

Use [the private order test](finite_private.md#1-local-lemma) on \(J_t\) inside F, at one unit, marking T, missing F stars and F-low sites. If a bounded private open set is supplied then a path witnessing one of its incident edges traverses that set between its true contacts, since T misses the open set. Both unit choices are proper paths through \(t+O(1)\) at the original ends. This is prohibited through \(3R/4\) for large n. Thus
\[
                         |V(J_t)|\ll 1+m+z+b_t
                            \qquad(t\le3R/4).
\]
The hereditary linear edge bound is valid by strict comparison below N, averaging if needed as in [the marker test](expander_cell_wave.md#3-a-local-unit-change-reached-cheaply). If \(|V(J_t)|\) were above a sufficiently large fixed multiple of \(1+m+z\) for some \(t\le R/2\), it stays above it and (3) would give multiplicative growth by an absolute positive fraction. There is room for more than \(C\ln(2n)\) steps before \(3R/4\) for any fixed C, a contradiction. This proves the order bound uniformly through \(R/2\).

Finally sum (3) at steps of D beginning at \(\lceil R/4\rceil\) and ending with the enlarged budget still through \(R/2\). Use the uniform order and edge bounds and (1) to obtain (2) by averaging. The proof never assumes geodesic bisection or full short span survives in G.

[Controls](return_volume_check.py) and [receipt](return_volume_check.txt) test the block and return-core estimates and the inclusion of each individual short excursion.
