# A high-price cut and the remaining bridges

29 December 2026 UTC. This applies to an actual **proper** rigid opening G of an ordinary derivation below N, with its marker omitted, without a W or V predicate on any occurrence. We use [the logical path bound](unrestricted_paths.md), [the two classes of true slots](logical_heavy_order.md), [the donor comparison](donor_trim.md) and [the exceptional-passage cut](weighted_return_cut.md). All path and cycle **lengths** count logical edges. The **price** \(p_e\) of an individual edge e is the full maximum in its physical slot.

Let M bound all opened logical circumferences and let \(L\ge2\) bound both \(\log_2(2M)\) and the logarithms \(\log_2(2+p_e)\) throughout the derivation. Use the same L in the logical path bound, up to an absolute factor. In particular \(L=O(\log(2M))\) suffices under polynomial pricing. Use the classes H (high ratio) and P (large with positive interval) of [logical normalization](logical_heavy_order.md#1-two-classes-of-true-slots).

Fix an actual simple logical cycle C in G. For \(J\ge C_0 L\) with a sufficiently large absolute constant, put
\[
                     A=1+ML^3/J+L^2 .
\]
A return core on a set of sites means the induced subgraph on them and the sites of all simple paths between its distinct members. There is a set Z of \(O(A^2)\) sites such that the return core B on \(V(C)-Z\) in \(G-Z\) has the following properties.

* All its class H edges have prices below \(T=\epsilon J/L\), with some sufficiently small fixed \(\epsilon>0\).
* Every edge of B of price at least J is a **bridge lying on C**, of class P.
* Every simple logical circuit in B pays the **entire sum of the true maxima** on it by \(O(j+J)\) where j is its number of logical steps.

In particular with \(J=\sqrt M\,L^{a+4}\) for fixed \(a\ge0\), the cut costs \(O(M/L^{2a+2}+L^4)\) sites. The conclusion allows an uncontrolled number of very large slots on serial pieces of C. It does not treat their true prices as paid by one traversal of logical length one.

## 1. The first cut

Every simple logical path in G has length \(O(ML^2)\), by [unrestricted path control](unrestricted_paths.md). It uses at most \(O(A)\) H slots of price at least T. Here are the details for the price assertion.

In a circuit using j logical slots the number of H slots of price at least T is \(O(j/T+L^2)\), by summing [the donor inequality on shells](logical_heavy_order.md#3-donor-accounting-by-shell). For a route between the two marker ends close by the actual parent circuit through the current occurrence. This adds at most M logical slots and the two flanks in the slot carrying the occurrence. When unpacking omitted raw terms, each flank contributes at most one unit in excess of its number of raw bodies. The same donor comparison, selecting only H slots on this route for the tested shell, is thus valid with \(j+M+2\) in place of j. The genuine outside supports fit below N as in that comparison. This is where the proper occurrence is used. Apply [Locke's cover](route_trim.md#arbitrary-logical-paths-and-packing) in the completed simple 3-connected graph. Each covering cycle is an actual circuit or becomes a route of the latter kind on deletion of its marker. This gives the path count asserted.

Subdivide each slot of H of price at least T once, for the cut only, marking the new midpoint. Apply [the weighted return cut](weighted_return_cut.md#finite-statement) on the sites of the original C and its subdivisions, using them as one base path by omitting a cycle edge. On any path the number of marked sites is \(O(A)\), since after dropping at most two end sites it projects to a simple original path. There are no exceptional passages in that cut theorem. Replace any cut midpoint by one of its original ends. The surviving return core on the original surviving C sites now has no such expensive H slot. In fact every original simple path between two such sites subdivides while avoiding the old cut. Every edge of the induced core is on one such path: its two sites have disjoint approaches to distinct starts, by Menger on the defining core paths, allowing trivial approaches. The two approaches cannot themselves use the edge since they are disjoint and start at its two ends. With fewer than two starts the edge assertion is empty. The resulting cut \(Z_H\) costs \(O(A^2)\) sites. Enlarging a cut only shrinks this core, by its definition.

## 2. Price payment on cycles and on disjoint ears

All cycles below lie in this return core. For any such logical circuit of j edges we have
\[
                      \sum_{e} p_e \le C_1(j+TL).               \tag{1}
\]
Indeed every P slot has an actual interval of excess at least \(\beta p_e\) by [the bounded-ratio interval](logical_heavy_order.md#2-why-large-slots-outside-h-have-proportional-excess). Each H slot has \(p_e-2d_e\ge p_e/2\) from its defining ratio since \(R>2\). Use these H slots in one sum at common price cap T, or the actual smaller price cap if T is larger, with [explicit endpoint loss](route_trim.md#an-explicit-interval-loss) \(O(TL)\). If the resulting width is smaller than the loss bound the same lower estimate on excess remains valid by choosing their minima and increasing the constant. All other slots have bounded maximum. The full sum on the circuit has no interval of nonnegative excess by dyadic exclusion. This gives (1). Rounding T and a bounded lower price threshold are absorbed by choosing \(C_0\) sufficiently large.

Call an edge heavy if \(p_e\ge J\). Choose \(\epsilon\) with \(C_1\epsilon<1/2\). On a circuit with even one heavy edge, the error term in (1) is at most half its total price. Thus on **any** circuit of the core,
\[
                  J\,\#\{\text{heavy edges}\}\le 2 C_1 j.       \tag{2}
\]
In particular a finite union of m edges in the core has at most \(4 C_1 m/J\) heavy nonbridge edges, counting bridges **in that union**. Take a uniform even edge subset, decompose it into edge-disjoint simple cycles, and sum (2). The inclusion probability at every nonbridge is one half. This is a sum of inequalities on individual cycles.

Let \(Y\supset Z_H\) be any subsequent cut of order \(O(A^2)\). Use the new core on \(V(C)-Y\). Write \(q\le 1+|Y|\) for the number of components of the surviving C edges and sites. An ear means a simple path between distinct surviving C sites, internally off all C sites, using no C edge. Every such ear avoiding Y lies in the new core.

Any vertex-disjoint family of ears of length above \(\sigma J\), for fixed \(\sigma>0\), has size \(O_\sigma((1+ML^2/J)^2)\). For clarity, this follows from the [one-base argument](weighted_return_cut.md#a-weighted-count-on-disjoint-base-paths) in the original graph. Open C as one path, retaining the tip order. Order an ear list by earlier tips. A decreasing subsequence of later tips is a ladder and all its ears can be traversed together on one path by alternating. An increasing subsequence yields one path using at least a quarter of its ears. Group successively at the earliest remaining later tip, taking all intervals through that point. In a group the earlier tips precede all the later tips, with those lists in matching order. Keep the largest odd initial number of ears and traverse by alternating the two ordered lists in increasing order from the first earlier tip to the last retained later tip. The hulls of every other group are disjoint, since the first left tip of the group after next is beyond the last right tip of the present group. Join the traversals of the more numerous parity of groups, by ear count. Thus both monotone lengths are \(O_\sigma(1+ML^2/J)\) by the logical path bound. The elementary two-order estimate proves the claim. This traversal bound uses the **original** C for the intervening path portions and charges only actual lengths.

Now take k vertex-disjoint ears of length at most \(\sigma J\), each carrying a heavy edge. The union of these ears and the surviving C has at most \(M+\sigma J k\) edges. At most \(q-1\) ears can be bridges after suppressing their internal sites, since they would have to join different C components as a forest. When \(q=0\) there is no test. Every other ear has all its edges nonbridges in the unsuppressed graph, so
\[
                         k\le q+4C_1(M/J+\sigma k).
\]
Fix \(\sigma\) sufficiently small to absorb this term, also in the next section. Combining the two length regimes gives \(O(A^2)\) for any disjoint family of heavy ears. In particular no rate was lost to the number of separate pieces of the surviving C.

Use this with \(Y=Z_H\). Subdivide only the heavy edges not on C, and mark the new sites. The marked terminal-path cut [as in the return theorem](weighted_return_cut.md#extracting-independent-exceptions) with terminals the surviving original C sites costs \(O(A^2)\). Indeed paths through marks can be trimmed between consecutive terminal visits, since the marks are not on C. Translate back any deleted midpoint as before. In the resulting core no heavy edge off C remains. Use this enlarged cut as Y for the rest of the proof.

## 3. Protecting only the actual bridges

The previous step does not count heavy slots on C itself. We now cut so that every surviving heavy slot on C is a bridge in the new core.

Start with the surviving C sites and edges, marking all their heavy edges. Repeatedly add one ear of length at most \(\sigma J\) if it joins two different components containing C sites, or if it makes a previously bridging marked edge nonbridging. Shared vertices and edges of these ears are permitted. This is a finite process. The first kind of addition can occur at most q times. The second occurs at most r times, where r is the final number of nonbridge marked edges, by monotonicity. The whole union D0 has size in edges at most \(M+\sigma J(q+r)\). Hence
\[
                          r\le 4C_1(M/J+\sigma(q+r)),
                       \qquad r=O(M/J+q).
\]
Retain the final union for the analysis; we will delete one endpoint of each of the r marks only at the end.

Color the surviving C sites by connected components of D0 after removing the remaining marked bridges. Thus the edges between different colors in the original D0 form a forest after contraction. Every ear in \(G-Y\) between different colors must have length **above** \(\sigma J\). Indeed a shorter one with ends in different components would have been added. With ends in the same component it would have destroyed the bridge status of an intervening mark, since it does not use any C edge, also impossible.

Delete C edges for the following path test. The maximum number of vertex-disjoint paths joining different terminal colors is \(O(A^2)\) by the long-ear bound after trimming to consecutive contacts of different colors. These paths admit a vertex transversal of the same order; we give details to allow a large number of colors.

Take a fractional packing with unit vertex capacities, including the terminals. Under a random independent two-way partition of the colors at least half its value survives in expectation on paths between the two sides. For fixed sides the fractional value is at most the maximum integral one, by vertex Menger, so by finite linear programming duality a fractional transversal c of order \(O(A^2)\) exists. One may take all paths in both arguments: a path through additional terminals between different colors contains a segment between two consecutive differently colored terminals. Remove every vertex with \(c(v)\ge1/8\). In the surviving graph let \(\delta(v)\) be the minimum c cost of a path from any surviving terminal to v, including both endpoints. Use infinity when none exists. For a uniform \(\theta\in[1/4,3/8]\) delete v if
\[
                            \delta(v)-c(v)<\theta\le\delta(v).
\]
The expected further cost in sites is at most eight times the fractional value. A surviving path from a terminal must stay in \(\delta<\theta\), by testing the first crossing. No two vertices of different nearest terminal colors can be adjacent in that region: their two paths would give a connection between different colors costing less than one, even after erasing repetitions. The same argument precludes a tie between colors. Thus no differently colored terminals remain connected. This proves the claimed cut.

Add the transversal and the planned r endpoints to Y to form Z. In any simple cycle of the new return core, each excursion off the old C edges returns at the same color. The same holds for each unmarked surviving C edge. A heavy C edge still present belonged to the forest of marked bridges. Such edges cannot appear in the projected cycle since a forest admits no nonempty closed trail with distinct edges. Thus every remaining heavy C edge is a bridge. Formula (1) persists by monotonicity. This proves all three claims.

The residual case is real at the level of the cut operation itself. Removing many incidences of one high-degree hub can expose a very long string of bridges. A further comparison is needed to charge their prices or their number. Nothing here licenses deleting all the neighbors of a cut site for the price of one deletion.

The [finite control](check_return_price_bridges.py) and [receipt](check_return_price_bridges.txt) exercise the saturation of short ears and the final forest test, including repeated and intersecting ear choices. The price and path-count inputs are separate written arguments.
