# A polynomial bound for the bare overhead

This checks the KKM packing, the good-core size bound, ordering, and the initial polynomial bound on R under the hypotheses of [strip frontier](strip_frontier.md). It does not by itself replace the final large-scale and small-scale counts. We give the boundary conventions explicitly.

## The good return core

Let P be the chosen skeleton path in a rigid opening, maximizing the sum of child counts. Count a varying child by its maximum traversable count and an exact child by zero. At a nonleaf the sum on P is the count m of this opening. Seams have two ends per side, a real pole has two internal arms, and the route crosses each seam once.

Within a band remove all interface sites, retaining them as boundary sites. This removes at most four interior skeleton sites, including the sites touching real pole links in the end bands. Keep just good internal edges in the rest, as in [band w repair](band_w_repair.md). In this graph T consists of **all** remaining skeleton positions on P. Temporarily subdivide each varying edge once and mark its subdivision site. These marks avoid T. By [Kakimura–Kawarabayashi–Marx, Theorem 2.1](https://www.cs.bme.hu/~dmarx/papers/kakimura-jctb-scycles.pdf#page=2), if p is the maximum number of vertex-disjoint T-paths containing a mark, there is a transversal of size at most \(2p\). It makes no difference to p if the interiors avoid T, by trimming around a hit. Convert each subdivision vertex in the transversal to **both original ends** of its edge before forgetting the subdivisions. With the interface sites this gives an original boundary Z of order at most \(4p+4\). Removing these original sites from the good graph removes every red T-path.

Take the return core on the surviving T, including isolated T vertices. Every edge in this induced core lies on a path joining distinct surviving T sites. Indeed two distinct core sites have disjoint paths in the core to distinct T sites by Menger, using a trivial arm at a T site. After a one-site deletion the surviving start other than that site has access along at least one side of its defining T-path. An edge between the starts cannot occur in those disjoint arms. The same argument excludes a hanging component with more than one joint. All edges of the core are therefore exact and good. By the exact-good path test their simple paths have bounded length H, independently of the omitted varying orders.

Root a DFS tree of each core component. Its depth is at most H. Each descendant region at depth i consists of that subtree together with all the components of the remaining good graph hanging at any of its joints. The different regions at a fixed depth are disjoint. Good edges out of the regions end in Z or at a strict ancestor. No good edge joins distinct regions at this depth. Components not attached to the core are irrelevant.

For any subfamily at this depth, take its regions and the incident good links, with their full expansions. Restore a bad link in full if both ends are in the retained union, including across regions. Truncate from the inside every bad link leaving the union. The band truncation gives a full incidence at its retained end and uses only its own discarded direction and the common apex z. Restore the relevant internal decorations. A terminal or exterior interface has been put into Z so every nonboundary site has its full required degree. In particular this uses all contacts of the hanging components, with no order bound on them.

The possible ordinary boundary is contained in Z and the core sites at smaller depths. **Use a nonisolated ordinary boundary site of degree at most two as payer.** Such a site always exists for a nonempty subfamily. Otherwise all sites other than z have full degree, after omitting isolated boundary sites. If z is unused omit it, and if z is a leaf prune it, leaving at most one bivalent neighbor. If z itself has degree two it is the sole possible exception. In every case the nonempty finite one-defect comparison is forbidden. The lifted cycles in the subfamily have the original prices by the bad-link argument. This proves existence of a payer without requiring that an incidence at z have a unique region owner. A whole bad edge between retained regions could involve two owners at that apex.

Every incident edge of the chosen ordinary boundary site belongs to a good link into just one region. Remove those at most two regions. Rebuild the new subfamily with the new truncations. The removed payer can never reappear since truncations occur only from the remaining **inside**, and its remaining good incidences were all removed. Hence at most twice the cardinality of the ordinary boundary many regions occur at the depth. With \(n_i\) core vertices at depth i this is
\[
                   n_i\le 2\bigl(|Z|+\sum_{j<i}n_j\bigr).
\]
The bounded depth proves \(O(|Z|)\) core vertices, including all the surviving T. This argument incurs no factor for the order of a hanging component, for the degrees of the ancestors or for the number of regions joined by bad edges.

## From ears to weighted paths

The packing may be taken with all ears internally avoiding the full P, because the artificial subdivided graph only used vertices away from the removed interfaces. A packed ear touching a P edge is that single varying link itself and costs at most one record per selected varying link when discarded. One may discard the ears touching ends of selected varying links as well at cost at most \(2k\), since the ears are vertex-disjoint. An unused ear has positive integral weight equal to the sum of varying child counts on it. Its exact-good stretches have uniformly bounded bare length. Consequently its skeleton length is \(O(\text{weight})\), and expanding by the chosen routes in its varying links costs \(O((1+R)\text{weight})\). No price of a W is charged to that length.

There are \(O(1+k)\) bands, using the one-band rerouting through a varying link in an otherwise entirely unselected triple of bands and the bounded-run result for bands with only exact incident links. In the rerouting step choose arbitrary paths in the two neighboring connected bands to join the new seam contacts to the retained outside choices. This loses no selected varying link. The number of band tips and the lengths of traversed exact seams are therefore \(O(1+k)\) in total. The preceding estimate yields
\[
                   \ell \le C(1+k+p_{\rm unused})
\]
for the bare length outside traversed varying children.

No unused ear can join two positions in one exact gap of P, by strict increase of the count. For a fixed pair of gaps they must occur in reverse order along P. Otherwise there are four distinct endpoint positions \(a<b<c<d\) with positive-weight disjoint ears from a to c and b to d. Use the prefix to a, the first ear, P backwards from c to b, the second ear and the suffix from d. This preserves all intermediate chosen counts because the discarded intervals ab and cd are both exact, while it adds two positive counts. All interiors are private. Consequently the ears for a gap pair form an ordered ladder. One simple path in the original skeleton uses all its ears by traversing them in succession, alternately using the gap segments between consecutive contacts on the two sides.

Apply [Locke, *Relative lengths of paths and cycles in k-connected graphs*](https://www.sciencedirect.com/science/article/pii/0095895682900363) to the **whole capped 3-connected skeleton**, giving each child edge its count and the parent edge weight zero. At \(k=3\), ten cycles cover each edge of the path at least four times. This supplies a cycle of weight at least two fifths of that path's weight. A cycle containing the parent edge has weight at most m directly. If the cycle misses that edge, use two disjoint links from the parent ends to distinct cycle vertices, stopping at first hits and allowing trivial links. Neither link can traverse the parent edge because both parent ends are starts. Each intervening cycle arc extends to a valid terminal path. The sum of the two arc weights is at most \(2m\). Thus every simple skeleton path weighs at most \(5m\). In particular the total weight, hence also the number, of the ears for a fixed gap pair is at most \(5m\). This uses 3-connectivity before expansion, with no assumption that the two rails of the individual ladder remain 3-connected. Consequently
\[
                      \ell=O(m(k+1)^2).
\]

## Polynomial bound

This estimate is needed only at branching nodes. Their numbers k of retained children sum to at most \(2m-2\) over the whole chosen traversal tree with m leaves. The local counts are at most m. Therefore all branching-node overheads total \(O(m^3)\). Leaves contribute \(O(m)\). At unary nodes the separate one-node bound with at most two holes gives constant overhead because only the selected varying link and at most one bypass can vary. Do not charge the cubic polynomial to each unary step.

The unary run bound and the small-bypass argument of [ratio route](ratio_route.md) now give
\[
           d\le C(L_0)m^3+C_* N_{\ge L_0},
\]
with \(C_*\) independent of \(L_0\). Choose a subroot maximizing d divided by count among all varying descendants of an initial root. Write its ratio R and count m. The corrected comparable-count calculation of [strip frontier](strip_frontier.md) bounds \(N_{\ge L_0}\le C' Rm/L_0\) whenever R is sufficiently large. The constants in this calculation depend on the bounded minimal varying shapes, not on the branching polynomial. Indeed the sums over the pruned unary chains still charge disjoint intervals of the chosen path of actual length d, including the intervening lower-order branches. A fixed sufficiently large \(L_0\) absorbs the last term. Thus \(R\le C''m^2\), so the same bound holds in terms of the original root's count without needing a global supremum over all instances.
