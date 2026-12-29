# Halving the steps which need logical saturation

Use the [actual body decomposition](general_pole_geometry.md) below the one-defect minimum N. This note gives the accounting and the geometric input to a **separate** sparse-label issue. There is no raw interval hypothesis. The logical theorem [without a cap](uncapped_logical.md), [binary split obstruction](binary_frontier.md), [one-spare margin](spare_detour.md), [unit variation](spare_unit.md), [explicit interval loss](route_trim.md) and [the moving split](geodesic_slots.md) are the relevant earlier inputs.

Fix a ratio bound \(R\ge1\). Suppose on a sequence of ordinary bodies Y the raw minimum d and maximum p satisfy \(d\to\infty,\ p\le Rd\), and there is no interval of actual through lengths of width \(\Omega(p)\), in the sense that the maximum such width is \(o(p)\). Put
\[
                       Q=\lfloor p/\log_2^2(2p)\rfloor,\qquad R'=10R.
\]
All thresholds below refer to this original p. We obtain a pool of long logical geodesic sections with the following properties.

* The sections have total length \(\Omega(p)\) and at most p, and admit **simultaneous** alternative transits of total physical maximum at most p, avoiding their exterior labels.
* There are \(O(\log^2(2p))\) original owner graphs with shortest logical spines. Each is a connected subgraph of an original simple 3-connected skeleton missing incidences at at most four sites. All its slot maxima are at most p. Its terminal maximum and total spine length are individually at most p.
* For any fixed \(.9\le\alpha<1\) there are at most \(O(\log^2(2p))\) starting cuts as detailed below. Removed **labels**, not all of their neighbors, have a sublinear power bound. An exterior-label test on a single owner still has the original p budget when the substitutions form one simple route there. The cross-owner budget of p is automatic for substitutions in disjoint **retained** sections that avoid all exterior labels.

## One selected tree

Begin at Y. Keep a raw body of maximum at most Q as a small term. At a reached larger body V of extrema \(d_V,p_V\), stop if \(p_V>R'd_V\), fixing its minimum passage. Otherwise expand as follows. The recursion chooses just **one** branch or logical route at a time. Traversed raw bodies of maximum above Q become vertices of the selected tree. All choices of independent transits in its selected bodies respect the original poles and actual joins.

### Rigid, with zero or one very large slot

Call a slot very large here if its true maximum exceeds \(p_V/2\). Delete it if unique, together with the marker already absent. The resulting connected graph is our first kind of owner, its terminals the marker ends. Connectivity follows by 3-edge-connectivity. Choose a shortest **logical** route in this owner. Its physical maximum over all routes is at most \(p_V\). Every child on the chosen route has maximum at most \(p_V/2\).

### Rigid, with two very large slots

By [the three-edge test](general_pole_geometry.md#a-maximizing-descent) any pair of very large slots must be incompatible on a marker route. Their two edges together with the marker form a three-edge cut, possibly a terminal star. There are at most two such slots since two different three-edge cuts cannot share two edges in a 3-connected graph.

Choose one of them, g, as the crossing. Use the two shores of the cut and the actual series on g. On each nonsingleton shore use the entrance from the marker and the contact of g as its terminals. They are distinct. The logical shore is 2-connected and all its sites except possibly its three contacts have full original stars. Its true expansion is 2-connected with at most one spare bivalent besides its two terminals, by the same three-edge test. A singleton adds zero.

If the physical maximum of a nonsingleton shore is at most Q, keep its entire terminal spectrum as a small term. Otherwise the shore itself is an owner, and we take its logical shortest terminal route. Unpack the slots on that route and the whole slot g into their raw children and unit joins. The two chosen sides and g can be used simultaneously, including at their full maxima. In particular each shore has physical maximum less than \(p_V/2\).

### Parallel

A unit branch would give \(d_V=1\), impossible at a continuing node once \(Q>R'\). If at least one branch contains two or more children, use that branch, with all its raw bodies and joins. At a split with a single body on either side call it plain. We can choose the branch at every plain step so that consecutive plain runs have bounded length depending only on R.

Indeed, from the beginning of a run descend to a nearest nonplain node, small term or ratio stop. If all choices remain plain for h complete levels, this is the full binary model of [binary frontier](binary_frontier.md) with both flanks singletons and maximum added length two. Its depth is absolutely bounded in terms of \(R'\) by that result. No selected descent is required to maximize p. For any explored fixed depth the roots here are genuine full poles and no hub labels are created.

## Counting visits

At every expanded body the sum of the reached larger child maxima is at most the parent maximum. Even when a shortest logical route is used, all those children can be maximized simultaneously. The number of leaves of the selected tree is at most \(p/Q\), since their maxima exceed Q. Branching nodes and the sum of their child counts are \(O(p/Q)\). The sum over the nodes of
\[
                      p_V-\sum_{\text{larger child }U}p_U
\]
is p by cancellation.

Every owner of the first kind is paid by a leaf, a branching node, or a unary node with loss at least \(p_V/2>Q/2\). Thus they number \(O(p/Q)\). The same count applies to owners of the second kind. In the unary case if the only larger child is on a shore, it costs below \(p_V/2\). If on g, each large shore itself costs more than Q in the displayed loss because we can maximize that whole shore while using the larger child at maximum. At most two large shores are charged per node. The sum of the numbers of traversed slots containing a larger child across all owners is \(O(p/Q)\), by the same count and the bound on branching child counts.

All the small terms, including the retained small shores, have a unit pair. Their widths are at least half their maxima by the ordinary margin and the one-spare theorem. The same [explicit interval loss](route_trim.md#an-explicit-interval-loss) applies also to the shore terms, since the [signed estimate](linear_signed_count.md) sees at most three low sites, as in [the uncapped price proof](no_raw_prices.md#2-full-additive-gain-above-a-nearly-linear-threshold). They all occur on one real route with everything else fixed. Thus their maxima sum to \(o(p)\), or we have an interval of width \(\Omega(p)\) since \(E(Q)=o(p)\).

Every nonplain parallel expansion with just one larger child consumes a small term from a different child. Every two-giant rigid expansion without a large shore consumes at least one small shore since both shores cannot be singletons. Thus the total nonplain expansions are \(o(p)\), hence so are all plain expansions and the total node count. The count of all raw bodies unpacked, small and large, is \(o(p)\). A nonbare slot with k raw bodies uses at most \(k+1\) unit joins including the leads. Hence all joins on nonbare slots throughout, including the crossings and parallel joins, cost \(o(p)\). The ratio stops in the tree have their minima summing to at most \(p/R'\).

Choose fixed passages in the small terms and the indicated minima at the ratio stops. All remaining physical steps are **bare slots on the owner spines**. There are at least \(d-p/R'-o(p)=\Omega(p)\) of these. For the total count of logical edges on the spines there is a qualification. A spine edge whose nonbare slot contains larger descendants may count again inside those descendants. Such edges number \(O(p/Q)\). Thus the immediate bound on the total spine length is \(p+O(p/Q)\), and the retained sections below have total length at most p.

## Isolating the bare portions in the owners

For each owner initially retain its terminal core F. It contains the entire chosen spine. Every removed component meets it at one joint and contains an originally damaged logical site, by 3-connectivity of the host and the full retained stars away from damage. Mark the joint, so the initial mark count is at most four. Every simple logical cycle in F has length at most \(2p\). Indeed it is realized physically in the original body V and has two disjoint approaches from V's terminals inside this 2-connected body. The longer arc bounds its length by \(2p_V\). The logical terminal maximum of F is also at most p.

For each owner delete from its spine the positions within \(L=\lceil p^\alpha\rceil\) steps of either end of each spine slot containing a larger child. Suppress remaining intervals of fewer than three sites. This costs \(O(Lp/Q)=o(p)\) sites over all owners. The surviving intervals in one spine are separated by gaps of at least L. For each gap separating two such intervals apply the [logical split lemma](geodesic_slots.md#split-lemma) with two children to the **original F**, using all the spine before and after the gap as the two child intervals. There are no external labels for this test. No gap at an outer end requires a separate application. The split parameter is \(O(p^{1-\alpha})\) by the preceding bounds.

Each application supplies off-spine deletions, further on-spine deletions and discarded pieces of small total exterior boundary. Union these cuts. Use the off-spine and on-spine cut vertices as external labels together with the initially suppressed gap sites. Remove the discarded pieces, marking their remaining neighbors. Restore deleted sites of the surviving intervals initially with only their interval edges and mark them. The discarded pieces avoid the spine. The intervals now belong to different components, since a crossing before restoration would cross a tested gap, and a newly restored interval vertex cannot create a connection leaving the interval directly. Restore induced edges separately inside each resulting component meeting an interval. A restored interval vertex can be on the exterior list of another section. Keep the resulting sections and trim any marked hanging components, transferring their marks to the attachments. Every internal mark lies in the respective terminal core.

There are \(O(p/Q)\) sections and \(O(p/Q)\) gap tests. In total per collection of original owners, there are
\[
\begin{array}{ll}
 O((p/Q)p^{4(1-\alpha)}) &\text{off-spine labels and internal marks},\\
 O((p/Q)(p^\alpha+p^{4(1-\alpha)})) &\text{on-spine labels}.
\end{array}
\]
Counting the same exterior label anew per adjacent section costs at most another \(O(p/Q)\) factor. All labels have real incidences in the original owner. No vertex cost proportional to its number of incidences is asserted.

The sections retain their logical shortest intervals. All their through alternatives **inside the retained sections**, neglecting labels as passages, are simultaneous. In each owner, they replace separate intervals, with all other retained child slots on the untouched part of the spine. Their supports avoid the ends of the selected larger slots since those positions were deleted. At different levels the respective operations take place within private child interiors. Thus their maxima sum to at most p. Their total logical distance is at least the surviving bare count \(\Omega(p)\) and at most p.

## What can be discarded immediately

If the number of different neighbors in retained sections of all exterior labels is at most \(O(p^{1-\delta})\) for any fixed \(\delta>0\), there is already a contradiction. Count those neighbors as further damaged logical sites. Discard sections of distance less than \(p^{1-\delta'/2}\), where \(\delta'>0\) also accommodates the internal mark count and the logarithmic number of sections. The remaining sections have damage bounded by a fixed power below one of their distances. Now [uncapped saturation](uncapped_logical.md) forces the sum of their physical maxima divided by p to tend to infinity. This contradicts simultaneity. In particular a fixed bound on all original rigid degrees suffices for this argument.

For general degrees, the **number** of labels alone does not imply the damaged-site hypothesis. In a further analysis, substitutions using an exterior label which belongs to a removed interval can conflict with that interval. A separate treatment of these label accesses is needed. The sparse exposure bound alone does not equate physical and logical distances.
