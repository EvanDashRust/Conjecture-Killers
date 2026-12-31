# From physical circumference to every path in a block

31 December 2026 UTC. This is a downstream consequence of [the physical circumference result](physical_circumference_power.md) using the local graphs of [the three-path reduction](three_path_reduction.md#4-retaining-every-relevant-path-inside-a-short-stretch-of-bags). The path being estimated has arbitrary endpoints. It need not be a shortest path and it need not be the passage between the ports of a body.

## 1. Statement

Use finite simple dyadic-free graphs and the one-defect minimum N, possibly infinite. For fixed \(\epsilon>0\) and fixed \(C_0\), a 2-connected graph of order \(n\le 2N\) with \(z\le C_0 n^{1-\epsilon}\) bivalents satisfies
\[
             \ell(G)\ll n^{1-\delta}                               \tag{1}
\]
for some \(\delta>0\). Here \(\ell\) denotes the longest simple path length. Both constants may depend on the given parameters. In particular the conclusion holds for genuine ordinary raw bodies and for any three-terminal block with only its terminals possibly below degree three. It also holds after any further deletions by taking the paths in the original graph.

The restriction to blocks matters. A sequence of consecutive two-terminal bodies joined end to end at cutvertices could have the sum of their price maxima on one path, without any cycle using two bodies.

## 2. Local projection

There is a finite deterministic estimate behind the result. No order or cycle exclusion is needed here. For a prescribed nontrivial simple path P with ends s,t, choose a shortest path of b bags meeting their bag sets in the reduced skeleton tree of [the three-path reduction §§2–4](three_path_reduction.md#2-a-tree-of-skeletons). Write \(c\) for the circumference. Then
\[
 b\le 2c+1.
\]


Indeed when \(b>1\), each consecutive adhesion pair separates s and t and misses both by shortestness. A cycle through s,t meets **both** sites of each pair, one on each s,t arc. A change of pair introduces a site not previously used in the list, since the bags containing each site form a subtree. Consecutive equalities require a bundle at each intervening node, and two bundles cannot be adjacent. This proves the bound, also clear for \(b=1\).

Use the true graphs \(F_i\) from the same reduction. For the i-th bag they contain its two immediate neighbors on the list where present, extending by one further bag beyond an adjacent polygon if possible. All off-list links are kept with their full physical expansions. Only the virtual links to more distant bags are omitted. Thus each central skeleton edge has a real representative path in \(F_i\), with distinct representative paths internally disjoint and avoiding all other central vertices. For completeness, in a direction beyond the center, an end bag with no omitted outer link stays connected on deletion of its incoming edge. If the outer link is omitted, that bag is rigid or a bundle and stays connected after deletion of both edges. This also supplies the connection around an intervening polygon.

With \(a_i=|V(F_i)|\), \(z_i\) its number of sites of degree below three, and \(c_i\) its circumference, one has
\[
      \sum_i a_i\ll n,\qquad \sum_i z_i\ll z+b,\qquad
                     |E(P)|\le \tfrac52\sum_i c_i .              \tag{2}
\]
Each site appears over an interval of the list after the off-list expansions. At most five windows count its first appearance. If that appearance precedes a window containing it, the site lies on the incoming pair of the window. New low sites occur only on the two extreme pairs. This proves the first two estimates.


Assign each physical edge to its bag on the list, including with that bag all off-list expansions there. In the central skeleton at i read in order the visits of P to skeleton sites. They are distinct. Between two successive visits the entire passage is on one skeleton edge, possibly the formal link to one side of the list. Consequently these visits form a simple path in this skeleton. The initial and final incomplete portions outside the central skeleton have no edge assigned to i. Indeed neither s nor t is an internal site of an off-list expansion, since each is present in a bag of the list. This treats without change a path arriving on one formal side, leaving on the other, or running through a common adhesion site. Zero or one visit contributes nothing.

Give each edge of the projected path its traversed length on edges assigned to i, and all remaining edges weight zero. In particular both formal directions on the list have weight zero, even if P in the ambient graph uses a long excursion there. Every simple cycle of this skeleton has weight at most \(c_i\). Lift it in \(F_i\), using exactly the prescribed traversals on all positive edges, any available real paths on the rest. These choices give a simple cycle. Two parallel edges of a bundle cannot both lift to a single physical edge since G is simple and the edge sets are disjoint.

For a polygon or a bundle the projected path's weight is thus at most \(c_i\). For a rigid skeleton apply [Locke's edge cover for a path](route_trim.md#arbitrary-logical-paths-and-packing) in the original simple 3-connected skeleton. Ten cycles cover each edge at least four times, proving a weight bound of \(5c_i/2\). This proves the last assertion of (2) after summation.

In fact a single lifted cycle at each contributing bag covers at least two fifths of its assigned price on P. Cycles chosen for windows at distance at least five on the list have disjoint edge sets but can share adhesion sites.


## 3. Local and aggregated savings

By [physical circumference](physical_circumference_power.md#1-theorem-and-qualification) in the original block one has \(b+z=O(n^{1-\eta})\) at some fixed \(0<\eta<1\), uniformly in P. For windows with \(z_i>a_i^{1-\eta/2}\) simply charge
\[
               \sum_{\rm bad} c_i\le n^{\eta/2}\sum_i z_i
                              \ll n^{1-\eta/2}.
\]
Every other window is a real simple dyadic-free graph of order at most \(2N\) with the stated local degree bound. The same theorem at parameter \(\eta/2\) bounds its circumference by \(O(a_i^{1-\rho})\) for a fixed \(0<\rho<1\). Concavity gives
\[
          \sum_{\rm good} c_i\ll b^\rho n^{1-\rho}
                              \ll n^{1-\eta\rho}.
\]
This proves (1).

The power bound can also be used on any collection of \(O(n^{1-\epsilon})\) actual blocks of total order \(O(n)\) with summed internal low counts \(O(n^{1-\epsilon})\), each block individually of order at most \(2N\). The sum of the longest path lengths has a power saving. Split the blocks at \(z_i=a_i^{1-\epsilon/2}\) and use the preceding proof of (1) on the good blocks with that fixed parameter. In particular, at a bounded number of travel demands per block this gives a simultaneous budget even if the maximizing paths used for the bounds have incompatible ends.

No estimate here asserts that a path in an arbitrary connected graph is covered comparably by its **circumference alone**. The position of b in (2) permits a loss across a long sequence of separators.


[Finite controls](check_block_path_power.py) on 375 synthetic trees of bags check the physical expansions of the windows, volume and degree counts, skeleton projections in 3,750 actual paths and lifted-cycle bounds. [Receipt](check_block_path_power.txt). These examples need no dyadic hypothesis and do not verify the asymptotic circumference input.
