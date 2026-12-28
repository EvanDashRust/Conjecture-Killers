# Sparse projections when each crossing can use a wide slot

Work in a finite simple graph G. Each edge has a positive integer interval, possibly a singleton. Every independent sum around a simple circuit avoids the powers \(4,8,16,\ldots\). For example, these are licensed by private physical slots. A selected set F has excess (upper minus twice lower) at least one on each member and minimum width W. Give every edge outside F a single available price between one and J. Suppose \(J\ge1\).

For fixed positive integer s call an edge active if it belongs to F or lies on a simple cycle of at most s edges containing a member of F. A witness for an active edge is the edge itself if in F, and otherwise one such cycle. All lengths in this definition count logical edges.

## The projection lemma

Consider a simple graph H on disjoint connected branch sets in G, each with a tree of radius at most r in its own set. Realize every edge of H by a different active crossing edge between the corresponding sets. The trees can use arbitrary edges of G. Choose witnesses so that each witness intersects at most M of the chosen witnesses, **including itself**. In particular this holds with M equal to one for disjoint witnesses. Then for
\[
                     W\ge20(4r+1+s)J
\]
we have
\[
                      |E(H)|\le M\,2^{s+2} K |V(H)|             \tag{1}
\]
where K is an absolute constant. Take K such that every denser simple graph than K edges per vertex contains a balanced subdivision of \(K_{22}\), by [Luan, Tang, Wang and Yang, Theorem 1.2](https://arxiv.org/pdf/2204.12012#page=2).

Greedily keep at least \(1/M\) of the crossing edges with pairwise disjoint witnesses. Color the branch sets red and blue independently with equal chances. Keep a retained edge if both its ends are in red sets and all other branch sets meeting its witness are blue. Each edge has probability at least \(2^{-s-2}\) of surviving. Work with a coloring achieving the resulting expectation or better.

If (1) failed there would be a balanced 22-clique subdivision on the red sets. Choose four branch sites. For each of the six pairs route via three different spare branch sites private to that pair, using all 18 spare sites. This gives a balanced four-clique with \(p\ge4\) projected edges per branch.

Lift through the trees by their unique paths, using three-tip medians at the four branch sets of the subdivision. The paths meet only as prescribed since the branch sets are disjoint. A repeated contact has trivial arms to the median when two or three coincide. Each branch has at most
\[
                         p+2r(p+1)\le(4r+1)p
\]
edges. On each branch choose \(\lfloor(p-1)/2\rfloor\ge p/4\) pairwise nonadjacent crossing edges **between internal visits**. Thus the corresponding pairs of red sets are disjoint across all choices and avoid the four branch sites.

For each chosen crossing whose witness already has a selected edge on the lifted branch, keep that gain. Otherwise the witness is a cycle. It meets the branch in at least the two distinct ends of the crossing. Take an arc between successive hits of the branch in cyclic order containing a member of F. Its open part misses the entire subdivision, since the witness meets no used sets other than the two indicated internal sets. Replace the segment of the lifted branch between the two hits by this arc. The replaced segment lies wholly within the two visits and their joining edge. Thus these operations are disjoint, and retain the gains on all the other chosen crossings. No assumption that the witness is contained in a pair of branch sets was used. Vertices outside all sets are safe by the disjointness of the witnesses.

Each resulting branch has at most \((4r+1+s)p\) edges and at least \(p/4\) selected edges. Put \(B=(4r+1+s)pJ\). Its signed cost (twice lower minus upper) is at most B. By the interval inequality on a triangle containing that branch, the total excess of the selected edges of the branch is at most \(3B\). Indeed the excess of each selected edge is positive, and the rest of the triangle can contribute at most its total nonselected cost to offset these excesses. The lower price is therefore at least
\[
                          (p/4)W-3B\ge2B.
\]
This contradicts [the seven intervals](disjoint_rails_loss.md#seven-intervals). The final lifts are made on one simple cycle at a time.

For crossing edges already in F, (1) works with the smaller bound K times the order without any disjointness hypothesis. Use all the direct crossings in a balanced subdivision and omit the replacements. One may also separate these direct edges before estimating witness intersections.

## A uniform intersection budget on bounded neighborhoods

If every vertex of every chosen witness has original degree at most D, the intersection hypothesis holds with a constant depending only on s,D. At a site of the fixed witness, any intersecting witness through that site leads to its own crossing within s edges in the graph induced by sites of original degree at most D. All crossings are distinct. Thus \(M=2(s+2)(D+2)^{s+2}\) suffices. The hypothesis can also be imposed just on the graph in which all the witnesses are taken, even when that graph is not the one used for the physical degree comparison.

Use [the density argument](activation_density.md) for the small damage required to pass to bounded neighborhoods. Bound (1) itself is a graph-theoretic interval test. It does not use order minimality.
