# Three disjoint paths in a 3-connected graph cannot all be nearly longest

2 January 2027 UTC. No forbidden-cycle, minimum-order, degree or price hypothesis. We allow arbitrary nonnegative edge weights. Use [Locke's ten-cycle covering theorem in the form used here](shared_mark_scores.md#2-a-recurrence-using-the-whole-graph-path-bound).

## 1. A constant gain

Let T be a finite simple 3-vertex-connected graph. For any **three pairwise vertex-disjoint simple paths** of positive weights at least b there is a single simple path of weight at least
\[
                             (1+1/15)b .                         \tag{1}
\]
In particular, for L the maximum weight of a simple path, at most two pairwise disjoint paths have weight strictly greater than \(15L/16\). With unit weights this is a length inequality.

To distinguish the two outside paths, contract the three vertex sets to three vertices only for the following selection. Take a minimal subtree reaching these three vertices in the contraction. Choose two leaves of this tree, representing paths called A and B. With those paths deleted in T, the component U containing the third path P has a neighbor on each of A and B. Indeed the tree with its two leaves removed remains connected and contains the third distinguished vertex. Restoring that path suffices. Every exterior neighbor of U belongs to A or B, and there are at least three different such neighbors by 3-connectivity.

We will find a real A-to-B path of weight at least \(b/15\), internally in U. Attach the longer portion of A and of B outwards from the two contacts. Each contributes at least \(b/2\). The interiors of the three portions are disjoint and no vertex is repeated. This proves (1) once the stated connection is proved.

## 2. Three exterior labels protect an entire given path

More generally let U be a connected open set of T, with at least three different exterior neighbors, and let P be any nontrivial path inside U. Take any bipartition of **all** those neighbors, with both classes nonempty.

At each of the two ends of P take a 3-fan to three different exterior neighbors, internally in U, by 3-connectivity and Menger, stopping at first hits. Use separate fans, with no requirement that one fan avoid the other one. Color the exterior neighbors with three colors so that each of the two triples has three different colors. Color one triple first. The partial coloring on the intersection always extends to the second triple. Color the rest arbitrarily. No relation to the bipartition is required.

Replace the neighbors temporarily by three vertices, one for each color. Use all actual incidences from U to the corresponding color, simplifying parallel edges and remembering a real neighbor for each retained incidence. Join the colors to a triangle. Use just U and those three vertices. In this auxiliary graph, all surviving members of
\[
                   V(P)\ \cup\ \{\text{the three colors}\}
\]
stay connected together after any two vertex losses.

* With no U loss use connectedness and the three represented colors.
* With one U loss all remaining vertices of P belong to portions containing a surviving end of P. That end has a fan to the three colors. The U loss can break at most one of the three approaches, as can one missing color.
* With two U losses every remaining component of U has an exterior neighbor. Otherwise those two losses would already separate that component from the exterior in T. All three colors survive.

The assertion does not say the graph obtained by coloring is 3-connected everywhere.

Apply [the protected reduction](../path_packing.md#the-prescribed-edge-fact) retaining these protected vertices and the actual P edges. Indeed all protected vertices are in one block by protection against one loss. At a cut pair retain the side containing the surviving protected sites and supply an edge on the pair for the discarded side if necessary. In a 2-connected block each discarded component has both cut sites as contacts and the retained completed graph is still 2-connected. The protection persists since paths can be projected through that edge. Keep actual edges between protected sites in preference to substitutes. Repeating yields a simple 3-connected torso, and every cycle of it lifts simply by undoing the reductions in reverse order. A prescribed P edge is retained literally.

## 3. Returning to the two actual classes

Apply Locke's cover to P in the torso. One lifted cycle retains P edges of total weight at least \(2w(P)/5\), where w denotes weight. Count only the old P edges for now.

If at least two colors occur on the lifted cycle, split it at those visits and use a portion of largest retained weight. Its two different color ends enclose P edges of weight at least \(2w(P)/15\). A direct clique edge carries zero retained weight, so for \(w(P)>0\) this portion goes through U. If the cycle meets one color, approach the cycle away from that color, starting at another color in the torso and avoiding the first. This exists by 2-connectivity. If it meets none, take two disjoint approaches from two colors to distinct cycle sites. Equivalently make these approaches in the subdivision of the torso given by lifting all its edges, which is 2-connected. Stop at first hits, trim to the last colors, then take the heavier arc in the two-approach case or the heavier arc to the first color in the one-approach case. One retains at least \(w(P)/5\). In every case the chosen path runs between two different colors, internally in U. Restoring the indicated incidences gives two different **actual** exterior neighbors.

If the ends lie in the same one of the two prescribed classes, enter U from an exterior neighbor in the other class. Use connectedness of U to get to the first interior hit of the passage. Keep the half retaining more P weight. We thus have a simple path between different classes, internally in U, with at least \(w(P)/15\) weight on retained P edges. This last choice is why the auxiliary coloring does not have to honor the bipartition. Taking the classes specified by A and B proves (1).

The argument also works in a marked logical graph whenever U contains no marked site, the full three-neighbor guarantee holds at every needed subset of U, and U has all its exterior contacts on the two competing paths. No ambient enlargement can be charged in that version. The simple path produced may visit sites outside the three given paths, so (1) does not directly bound the packing number for shorter paths or after earlier losses.

[Small controls](expander_three_paths_check.py) check assignments for all pairs of triples on six labels and enumerate actual transverse paths on the atlas through order six, with integer weights on the original path. The negative tree control has three disjoint 60-edge paths but diameter 62. [Receipt](expander_three_paths_check.txt).
