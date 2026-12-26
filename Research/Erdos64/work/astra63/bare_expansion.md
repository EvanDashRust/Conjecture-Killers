# Expansion costs a positive fraction of the original bare stars

Use the [bare order theorem](odd_core_order.md) in its region U with original core \(\mathcal D\), packing sites T and the same full geometric assumptions. The meanings of lost incidence in this note and in the order theorem are the same. A site of a subgraph is damaged if it has an incident edge of \(\mathcal D\) missing there. Missing W interiors are not counted in this definition.

## Expanding blocks

There is an absolute \(\epsilon>0\) within these proofs such that the following holds. Let J be a 2-connected subgraph of \(U-T\) of order n and vertex expansion at least \(R^{-2}\), with R a sufficiently large integer,
\[
                  \lceil\log_2(2n)\rceil\le R,\qquad n\ge R^{1000}.
\]
Write d for its number of damaged sites. Then
\[
                   d+O((1+\Delta(J))R^{327})\ \ge\ \epsilon n.   \tag{1}
\]
In particular \(d\ge\epsilon n/2\) for all sufficiently large n with \(\Delta(J)\le n^{1/2}\), without a fixed degree cap. There is also a more precise version. If the deleted sites in the stable construction have at most b neighbors in the retained graph, one may use \(O(R^{325}+bR^2)\) as the loss in (1).

By [the stable expander construction](stable_expander.md) there is a graph E obtained by deleting at most \(R^{325}\) vertices, with a central 3-connected skeleton L in a block B. Its modulus H has an odd prime divisor q, by the [cycle spectrum](outside_residues.md#fixed-returns-and-the-cycle-spectrum) and dyadic exclusion. Every represented link in the central block has a two-terminal network of through prices divisible by q, since \(H\mid2w\) for each price w. Its only incidences in B to the rest are at its two anchors.

All sites of E off B lie in components hanging at a single B site. Each such component has a neighbor in the deleted set by the 2-connectivity of J. Thus at most b components occur. Each has \(O(R^2)\) sites, by the block centroid and expansion bounds there. At most
\[
                 d'=d+2b
\]
sites in B are damaged, charging the contacts to the deleted set and the joints of the discarded components. Also \(n-|B|=O(R^{325}+bR^2)\).

Call a link exceptional if its open interior contains any damaged site of B. There are at most \(d'\) of them. By [the order theorem](odd_core_order.md) the total order on those links, even charging both anchors per link, is \(O(d')\). For every other link the [odd slot theorem](odd_slot.md) gives a path of at most 17 edges. Its internal vertices are actual original bare bivalents. Delete the exceptional links from L, keeping all its vertices. In the resulting simple graph low degree can occur only at at most \(2d'\) of their endpoints. The [subdivision bound](stretched_branches.md#conclusion) gives \(|L|\le62d'\). It gives 2-degeneracy on those remaining links too, so their number is at most \(2|L|\). Consequently \(|B|=O(d')\), proving (1) since \(b\le\Delta(J)R^{325}\).

This deduction needs both the **odd divisor**, supplied by the stable interval, and the **linear** charge inside the exceptional links. An order bound growing with the price of a private hanging component would not give (1).

## Fragmentation

Take any family of bare graphs \(G\subseteq U-T\) of growing order n, with d sites losing original core incidences. Suppose the G degrees at a uniform site are uniformly integrable. For every fixed \(\eta>0\), deleting
\[
                            O(d)+\eta n                           \tag{2}
\]
edges suffices for components of bounded order, with the coefficient of d independent of the uniform integrability cutoff. The order bound may depend on that cutoff and on \(\eta\).

Here are details of the adaptation of [the degree truncation and block argument](integrable_ends.md#splitting-and-counting-contacts-in-blocks). Delete at most \(t n\) edges to bound degree by a fixed \(\Delta\) by uniform integrability. In the result split recursively at cuts of fewer than \(a s/\log_2^2(2s)\) edges for smaller side s, a sufficiently small constant depending on t. The cost is at most \(t n\) by charging every site on the smaller side, halving sizes at successive charges. Mark the original losses and the endpoints of all removed edges, in all \(d_0\le d+4tn\) sites.

Every nonbridge block P of a remaining component inherits the edge expansion lower bound, with an absolute change of constant, by extending a cut to include each attached branch with its base. The smaller side can only increase and \(\inf_{v\ge s}v/\log_2^2(2v)\gtrsim s/\log_2^2(2s)\). Thus for \(u=|P|\) we have vertex expansion at least \(c a/(\Delta\log_2^2(2u))\). Use \(R=\lceil C_{\Delta,a}\log_2(2u)\rceil\) in (1). For all \(u\ge M\), with M large for the chosen fixed constants, at least \(\epsilon u/2\) vertices in P have losses from \(\mathcal D\). All of these are marked or nonprivate corners (cutvertices of the remaining component in that block).

Let L count such large blocks and let V denote the sum of their orders. The nonprivate corners number at most \(2L+d_0\), counting multiplicities at large blocks. Indeed in the block incidence tree every direction out of a large block center through a nonprivate corner leads to a marked site. Otherwise a nonempty side of the original return core off T has only that corner as an exit. In this check even if the corner itself is marked we can use it, and if no site in that direction is marked every site beyond the corner retains its entire original star in the remaining graph. The one-exit side is impossible since every site of \(\mathcal D-T\) is on a return between distinct T sites. Take the minimal subtree spanning the large centers and the marked sites in each tree. The sum of degrees of large centers there is at most \(2L+d_0\) by the leaf count. This gives the claimed bound. Marked private corners cost at most \(d_0\).

We obtain \(\epsilon V/2\le2L+2d_0\), and hence \(V=O(d_0)\) on increasing M. Delete all edges of these large blocks for \(O(V)\) by the hereditary linear bound on dyadic-free graphs. In the remaining block incidence trees give weight one to physical sites. Repeatedly remove a deepest subtree of weight at least k, selecting its root, so there are at most \(n/k\) roots. Delete edges at selected vertices and all edges of selected blocks. This costs \(O((\Delta+M)n/k)\), and leaves components of order below k. Choose t sufficiently small in terms of \(\eta\), then k sufficiently large after fixing \(\Delta,M\). This proves (2).

## Consequence and limitation

For \(d=o(n)\) this is edge hyperfiniteness. A uniform-site local limit is locally finite by uniform integrability, is infinite and has no nonempty finite part behind at most one vertex. The last two claims use the original return property and transfer of complete bare stars. For each fixed radius, the neighborhood of the marked set is negligible by iterating uniform integrability. The same [separating-ball argument](integrable_ends.md) gives at most two ends almost surely. Only the bounded-component approximation and tightness of finite balls are needed there.

The hypothesis here is on actual numbers of damaged **sites**. A small outside set of hubs can cause losses at many other sites. Likewise a hereditary linear degree bound by itself does not imply uniform integrability. These two issues prevent applying the conclusion unconditionally to arbitrary regions separated from the packing by small vertex sets.
