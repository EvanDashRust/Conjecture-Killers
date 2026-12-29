# A simultaneous price theorem for minimum Steiner forests

This uses the same underlying forest-shortcut geometry as [short forests](short_forests.md) and [the compact spine](compact_spine.md). Here the ambient graph may be disconnected or have cutvertices. We need simultaneous real interval prices even when the forest length is linear.

29 December 2026 UTC. Written compactness argument. No restriction on the circumference, number of blocks, or the size of an unvisited exterior component. The order and physical hypotheses in [the two-terminal estimates](physical_tile_cut.md) are retained. In particular this is a sequence theorem with no numerical cutoff.

## Statement

Let n tend to infinity. Consider finite simple dyadic-free graphs R of order at most n. Assume all finite order comparisons below are licensed. It suffices that \(n\le N\) for the [one-defect minimum](terminal_comparison.md#exact-reduction). Let A be \(o(n)\) terminal sites including every site of degree below three. Suppose the degrees in \(X=R-A\) are uniformly integrable relative to n, meaning
\[
        \lim_{D\to\infty}\limsup \frac1n
                \sum_{u\in X:\ d_X(u)>D}d_X(u)=0 .
\]
There is no bound on the sum of the degrees in R at A.

In each connected component take a tree containing all its terminals with the fewest edges, leaving the tree empty if there are no terminals. Call their union T. Use as nodes all terminals and the sites of degree at least three in T. Between successive nodes take the maximal chains P, of lengths \(\ell_P\) in edges. Thus every internal site of a chain has degree exactly two in T.

**Claim.** For an absolute \(\eta>0\), each chain can be given an interval \([a_P,b_P]\) of actual simple passage lengths between its ends such that
\[
                \sum_P (2a_P-b_P+\eta\ell_P)_+=o(n).            \tag{1}
\]
Singleton intervals are permitted. The passages avoid all nodes except their own two endpoints. They use pairwise private interiors and distinct edges across the entire forest. In particular every simple circuit made from the compressed chains and additional paths external to R, meeting R only at nodes, uses its intervals simultaneously.

It is enough to prove (1) along further subsequences of any contrary sequence. The choice of intervals involves only finite minima. We can assume T has order \(\Omega(n)\), since otherwise the trivial choices on the original chains suffice.

## 1. What edge minimality gives

Every leaf is a terminal. Hence the number of nodes, their total degree in T, and the number of chains are all \(O(|A|)\) by the tree degree sum. In particular for each fixed r the sites of T at T-distance at most \(r\) from a node number \(o(n)\).

Each chain is a geodesic in R. If a shorter path joins two of its sites, remove the intervening section, dropping the open interior. The two resulting terminal-bearing parts can be reconnected by the shorter path, taking a tree of the resulting union even if it has other intersections. The number of edges decreases.

More generally let \(x\in T\) have T-distance greater than r from all nodes, and let \(y\in T\) be at R-distance at most r from x. Then
\[
                              d_T(x,y)=d_R(x,y).
\]
They are in the same tree because they are connected in R. If the unique tree path were longer than \(d_R(x,y)\), delete its initial section of length \(d_R(x,y)+1\), dropping its open interior. This section has no internal node by the distance condition. Again the shorter path from x to y reconnects the two sides more cheaply. In particular on this ball the T sites lie along the same unbranched chain, and no terminal occurs. This uses the presence of **all** terminals in the respective trees.

## 2. Taking integer coordinates to the limit

Orient each chain by any choice of a starting endpoint. Give each vertex of X a nearest chain in its R component, breaking ties arbitrarily, and leave vertices with no chain unassigned. Assign distances in R, not distances restricted to X. On each oriented X edge whose ends have the same assigned chain, record the difference of their distances from that chain's starting endpoint. Record a distinct flag on edges without such agreement. Keep the T directions, the nodes and flags for vertices adjacent to A. These are finite-valued marks. The assignments only need to be compared on neighboring sites.

Take a subsequential rooted local limit at a uniform X site. Here \(|X|=\Omega(n)\), so the uniform integrability assumption gives tight ball sizes and the limit is a locally finite unimodular graph. See [the finite-root construction](bounded_interval_packing.md#1-delete-a-sparse-set-and-recover-almost-every-star). A positive fraction of roots lie in T.

Almost surely in a limit component containing T, the following hold.

* The T marks form exactly one oriented double ray. No terminal-neighbor flag occurs. All ambient degrees are at least three.
* Every edge has an integer difference in \(\{-1,0,1\}\), these differences integrate to a global integer coordinate up to a constant, and that coordinate advances by one along the double ray.

Indeed a typical T site in the approximation is arbitrarily far in T from every node. In its R-ball of radius r, every assigned nearest chain must be its own, since every competing T site used for the assignment would be within \(2r\) of the original site. Use the preceding argument with \(2r+2\). No terminal is in the slightly enlarged ball. All edge differences there come from a single distance function, advancing by one on the line by its geodesic property. Every fixed radius thus has the assertions at a T root. They hold at every T site almost surely by visibility of invariant local failures, and checking every finite cycle suffices for the global coordinate.

Write the line as \((x_i)_{i\in\mathbb Z}\), giving \(x_i\) coordinate i. Each coordinate fiber is finite almost surely. In fact send one unit from each ambient site to the unique line site with its coordinate. This transport is invariant under additively shifting the coordinates. Its mean sent is at most one, so the event of an infinite receiver has zero probability, and by visibility no such receiver occurs. Conditional on being a line site, the law is stationary along the oriented line, by sending a rooted test to the next line vertex.

## 3. Finite sections with small boundary

For any small \(\epsilon>0\) choose a fixed B large enough that a line root has fiber size above B with conditional probability less than \(\epsilon\). For any positive d the same bound holds at the line site d steps ahead. In the induced graph between the two levels, inclusively, take the component containing the line section of d edges. It is finite. Only sites in the first and last fiber can have lost incidences. With probability at least \(1-2\epsilon\) at most \(2B\) sites, including both endpoints, have to be marked. The distance between the endpoints is d and the terminal core contains the line section.

Take d a sufficiently large fixed integer after B and \(\epsilon\). By [unit variation on a through core](physical_tile_cut.md#a-through-core-either-varies-by-one-or-is-short) there are two actual terminal passage prices differing by one. By [the damaged margin](damaged_margin.md) the maximum p satisfies
\[
                             p\ge(2+\eta)d
\]
for one absolute \(\eta>0\), using the connected version with total deficit at most \(6B\). These are applied on finite sections. Take also \(1/d<\epsilon\). After d choose a fixed H so that with probability at least \(1-3\epsilon\) both the boundary bound and order at most H hold at the line root.

Transfer the following finite test to X. From a candidate T site take d steps along one chain avoiding nodes. In the subgraph of edges with assignment agreement, using the recorded coordinate relative to the candidate, take the connected part between levels 0 and d containing this section. Require order at most H, at most \(2B\) sites of degree below three in the part or distinguished as endpoints, and no T site in the part except the prescribed section. Require matching orientation and unit advance there. This is a bounded-radius test since one can stop at \(H+1\) vertices. In the limit it succeeds with the indicated probability. Thus apart from at most \(4\epsilon |T|\) starting sites, the same is true in the finite graphs for large indices. Nodes and short end losses cost \(o(n)\). Here \(|T|\) counts sites. All accepted sections have the same distance d in their parts by the coordinate differences, and the two finite price assertions hold there.

On each chain select a phase modulo \(d+1\) maximizing the number of accepted starts, and take all starts of this phase. The parts are vertex-disjoint. On different chains this follows from the assigned-chain partition, on one chain from disjoint level intervals of the same distance function. None contains any other T site. Each chain has at least its number of accepted starts divided by \(d+1\) selected parts. Altogether at most \(O(\epsilon n)+o(n)\) tree edges remain uncovered.

## 4. Simultaneous prices

On a chain with at least H selected parts reserve H for their consecutive pairs. These provide a full interval of width H. Successively insert either the minimum d or maximum p of each further selected part. The price difference is at most H, so the sum stays an interval and each such insertion reduces the signed cost by at least \(\eta d\). Outside the selected parts use the original tree edges. On chains with fewer than H parts just keep the tree path throughout.

For each chain the resulting positive-part cost in (1) is at most \(O(H^2)\) plus \(1+\eta\) per uncovered edge. Every genuine choice uses the original section endpoints and misses all other retained tree sites and all other selected parts. Thus the choices remain valid simultaneously. The total \(O(H^2)\) charge per chain is \(o(n)\) for fixed H. The remaining limsup relative to n is \(O(\epsilon)\) with an absolute coefficient. Let \(\epsilon\) tend to zero to prove (1).

The argument allows forests of many components and completely different parts on different chains. It does not claim that the Steiner edges are cyclic in the ambient graph or that an abstract path through their nodes is a physical cycle. Those conditions are separate in [the application to double rays](finite_block_mass.md). The proof is conditional on the written physical variation and damaged-margin inputs and is not a formal verification.
