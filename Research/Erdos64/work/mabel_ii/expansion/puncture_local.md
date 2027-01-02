# Short distances after small deletions, or a long connected puncture

2 January 2027 UTC. This is a reduction for the [terminal turn tests](radial_turn_scale.md). It gives a second route from **unrestricted** long connections in a damaged graph to those tests. The puncture need not have been connected in the initial comparison. The conclusions on finite distances are conditional on the absence of the first alternative.

## 1. A finite metric statement

Let X be a connected finite graph with bisection at \(T\ge1\). Let F be any set of f sites. Suppose \(u,v\notin F\) have a path B of length b in X, and a finite distance d in \(X-F\). Put \(r=\lceil 10(T+1)\rceil\) and \(M=(2r+1)(f+b+1)\). Then either
\[
                                  d\le 2M
\]
or there is a connected set Y of at most M sites, containing both u and v, and a geodesic in \(X-Y\) with both ends adjacent to Y and length at least
\[
                              (d+1-2M)/M .                       \tag{1}
\]

Take the component Z of \(V(B)\) in the graph on \(V(B)\cup F\) joining pairs at X-distance at most \(2r\). Put \(F'=Z\cap F\). A shortest \(u,v\) route P in \(X-F'\) exists. Every point of P is within X-distance r of Z. Otherwise take its centered subarc of radius \(2\lceil T\rceil\), available since the endpoints are in Z. A shorter competitor for that subarc would avoid \(F'\), so it is geodesic in X. Compare with the walk around its two flanks through B, erasing loops. An approach of cost through T to a flank would miss \(F'\) and contradict geodesicity of P. An approach to B would contradict the initial distance. This proves proximity. No point of P can therefore be in \(F-F'\), by the definition of the component. Its length is d.

Join up Z along one shortest X route for each edge of a spanning tree of the distance graph there, giving a connected Y of order through M. At most M vertices of P lie in Y, including both ends. The surviving runs between hits are geodesic in \(X-Y\) since \(F'\subseteq Y\), and both ends see Y. There are at most M runs with at least \(d+1-M\) sites in total. The longest has length as in (1). This is a variant of [the same-neighbor argument](angle_puncture.md#1-one-cluster-of-a-disconnected-deletion-suffices). It uses only bisection in X, not in any deletion.

## 2. Two regimes

Use a sequence of simple 2-connected dyadic-free X on \(n\le2N\) sites with the strict numerical comparison, subpower original low count and the rank and bisection inputs already specified in [the connected-label proof](angle_cluster.md#1-hypotheses-and-the-first-hit-test). After passage to a subsequence one of the following holds.

* A connected set of \(n^{o(1)}\) sites gives an [angular geodesic](radial_turn_scale.md#1-result) of length \(D\ge n^\epsilon\), for some fixed \(\epsilon>0\). Under the further stated inputs this entails degree at least \(D^{2-o(1)}\) at one final label, or \(D^{1-o(1)}\) separate private parts with one price at least \(D^{1-o(1)}\) in each and the actual last-label widths subpower through their stated cap. With [two-color receivers](shared_rank_colors.md) the sum of the degrees at vertices of degree at least \(D^{1-\delta}\) is at least \(D^{2-o(1)}\) at each fixed \(\delta>0\).
* For **every** \(F\) of subpower size, all pairs at subpower X-distance that stay connected in \(X-F\) have subpower distance there. This includes the uniform assertion at any prescribed subpower bounds on f and b. It says nothing about a disconnected pair.

The second assertion follows from §1 if there is no subsequence of the first kind. Conversely the second excludes the first since the ends could originally be joined through Y at cost at most \(|Y|+1\). The same reasoning can be used on physical blocks with their own inputs. An angular outcome there makes a claim in the actual graph being tested. Passing from a formal added edge to such a claim requires a separate comparison.

## 3. Fixed-rank demands with no pairing specified

In the second regime consider disjoint sets of sources and sinks whose mutual X distances, including on the same side, are all subpower. No assumption on their cardinality is needed. In \(X-F\) for subpower f, any feasible demand of **fixed** positive rank q has a vertex-disjoint solution of total price \(n^{o(1)}\), with the ends counted in disjointness.

Build a small union of paths. At the root take one short joining path, possible by §2. From each node with fewer than \(q-1\) already deleted vertices, branch once for each site of its chosen path, deleting that site in addition to the previous ones. A joining path exists at every node by feasibility and the number of deletions, including when a terminal is lost. Take a shortest one. Depth is bounded, branching at every node is uniformly subpower, and the entire union thus has subpower order. After deleting any fewer than q vertices some route in that union survives, by following one hit wherever the current route is met. Menger gives the claimed linkage in the union. The same holds for internally disjoint paths between two specified nonadjacent sites, deleting only internal vertices. This argument does not give variable ranks by a uniform bound.

## 4. Projecting to a physical skeleton

Let T be a connected skeleton in X with actual link prices given by the shortest route for each link, allowing one marker at the price of a real exterior bypass. Assume that any simple X path between two skeleton sites projects, by reading successive visits, to a path in T of no greater price. Require the matching reverse statement for single paths. Choosing the indicated minimum passages for its distinct links must give a real simple X path with no extra skeleton visits. These conditions hold for the genuine exposed rigid occurrences of [the terminal proof](shared_rank_three.md#4-a-full-price-application-to-an-exposed-rigid-opening). In particular an exterior excursion through a marker is used just once.

Then for any deleted set of T vertices, weighted distances between surviving T vertices equal their X distances after the same deletion. Hence the second regime and §3 apply to T as well. If T has weighted diameter \(n^{o(1)}\), even after deleting \(n^{o(1)}\) vertices **and** \(n^{o(1)}\) individual links all finite weighted distances are subpower, provided maximum individual link cost is subpower. Indeed delete vertices first. In a component use a shortest-path tree of subpower height. Deleting l edges splits it into at most \(l+1\) trees of subpower diameter. A route through a simple chain of surviving trees has subpower cost. The short-demand argument works with these additional link losses too, by repeating the same comparison after the extra vertex deletions at each node.

[Controls](puncture_local_check.py) and [receipt](puncture_local_check.txt) concern the finite metric reduction and actual surviving connections.
