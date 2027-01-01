# From a terminal test at one anchor to all paths off a small set

1 January 2027 UTC. Finite graph argument for the [fixed-modulus group calculation](shared_mark_groups.md). It uses a two-connected graph with a distinguished artificial exit y. Even if y represents many physical labels, cuts at y are handled in the **original deletion of y**, without assuming that its removal preserves 2-connectivity. No cycle or path using y is interpreted as a physical cycle.

## 1. Terminal hypothesis and conclusion

Let H be a finite simple 2-connected graph with an edge \(xy\), and let \(S\supseteq\{x,y\}\). Take a site set M disjoint from S. Assume the following two bounds, for nonnegative integers t and B.

* Every simple \(x,y\) path avoiding the edge \(xy\) visits at most t members of M.
* Every nonempty connected U disjoint from S with exactly two outside neighbors and **no incidence to y** has at most B sites. It suffices to bound \(|U\cap M|\) by B.

There is a 2-connected subgraph D containing S built of one cycle through \(x,y\) and at most \(|S|-2\) ears with pairwise disjoint open interiors. In particular \(V(D)-\{x,y\}\) is covered by at most \(|S|\) pairwise disjoint simple paths in \(H-\{x,y\}\), allowing single vertices. **Every simple path in \(H-V(D)\)** visits at most
\[
                         20(t+B+1)                              \tag{1}
\]
members of M.

For the construction start with any cycle containing \(xy\). For a missing site of S take two internally disjoint approaches to D hitting different first contacts, by the fan lemma, and add the resulting ear. This preserves 2-connectivity. The initial cycle cut at \(x,y\), and just the open interiors of the new ears, give the path cover. No length bound is needed for an individual ear.

Every simple cycle in H visits at most \(2t\) sites of M. Use two disjoint approaches from x and y to distinct first contacts on that cycle and then either arc. Allow a trivial approach if the corresponding start lies on the cycle. The approaches are disjoint because H is 2-connected. Both arcs give actual simple \(x,y\) paths in H, with zero M charge if one is just the edge \(xy\). This bound also covers cycles through the artificial exit.

## 2. Removing the small two-contact pieces

Take all inclusion-maximal U of the second bullet. They are disjoint and pairwise nonadjacent. Indeed any nonempty subset off S has at least two outside neighbors, since it misses two specified sites and H has no cutvertex. If two maximal sets intersect, exterior-neighbor submodularity bounds their connected union by two neighbors, and the union still avoids S and \(N_H(y)\). If they are disjoint and adjacent each absorbs a neighbor of the other, with the same conclusion. Both contradict maximality.

Replace each such U by an edge between its two contacts. Group coincident edges, including an existing direct edge, into just one edge. Call the resulting simple graph L. Keep all S sites. Any simple route with ends outside the removed sets projects to a simple route in L by deleting interior sites. Indeed every visit through one such U between retained sites uses its two different contacts, with no other exit. A cycle in L lifts simply by choosing one actual passage per edge, since all interiors are disjoint and only successive contacts occur on that cycle. These facts hold for paths avoiding any specified deleted retained sites as well.

Let P be a simple path of \(H-V(D)\) lying in **one block of \(H-y\)**. First suppose the block is a nonbridge. Trim any initial and final portions of P in removed sets, projecting the rest to \(P'\) in L. Each trim costs at most B sites of M. If the entire path is in one such set its charge is at most B. If \(P'\) has at most three vertices, it uses at most two complete removed-set passages. Thus a direct bound in this case is \(4B+3\).

**Inseparability of the surviving path.** After any deletion of at most two sites of L, all surviving sites of \(P'\) are still mutually connected. If y is deleted, use the original block of \(H-y\) after at most one other deletion and project the resulting connections. Otherwise every component of the deletion in L contains a surviving S site. For if a component A did not, restore all removed sets incident with A. Its enlargement in H is connected, disjoint from S, with outside neighbors only among the at most two deleted sites. It has no y incidence since y survives outside the component. Thus it is contained in some maximal U, impossible since it contains a retained site. If at most one site of D was deleted, all surviving S sites are connected using D and projection (including the case of only one survivor). The possibility of no surviving S sites was excluded by the survival of y. Finally if two sites of D were deleted, \(P'\) itself survives intact because its sites are actual sites of P outside D. This proves the assertion.

## 3. Counting the marks inside one block

When \(P'\) has four or more sites, pass to a 3-connected torso retaining the entire path as in [the prescribed-edge argument](../path_packing.md#the-prescribed-edge-fact). At any separation of order at most two keep the side containing the path sites, including separator sites. They cannot straddle both open sides by inseparability. If the separator has two sites with a connecting passage through the discarded side, add the missing edge there. If that edge already exists keep the old one. The projected paths preserve inseparability, and a simple cycle lifts by expanding the new edge when used. Repeating this strictly decreases the order until the remaining simple graph is 3-connected. No edge of \(P'\) is discarded or replaced by a formal edge.

For each edge of the directed path \(P'\), charge the M sites on the actual P portion it represents, counting the initial retained endpoint and omitting the final endpoint. These disjoint charges sum to the marks on the untrimmed part except possibly for the last site. Any one torso cycle has total such charge at most \(2t\). Indeed first lift it through the successive separations. Every used edge of \(P'\) is kept. In the final lift from L to H take **the very same** P passage on each such edge, in the direction the cycle requires. Each charged endpoint is counted only once even when the directions on the cycle differ from the displayed path order. The result is a single simple cycle of H.

By [Locke's path-cover theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363), ten simple cycles cover each path edge at least four times at connectivity three. Therefore the charge sum is at most \(10(2t)/4=5t\). This is the covering input behind [fixed k on a path family](../four.md#1-fixed-k-on-a-path-family), here applied after establishing the needed torso explicitly. Including the initial and final trims gives \(5t+2B+1\). Combining with the short projected path and the trivial bridge case, a bound valid on every path in one block of \(H-y\) and missing D is
\[
                           5t+4B+3 .                            \tag{2}
\]

## 4. A path through many blocks

The graph \(H-y\) is connected. Root its block/site incidence tree at the actual vertex x, taking bridges as blocks. A simple path P in \(H-V(D)\) traverses a chain of distinct blocks in this tree, possibly just one. The endpoints of the tree route are the two actual endpoints of P. Within a block, other articulation sites may be visited without a block change.

Pay (2) on its first and last blocks and on the block at the least common ancestor of the two endpoints if that ancestor is a block center. Charge repeated blocks only once. The remaining blocks form at most two chains directed away from x. Each of the corresponding nonempty path portions, between its two end articulations c and d in that order, occurs unchanged on a simple \(x,y\) path in H.

Indeed take a path from x to c through the preceding blocks of the incidence tree. Use the portion from c to d. Beyond d there is at least one block of the original route farther from x, since the endpoint block was removed. The component of \((H-y)-d\) containing its open side must have an edge to y by connectivity of \(H-d\). Use that side to reach y from d. The outside approaches are in disjoint branches of the tree and meet the selected portion only at c and d. This proves the claimed individual extensions. They need not be simultaneous.

Each of the two portions therefore costs at most t, giving \(3(5t+4B+3)+2t\le20(t+B+1)\), as asserted. The small-piece hypothesis was used only at true two-neighbor sets avoiding y. Treating a set with boundary \(\{y,v\}\) as if it had just two physical contacts before merging labels would be invalid.
