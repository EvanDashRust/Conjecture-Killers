# When a logical section can change the price by one

Use a section F of [the logical split](logical_geodesic_split.md) in a growing system with full comparison permissions. Thus G is logical with 3-connected host H and true-slot constants \(J_0,\delta_0\). Let P be a logical geodesic in G, I its intersection with F including the interval edges, K the terminal core of F on the ends of I. Put \(n=|E(I)|\). Let u count internal marks, all on K, and Y the actual exterior labels of the section. A site off the marks has its full H star counting F and its edges to Y. Write T for at least two plus the maximum logical simple path length in F. Assume
\[
                       (1+u+|Y|)\log^2(2T)=o(n).
\]
We need the following alternative with a bounded **logical** extension. All changes of price are in ordinary physical units.

1. A terminal route of F has a nonbare slot. Then the actual terminal spectrum contains consecutive prices.
2. Alternatively there is a simple traversal of I possibly extended along P by at most \(O(T)\) steps at either end, using F, the extension and at most one exterior label, with two consecutive physical prices. This may replace both the route and its endpoints on P relative to the **unextended** request. For a fixed use the two prices have exactly the same endpoints. When K is entirely bare, the new portion can be taken of physical price \(O_L(T)\).
3. In the remaining case K is bare, its terminal prices have difference gcd one or two and one can change parity between the ends of I with the same allowance for an extension. The parity change may use a separate route outside K. Both the original and changed prices of the modified portion are \(O_L(T)\).

An extension changes only the indicated portion of the owning geodesic. Other operations must reserve that portion and the possible label. In particular a label off P that occurs in several records is not silently reusable.

## Flexible branches

Case 1 follows by changing the one slot, since every nonbare slot has a unit change by [the physical price formula](general_pole_geometry.md#physical-bodies-and-decomposition) and the [spare-unit input](spare_unit.md). Henceforth K is bare. Count both ends of I as marked.

At each unmarked internal bivalent of K choose one branch. Prefer a direct logical edge to Y. Otherwise use a connected hanging component of F off K with its incidences to the joint and Y. It has at least two distinct labels by logical 3-connectivity. Its sites are unmarked. Different branches are private off their bases and actual labels.

Call a branch flexible if some edge in it, including a label incidence, has a nonbare slot. From its base there is a simple route through that slot to some actual label h hitting Y only at the end. For a direct link take the link. For a component, identify its label ends for this topological test and add an edge from the base to that merged site. Deleting either new boundary endpoint leaves a connected graph by connectedness and the other contacts. After deleting a component vertex, every remaining component reaches an endpoint, since otherwise a set of unmarked sites is isolated behind the deleted vertex. The resulting graph is 2-connected, possibly with parallel edges. The indicated slot edge lies on a cycle through the added edge by the common-cycle theorem after subdivision. Undoing the identification gives the desired route. This operation does not assert that the merged graph avoids dyadics.

Choose one such h per flexible branch. If h is on P outside I, use a path in K from the far end of I to the base, then the route to h. This connects the ends of the extended portion on that side. By isometry its original logical length is at most \(2T+1\). If h is off P and is chosen twice, link the two ends of I in K to the two bases by disjoint paths in either attainable pairing. Indeed deleting one vertex of K cannot destroy every path from the terminal set to the base set, as each surviving base lies on an original terminal path. Complete the route by both branches at h.

The branch edges in this replacement are off P. A direct edge of P to an outside site would start at an end of I, both of which were excluded. A component avoids P completely. Every common edge with the original portion belongs to K and is bare. The symmetric difference is even, so all its edges lie on circuits and the sum of their maxima is at most L times the size of the difference. Both portions therefore have physical price \(O_L(T)\). The flexible slot supplies the unit change. This proves case 2 in these situations.

## The remaining bare graph

Otherwise mark the at most \(|Y|\) bases with flexible branches. Keep K together with just the chosen bare branches and their complete indicated label incidences. Every remaining unmarked site has degree at least three counting these incidences. We only need this degree condition from the bare test. Other branches at core sites may have been discarded. The bound on simple paths in the section remains T. All price tests on these edges are physical since they are bare. Thus [the congruent-section distance test](congruent_section_distance.md) gives difference gcd one or two. An identically constant menu would give congruence for every modulus. The order slack and finite comparisons are available in the growing setting.

For the parity change apply [the actual-label argument](section_parity.md#using-the-actual-labels) to this bare core and these bare branches. If K is nonbipartite it supplies both parities. In the other case color K consistently with I. As there, discard failed individual branch folds by the opening bound, and retain a branch with both parities to a chosen label for each remaining nondirect decoration. Two bases using one off-P label give a parity change if one branch is flexible in parity or if their colors are incompatible. The two links to K are as before. The argument in that note uses a geodesic outside the section only to bound the extension to a P label and to assign it a parity.

For P labels assign the parity given by **logical** position. Where that proof proposes an alteration through such a label, it uses a portion of P of logical length \(O(T)\) by isometry. If this portion is bare the proposed change works with its stated parity. Otherwise any nonbare edge on the portion is absent from the altered route, which uses only K and the chosen bare branch. Vary the nonbare edge on the original portion instead. Its two prices have opposite parity. The same symmetric difference bound proves the required physical length bounds. If there is no alteration, the compatible direct edges with K form the bipartite subgraph in [the parity proof](section_parity.md). Its number of low sites is \(O((1+u+|Y|)\log(2T))\), contradicting [the bipartite volume result](physical_three.md) since it contains I. This proves the alternative.

## A minimum-price estimate independent of the decorations

For any such F, with arbitrary outside incidences, let A and B denote the minimum and maximum physical terminal prices. For \(\delta_*=\min(\delta_0,1)\),
\[
                      2A\le(1-\delta_*)B+2J_0n.
\]
Indeed use the logical I, taking the lower endpoints of the true intervals above \(J_0\), and any realizations on shorter slots. The sum of all maxima on I is at most B. The **shortest** actual price may use a completely different logical route. This estimate is only used at \(B\gg n\), where it supplies positive proportional excess at the extremes.
