# A search separating long disjoint crossings at the price scale

31 December 2026 UTC. A topological restriction on the [permutation-rung problem](permutation_rungs.md). Only the two original orders are used. The resulting paths can have unspecified ends, as allowed by [the clipped path bill](clipped_routes.md). In particular this does not assert a solution of the prescribed-end permutation problem.

## 1. A priority search

Suppress all open rung interiors and unused rail sites. Use n distinct sites on each rail, joining corresponding sites by their rungs, a perfect matching. More generally allow the sites partitioned into k disjoint nonempty rails and matched arbitrarily, with a potential parallel rail edge treated as a different edge. There are no loops. Let r be the greatest number of matching edges on one simple path, with arbitrary endpoints. There is a depth-first search forest of height at most
\[
                               3r+k+2                              \tag{1}
\]
in vertices, and hence tree-depth and pathwidth bounds of the same order. Moreover the prefix cutwidth in **edges** of the first-visit order is at most
\[
                               2(r+1)+1 .                          \tag{2}
\]
The second bound is independent of k.

At a new vertex always visit its unseen mate before any further exploration. Thus every matching edge is a tree edge and its two endpoints are discovered consecutively. Consider the active stack S at any time. It is a simple path using at most r rungs, and occupies at most \(r+1\) consecutive rail segments in total, counting a single vertex as a segment. At most \(2r\) of its vertices are paired within the stack.

An unmatched-within-S vertex, except possibly the stack top, has its mate in a **finished child subtree** at that vertex. To see this, if the mate was discovered earlier, that mate was the parent of the present vertex, still on S. Otherwise the mate was the first explored child and has already returned. For different stack vertices these finished subtrees are different and have no connections to one another off S. Indeed all edges of an undirected depth-first search have comparable endpoints, and each such finished subtree has only stack sites as outside neighbors at this time. Deleting S leaves at most \(k+r+1\) components, since deleting its \(r+1\) rail intervals leaves at most this many rail pieces, all surviving vertices included. The finished mates therefore account for at most \(k+r+1\) further sites, and the top costs at most one. This proves (1).

To see (2), take any discovery prefix. Every edge from that prefix to an unseen site comes from the current stack. There are at most two such rail edges per stack segment, and at most one matching edge from the top. Ancestor bags give a tree-depth bound as usual, or use the active stacks as consecutive bags for a path decomposition. The argument requires no bound on the lengths of the original disjoint rungs.

## 2. A consequence on the two original orders

Contract the matching, giving a multigraph Z on the n names with edges between consecutive names in each order. Take the pairs in discovery order, with no incomplete last pair. Then Z has an ordering of edge cutwidth at most \(2r+2\). A prefix and its complement consequently have at most \(2r+4\) consecutive intervals altogether in the two rail orders taken separately, where this bound counts the intervals of either one of the two sets. More precisely the **sum** of both sets' interval counts, on both orders together, is at most \(2r+4\), since every interval boundary contributes a cut edge and there are two linear orders. This works at every prefix simultaneously.

For any subset of m rungs, apply the same result afresh in its induced orders. A simple path lifts by expanding the distinct disjoint rungs and the rail sections between consecutive retained contacts. It is a path in the original configuration. If the induced two-order multigraph has vertex expansion \(\alpha\) for sets up to half-order then
\[
                        r\ge (\alpha\lfloor m/2\rfloor-2)/2 .
\]
This forces a linear number of rungs on one path whenever a fixed positive fraction induces such an expander with a fixed positive rate.

## 3. Application at an opening

For any family of vertex-disjoint rungs of true maximum at least D between two disjoint logical paths in a qualified rigid opening of common scale M, the clipped estimate gives \(r\le J+C M/D\). At most J whole rungs can lose an edge in the clipping list of one simple path. All other selected rungs, including bare ones, cost at least D individually on that path. Consequently **every induced pair of orders** on those rungs has edge cutwidth \(O(1+M/D)\), independent of its order and of any degree bound in the opening. This is an assertion on the crossing orders, not on the whole induced logical graph between the rails.

For instance if m is comparable with M and all the true maxima tend uniformly to infinity, one obtains a simultaneous ordering of the rungs in which every prefix splits both rails into \(o(m)\) intervals on that family. A new ordering is permitted after taking a subset; the ambient maximum count on a simple path does not change. No conclusion about an arbitrary number of nested small cuts is necessary.
