# Reducing the diameter of a minimum to three physical paths

31 December 2026 UTC. We use [the new nesting theorem at the unrestricted minimum](true_nested.md), its [one-defect version](vertex_nesting.md), and [the physical two-sided distance charge](physical_tree.md). No price is assigned to a virtual edge. Here is the precise remaining test.

## 1. No further order comparison in the three-path target

Suppose the following assertion holds for some \(\epsilon>0\).

> In a connected simple dyadic-free graph of order \(a\le2N\) with at most **five** sites below degree three, any pair with three pairwise internally vertex-disjoint paths has distance at most \(C a^{1-\epsilon}\).

Here N is the one-defect order minimum. One can require that the pair have degree at least three and that the graph be the actual subgraph built in §4. Distance is measured by ordinary unit edges. Then some absolute \(\tau>0\) gives diameter \(O(n^{1-\tau})\) at both the true one-defect and unrestricted order minima of order n. More intrinsically, if either minimum could have diameter \(n^{1-o(1)}\) on a growing sequence under the stated hypotheses, a graph in the display with \(a\to\infty\) and a pair at distance \(a^{1-o(1)}\) would be forced. This is a reduction. The local inequality is unconditional in §5 below.

For the unrestricted minimum with a cutvertex, use [the two pieces](true_nested.md#3-if-g-has-a-cutvertex), each an order-N minimum in the one-defect class. The sum of their diameters bounds the original. We therefore work in a 2-connected graph G, allowing one bivalent at the order-N minimum and none at the unrestricted order minimum.

## 2. A tree of skeletons

Use the [series, parallel and rigid convention](clean_strands.md#decomposition-and-clean-pieces) without marking a root edge. We recall an elementary construction to specify the properties needed. A bag is a skeleton with real and virtual edges. Two adjacent bags share just a pair of vertices, the ends of the corresponding virtual edge in each. To combine bags omit both copies of that edge and join on their common pair. The graph of bags is a tree, and those containing any one vertex form a connected subtree.

Indeed in a simple 2-connected graph split on a separating vertex pair x,y by partitioning the components after their deletion into two nonempty groups. Each component sees both sites. Restore the contacts to each group and complete each group with a new virtual edge xy in place of any existing edge there. This produces smaller simple 2-connected graphs. Connectivity after deleting one site follows by replacing excursions on the omitted side using the new edge, or by omitting the excursions when the deleted site is an end. When no old edge xy existed, pair the new edges directly. Otherwise use a bundle of three edges on x,y with the old edge and the two links to these new sides. The old edge can itself be an earlier virtual edge. Carry all old edge links with their corresponding edges when splitting.

After recursion the remaining simple skeletons are triangles or simple 3-connected graphs. Merge adjacent bundles, and merge any two adjacent cycles along their common virtual edge, which gives another simple cycle. This gives three types of nodes, polygons, bundles of at least three edges and simple 3-connected skeletons. No two neighboring polygons or neighboring bundles remain. The stated intersection and subtree properties follow at each split and merge. Expanding a link at any node gives a genuine connected two-terminal network with all edges on terminal paths, by induction using that any two edges of a single skeleton are on a common cycle. Interiors of different expanded links at that node are private, and all original edges occur exactly once. This construction does not assert uniqueness of the tree.

## 3. How many nodes can separate two vertices?

Choose sites s,t and a shortest tree path of bags from one containing s to one containing t, allowing a single bag when they meet. Let the path have b nodes. For \(b>1\) neither terminal belongs to any intervening adhesion pair, by minimality and connectedness of its bag set. Each such pair separates s,t in G, since the interiors on the two sides are disjoint with no edge crossing except through the pair. Write \(U_i\) for the component containing t after deleting pair i in path order. Its outside neighbors are exactly the two deleted sites by 2-connectivity.

These sets are nested decreasingly, strictly at each change of pair. Indeed at successive pairs A then B, any member of \(A-B\) connects to s avoiding B. Use an edge from it into the s component of \(G-A\), which is on the old side, then a path in this component. That component misses B by the subtree property. Thus the t component of \(G-B\) misses A and lies within that of \(G-A\). With different pairs equality is impossible by the outside-neighbor property. The analogous s components increase, by reversal. Successive equalities require the intermediate bag to be a bundle, since its two relevant edges have the same endpoints. No two such bags are adjacent.

With no bivalent use [the unrestricted transfer](true_nested.md) on the t list after removing repetitions. With a single bivalent, use the suffix of t components missing it, and on the remaining prefix use the s components, which miss it. Apply [the one-defect nesting bound](vertex_nesting.md) to both. Thus for some absolute \(\delta>0\)
\[
                                   b=O(n^{1-\delta}).           \tag{1}
\]
In particular the same bound holds for a 2-connected order-N block in a minimum with a cutvertex. No blockwise edge tie-break is needed.

## 4. Retaining every relevant path inside a short stretch of bags

For the ith node of the selected tree path, keep also its two immediate neighbors on the path when present. If such a neighbor is a polygon, include the next node beyond that polygon if there is one. Expand every edge leading off the chosen path of b bags into its original network. At either end of this stretch omit the continuing virtual edge (when one remains), without retaining any interior site or edge on its farther side. Write \(F_i\) for the true surviving graph. The stretch is inside the indices \(i-2,\ldots,i+2\).

Every edge of the ith skeleton is still represented by a connected network between its ends disjoint from the rest off those ends. Indeed on leaving node i, the end node of the stretch either has no continuing path edge or is a bundle or a rigid node. In the former case removal of its incoming virtual edge leaves it connected. In the latter cases removal of both virtual edges also leaves it connected. In a bundle at least one edge remains and in the rigid case use 3-edge-connectivity. An intervening polygon has the continuing edge restored by such a connection, so the side left after removing its own incoming edge is connected too.

Thus \(F_i\) is connected, its order \(a_i\le n\le2N\), and only the at most four vertices at its two extreme pairs, besides a possible original bivalent, can have degree below three. Furthermore
\[
                             \sum_i a_i\le5n+4b .               \tag{2}
\]
To see this assign each site to its first occurrence on the path, regarding all off-path expansions as part of their respective node. Occurrences are consecutive. A window count can pay each first occurrence at most five times. A site occurring in a window after an earlier first occurrence before the window belongs to the incoming pair of the first bag of the window. Thus even \(5n+2b\) suffices.

## 5. Local comparison

At each adhesion pair choose one site. At node i use as terminals the sites chosen at the preceding and following pairs, using s and t respectively for missing pairs. At coincidence use zero. Otherwise at a bundle or rigid node these terminals have three internally disjoint paths inside \(F_i\). Take them on the skeleton by Menger (for adjacent sites also use the single edge), then use just one actual passage on each used edge. In particular these are simple paths with no accidental meeting at an identified pole.

At a polygon the two complementary arcs with all their physical expansions meet only at the designated two vertices. Each arc is a connected graph with at most seven low sites, counting the two designated vertices and the five allowed losses of \(F_i\). All simple terminal choices on one side close against any of the other side. Thus by [the physical signed charge](true_nested.md#1-a-local-distance-charge-beyond-the-comparison) their terminal distances sum to \(O(\sqrt{a_i\log(2+a_i)})\).

Write \(T_i\) for the largest distance in \(F_i\) on a pair admitting three internally vertex-disjoint paths there, or zero when none exists. We have proved unconditionally
\[
       d_G(s,t)\le\sum_{i\ {\rm rigid\ or\ bundle}}T_i
                         +O\left(\sqrt{bn\log(2+n)}\right).       \tag{3}
\]
Indeed concatenate the measured routes, removing any repetitions to bound distance. Summing on polygons uses (2), Cauchy–Schwarz and (1). There is no cycle claimed on the concatenated walk.

Reduce \(\epsilon\) to at most \(1/3\). Under the displayed hypothesis of §1, concavity gives
\[
                   \sum_i T_i\ll b^\epsilon n^{1-\epsilon}
                                \ll n^{1-\delta\epsilon}.
\]
Conversely on a denial sequence already the sum on the right of (3) over indices with \(a_i\le n^{\delta/2}\) is \(O(n^{1-\delta/2})\) using only \(T_i\le a_i\). Among larger contributions (2) then forces \(T_i/a_i\ge n^{-o(1)}\) somewhere. This gives a triple at the scale in §1.

The reduction also preserves weaker rates. If \(T_i\le a_i f(a_i)\) for some positive nonincreasing function f, split the sum at \(a_i=n^{\delta/2}\) as above. The diameter is at most
\[
         O\big(n^{1-\delta/2}\sqrt{\log(2+n)}
                         + n f(n^{\delta/2})\big).
\]
In particular \(f(a)=C\exp(-c\sqrt{\log a})\) gives the same form of decay with a smaller positive constant in the exponent, by \(\log(n^{\delta/2})=(\delta/2)\log n\).

The [structural test](check_three_path_reduction.txt) uses synthetic trees of skeletons, verifies frontier separation, the five-site loss allowance and volume accounting, and searches for actual disjoint paths in the local physical subgraphs. These fixtures do not require dyadic exclusion. The asymptotic graph inputs are separate written results.
