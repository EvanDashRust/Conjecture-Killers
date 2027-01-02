# Paying the edges of a sparse minor at a local order

2 January 2027 UTC. This is the edge-count variant of [the averaged minor test](minor_lower.md#2-paying-for-all-intersections-with-adjacent-bags). A vertex partition alone would not bound edges charged at high-degree sites. The use of a moment strictly above two is explicit.

## 1. Edge assignment

Suppose a simple graph G has a tree decomposition with
\[
          c(B)=|B|+\sum_{B'\sim B}|B\cap B'|,\qquad
                              \sum_B c(B)^p\le K,\quad p>2.
\]
The size here is physical. As in the [intersection calculation](minor_lower.md#2-paying-for-all-intersections-with-adjacent-bags), any minor J inherits this bound on the same tree: replace each bag by the set of branch sets meeting it. A connected branch set meeting bags on both sides of an edge of the tree must meet the actual intersection, since the two exclusive sides have no edges between them. This projects the intersections as well as the bags. Any additional edge removals in J preserve the assertion.

Write m for the number of nonisolated sites of J and e for its edge count. For every integer \(k\ge1\) its edges can be partitioned into a discarded list of size at most
\[
                       K^{2/p}(e/(k+1))^{1-2/p}                 \tag{1}
\]
and subgraphs with at most k edges each. The total of their orders, counting only incident vertices, is at most
\[
                       m+K^{1/p}(e/(k+1))^{1-1/p}.              \tag{2}
\]
Give each edge its own home node witnessing both ends. Root the tree and repeatedly remove a deepest remaining descendant subtree with more than k units of remaining **edge** mass. Record just its top node as selected. There are at most \(e/(k+1)\) selected nodes. Every component off the selected nodes has remaining edge mass at most k, including the components below a selected node at the time it was removed. Discard only edges assigned to selected nodes. Simplicity bounds the charge at a selected B by \(|B|^2\), giving (1) by Hölder. Use the edges assigned in each remaining component as a separate graph. If a vertex appears in l of these graphs, its occurrence subtree uses at least \(l-1\) distinct tree edges incident with selected nodes and carrying it in their two bags. Thus the total excess multiplicity is at most the sum of \(c(B)\) over selected nodes, giving (2). The projected small graphs themselves need not be connected.

## 2. Dense graphs in a large ambient host

For any fixed \(\epsilon>0\), if \(e\ge(1+\epsilon)m>0\), then J has a cycle of length
\[
                          O_{p,\epsilon}(\log(2+K/e)).           \tag{3}
\]
Indeed \(K\ge e\) by simplicity and home bags. Choose
\[
                         k=\lceil C_{p,\epsilon}
                                        (K/e)^{2/(p-2)}\rceil .
\]
The errors of (1),(2) are each at most \(\epsilon e/(10(1+\epsilon))\) for a large enough constant. Some remaining graph has edge-to-vertex ratio at least \(1+c_\epsilon\) for fixed positive \(c_\epsilon\). After removing isolated sites and pruning leaves its average degree still exceeds two by a fixed amount. Its order is at most \(2k\). The [nonbacktracking entropy estimate](basis_moment.md#3-localizing-the-girth-estimate) gives girth \(O_\epsilon(\ln(2k))\), proving (3). A parallel pair or loop in a projected application can be handled before the simple-graph argument.

Under the [strict partition inputs](expander_subquadratic_partition.md), at either physical minimum or in a dyadic-free G of order \(n\le2N\) with at most one low site, the [bag construction](shared_tree_moment.md#1-statement-and-dependency) gives \(K=O_p(n)\) at any fixed \(2<p<1/(1-a_*)\), including intersections by the cited argument. Thus a minor with \(\Omega(w)\) edges and density bounded away from one on the upper side, at \(n/w\) bounded by a fixed power of h, has an actual minor circuit of length \(O(\log(2h))\) regardless of its order relative to h. To lift this in [the frontier calculation](expander_common_front.md#8-removing-the-polynomial-scale-requirement) we additionally exhibit disjoint connected branch sets with short real turns. No numerical power relation is transferred by the minor operation itself.
