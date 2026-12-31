# A cycle through a positive fraction of an exterior matching

31 December 2026 UTC. Finite graph extension of [linked matching traversal](linked_matching_traversal.md). The application gives a criterion for treewidth by proper paths bounded relative to **circumference** rather than the longest simple path, and also allows clipped costs. No graph order or degree assumptions are needed.

## 1. Cycle result

Suppose m pairwise disjoint paths have distinct ends in a graph B and entire open interiors outside B. Their \(2m\) tips X are node-well-linked in B. If \(m\ge10\), there is a simple circuit traversing at least \(m/10\) of the whole paths, using only them and B. Direct edges can be distinguished from ordinary B edges at the same pair, as in the path statement.

Compress each exterior path to a marked edge, retaining a marked rather than an ordinary edge when the two would be parallel. We may take the connected component containing all the tips. The [path theorem](linked_matching_traversal.md#1-statement) gives a simple path containing at least \(m/2\) marked edges, since replacing an ordinary parallel copy by the marked edge can only increase the count. Call the resulting simple graph H. The tips remain node-well-linked in H.

We give the needed two-site separation argument. A separation of H of order \(r\le2\) has one **closed** side containing at most r tips. Otherwise one can choose \(r+1\) different tips in each closed side with the two selections disjoint, since the two available sets have union X of size at least \(2(r+1)\). Such a linkage would need more than r separator sites. In the block-cut tree, weight only X and take a centroid. A cutvertex could not be the centroid: the hanging components there would each have at most one tip by this separation argument, and grouping two such tip-carrying components against the remainder would violate the same argument. At the centroid block each off-block attachment, together with its joint, thus contains at most one tip. The same holds in union at a single joint, by the grouping test. In particular no marked edge can belong to one of these off-block pieces, and the centroid block is nontrivial and 2-connected.

In the reduced SPQR tree of that block, include each joint's hanging mass at the joint itself, and assign each mass once at a bag containing that site. Again take a centroid. An expansion of an edge away from it has interior mass at most m, counting also the hanging terminals there. The opposite closed side contains at least m actual tips. Thus the whole link interior **with its two poles and their hanging parts** contains at most two actual tips. Indeed the pole hangings can be put on the link side in this separation without reducing the opposite closed side below \(m-2>2\). They have mass at most one per pole. At a parallel centroid, every such link interior has mass at most two. Group them to get at least three and at most four interior tips on one side, leaving more than two on the other, impossible. At a polygon centroid, assign each bag vertex its own mass and that of its following open link. These items have size at most three. A consecutive segment reaching at least three and at most five gives a separation at its two end vertices with more than two tips on each closed side. Pole hanging masses can be assigned to the chosen side as needed. This too is impossible. These are the usual [centroid properties of the block and SPQR trees](stable_expander.md#the-physical-graph-and-its-skeleton) with weights on the tips.

Consequently there is a simple 3-connected skeleton R. Each of its links contains at most **one** marked edge since the marked edges are disjoint and only two tips are possible there. Trim the path just obtained at its first and last visits to skeleton vertices. Each of the two removed portions contains at most one marked edge: before the first skeleton vertex only one open link and its hangings, or a hanging at that vertex, can be visited. If there were no skeleton visit the entire path could contain at most one mark. With only one visit it could contain at most two. Hence after trimming it projects to a simple R path with at least \(m/2-2\) marked links, each used by an actual through path containing its marked edge.

Give these R edges weight one and all others zero. By [Locke's cycle covering theorem](https://www.sciencedirect.com/science/article/pii/0095895682900363) some R cycle uses at least \(4(m/2-2)/10\ge m/10\) of them. Lift on the indicated through representatives, choosing arbitrary through paths on the other links. Different links have disjoint open interiors, so the cycle is simple. Expand all compressed marked edges. This proves the claim.

## 2. A bound using only the weighted circuit budget

Give G nonnegative real edge weights. Suppose on every simple cycle one can omit at most J individual edges and leave total weight at most U. From a family of exterior paths as above in G, at most
\[
                             10+10J+10U/D                       \tag{1}
\]
can have weight at least D for any \(D>0\). Indeed apply §1 just to that subfamily. Up to J of the traversed paths may lose a step. Every other one pays its whole cost. Weighting here is only on real G edges before any compression.

## 3. Circumference-relative terminal rank

Take a graph of large treewidth t. By [unrestricted cluster splitting](unrestricted_cluster_split.md) it contains two disjoint clusters joined by a matching of \(m=\Omega(t)\) edges with node-well-linked ends on each side. Choose the tips on the first side as the initial list of m terminals. On any split of smaller size s the second cluster and the matching supply s disjoint proper paths between the two sides of that split. Their interiors miss the first cluster. By (1), in the unweighted graph of circumference c, at most \(m/50\) have length greater than \(1000c/m\) for large m. This bound is per split. The one-half-rate pruning of [bounded rank §3](bounded_rank_treewidth.md#3-shortening-with-arbitrary-path-intersections) leaves \(\Omega(t)\) of the terminals with disjoint crossing rate at least one half on proper paths of length \(O(c/t)\).

One can also impose any fixed finite number of budgets as in §2, simultaneously, with \(J=o(t)\) for each. Enlarge the constants in the cutoffs, taking \(D\) of order \(U/t\) for each positive U and keeping just zero-cost members for a zero budget. After discarding the union of the exceptional paths in each split, the same pruning applies. In particular an ordinary logical opening with large treewidth t admits such a family at length \(O(M/t)\) and **true maximum physical price** \(O(M/t)\), by [the clipped circuit estimate](clipped_routes.md#1-scope). The circuit estimate does not require a qualified root. Only actual slot maxima on original matching paths are counted. A physical application of a chosen path is made one at a time or on disjoint supports.

This is a graph-theoretic condition in the opposite direction from [short terminal rank](short_terminal_rank.md). Its usefulness depends on the terminal cutoff available at the relevant t. It gives no numerical bound on the last physical obstruction.

## 4. Weighted consequence with two separate bases allowed

Using [Vivian 621 §§1–3](https://github.com/EvanDashRust/Conjecture-Killers/blob/8d7bc3574c346c5e5c0c9696dce153c76da3eabd/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-621.md) we obtain the following stronger version. Assign arbitrary nonnegative weights to the m marked paths, with sum W, and assume \(m\ge10\). Either use the one base of §1 or two disjoint bases with every marked path going between them, its whole open interior off both bases, and the m ends in each base separately node-well-linked in that base. Then there is a simple cycle through marked paths of summed weight at least \(W/10\). This needs no external closing paths or special endpoint reserve. There is no prescribed root on this cycle.

Indeed in the two-base case any separation of order \(r\le2\) restricts in each base to a separation of order \(r_i\), \(r_0+r_1\le r\), with at most \(r_i\) tips on some closed side there by its own well-linkedness. The two low sides have to agree in orientation. Otherwise there is a matching edge with its two ends strictly on opposite sides, since at most \(r_0+r_1\) of the m names have a tip in either designated low side. Thus the same closed-side test holds on the union of the bases and the direct marked edges. Work in their component containing all tips. The §1 decomposition places all marks on distinct links.

Any single marked edge in the compressed simple graph belongs to a nontrivial 2-connected block by §1, so lies on a genuine cycle even if a parallel ordinary edge was suppressed. This lifts to a cycle using the whole marked path.

If some mark has weight at least \(W/8\), use its cycle. Otherwise use Vivian's actual path of weight at least \(W/2\). Deleting the portions of this path up to the first and after the last skeleton vertex removes less than \(W/4\) since each contains at most one mark. Give the traversed links their actually used weights. The same cycle covering and lifting as in §1 gives at least \(4(W/4)/10=W/10\). The case \(W=0\) only needs a single cycle.

Consequently if every simple circuit can discard at most J marked supports and then pays at most U in total weight, delete the largest weights of the entire family, if necessary, until at most a fixed multiple of J have been omitted. For clarity, sort weights \(w_1\ge\cdots\ge w_m\), take \(r\ge20J\) integral and \(m\ge10\). Cap all weights at \(w_{r+1}\) if \(r<m\). Then
\[
 \sum_{i>r} w_i +r w_{r+1}
       \le 10(U+J w_{r+1}),
\]
by the weighted cycle. In particular \(\sum_{i>20J}w_i\le10U\), with the trivial empty sum convention. This gives a simultaneous bounded-exception bill over **all price scales**. It applies to the clipped circuit count in an ordinary logical opening without the terminal qualification on its root.

[Local checks](check_terminal_access.py) and [receipt](check_terminal_access.txt) exercise the orientation test, weighted end loss and clipping arithmetic. The structural proof remains a written argument.
