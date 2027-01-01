# What remains after several deletions

1 January 2027 UTC. A partial graph need not inherit three-connectivity. This extends the zero-packing alternative of [the compulsory marker](one_marker.md) to distributed damage. It gives paths of **real** edges only.

## 1. Statement

Let X be finite and simple. Mark z vertices, and require that every nonempty set of unmarked sites leaving at least three vertices outside has at least three outside neighbors. Take a set F of edges. Suppose there is no simple cycle with three or more F edges.

* When F is a matching, its edges can **all** be covered by \(O(1+z)\) pairwise vertex-disjoint simple paths in X.
* For general F there is a collection of \(O(1+z)\) disjoint simple paths in X whose vertex union is a vertex cover of F.

There is no length bound in this graph assertion. A path can be one edge. The vertex cover need not have bounded order. The number of paths is needed because of parallel and serial pieces. This is an assertion about a zero LP, not about rounding a positive LP.

## 2. Blocks and pairs of vertices

Add up to three marks so the marked set has size at least three. The smaller graphs are immediate. By [the block forest argument](../astra63/nonisolated_layer.md#4-the-block-count-in-a-prefix) there are \(O(1+z)\) blocks, including bridges. Mark each articulation in every block using it. The total cost, including copies of earlier marks, is still \(O(1+z)\). Indeed the total degree at articulations in the block-cut forest is at most twice the block count. Pay every designated bridge separately. Inside a 2-connected block, both open sides of every nontrivial two-site separation contain a marked site. Otherwise the unmarked open vertices have no way out of the original graph except via the two sites.

Here are details of the decomposition we use on each 2-connected block. Keep real edges as such. Split at **any** separating vertex pair \(a,b\). For each component of the remainder take the induced graph on that component with a,b, replacing any ab by a new virtual edge ab. These simple pieces are 2-connected, by projecting paths after one deletion using the virtual edge when necessary. If there were just two components and no old edge ab, join the two new nodes in the decomposition tree, identifying their virtual-edge names. Otherwise place a central parallel node with an interface to each new piece, retaining the old ab if present, real or virtual. A prior virtual edge carried to a child or to the central node keeps its connection to the earlier piece outside. The central node has at least three incidences counting the possible real ab. Continue just on the new simple pieces. This process terminates with simple 3-connected nodes, triangles and parallel nodes. Crossing choices of separating pairs do not require a simultaneous laminarity assumption.

Each real edge is in just one node. For each original vertex the nodes containing it are connected, and the two sides of each tree edge intersect just in the two specified sites. Indeed these statements are preserved at the split. Both sides contain vertices beyond that pair, including at a link to a parallel node where the other component provides them. Any cycle in a simple piece expands through the relevant neighboring sides by one actual path per virtual edge. A specified real mark on that side can be used in the path. To justify the last assertion use a cycle in the original block through the mark and one real edge on the opposite open side, cutting between visits to a,b. If the prescribed edge itself joins a,b it can serve directly. Equivalently each whole side has a 2-connected completion by the pair, allowing a parallel pair. Different outgoing sides of a node are disjoint off the node, meeting it just at their own pairs. This verifies the simultaneous expansion when a cycle uses two virtual edges with one shared contact.

Choose one home node for each marked vertex containing it. Every tree edge has a home on either side since the open parts contain marks. Hence only \(O(1+\#\text{marks in the block})\) nodes have degree other than two or contain a home. Their summed degrees have the same bound by the tree degree sum. Call these nodes special. Between them there are at most that many chains of degree-two nodes.

## 3. The actual path cover

First let F be a matching. A three-connected node has at most three real F edges, by the quartet result and genuine expansion. In a triangle or parallel node there is at most one real F edge. Thus the special nodes cost only \(O(1+z)\) edges over the whole decomposition. In each nonempty chain charge also the first and last nodes with a real F edge, if present. It suffices to cover all real F edges in the open interval between those two, on each chain separately.

In that interval both neighboring virtual edges can be expanded through a real F edge. The [interior transitions](one_marker.md#3-the-interior-transitions) therefore apply. Each node has at most one real designation, and the full bijection transports a single incoming state across it using that designation. Start arbitrarily and propagate forward. Each transition uses only real edges and never repeats a vertex. In joining them, a returning visit would require two marked edges incident with the same persistent interface site. This is impossible by the [same persistence argument](one_marker.md#4-end-pieces-and-joining). We obtain one actual path for each such interval. At this step we have not used the virtual expansions on the two sides of a tested node as part of the path.

Different such paths can meet only at their interval boundary sites, at most four on each path. This follows from connectedness of the bags containing the site. Articulation and marked sites likewise occur there when their home lies outside the interval. Omit those boundary sites, charging any lost matching edges separately. We now have disjoint paths and \(O(1+z)\) further matching edges. Split paths at the endpoints of these few further edges, removing the endpoints and retaining the edges separately. No other matching edge is lost and the number of paths stays \(O(1+z)\). For arbitrary F simply do this on a maximal matching in F. Its endpoints cover F. This proves §1.

## 4. Use at a price prefix

If X was obtained in a qualified rigid opening by removing higher-price edges, one may mark their endpoints and the two original marker ends. More generally include any other lost-star vertices as prescribed. In a band beginning at s, with no genuine cycle containing at least three designations in X, [clipped paths](../astra63/clipped_routes.md#4-global-physical-consequences) give
\[
              \operatorname{matching}(F_s)
                           \ \lesssim\ (1+z)(1+M/s).
\]
One can replace the right side by any stronger verified simultaneous bound on the number of marks across the path packing just constructed. [One marker](one_marker.md) gives the much sharper loss of one prescription in that case.

A separate positive-LP bound on a partial graph follows by adjoining a 3-connected graph on the marks with just \(O(1+z)\) auxiliary edges, for example a wheel after padding the marks to at least four if possible. The enlarged graph is 3-connected, since after any two deletions every surviving component of the original graph must meet the surviving marks. Apply [matching packing](transversal.md) to the enlarged graph. In an integral packing at most the number of new edges occur in all auxiliary uses. Removing them splits those particular cycles into at most that many simple real paths. The paths here can share vertices but are edge-disjoint. Thus for the maximum real triple coverage \(\nu\) and \(d\) the maximum number of F edges on one real path,
\[
                    \operatorname{matching}(F)
                               =O(1+\nu+(1+z)d).
\]
The same upper expression works with a real fractional dual value in place of \(\nu\). This proof pays **no price** on an imaginary rim. Only a count of real paths obtained by cutting it is used. Neither the zero case nor this last bound promotes the post-deletion graph to an undamaged one.
