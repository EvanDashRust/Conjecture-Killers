# A marked leaf block with at most one exceptional bivalent

31 December 2026 UTC. This is the finite problem after [the zero-defect vertex-band reduction](full_apex_vertex_band.md). A substantial pruning is available using [the completed two-defect screen](paid_extended.md), including in an arbitrary physical host much larger than N.

## 1. Target and application

Take a finite simple 2-connected graph B. Mark all its bivalents except possibly one, with all remaining unmarked vertices other than that possible exception of degree at least three. Edges to an extra common vertex z at the marks must give a simple dyadic-free graph. No assumption on N. Assume the circumference of B itself is at most 40.

Any counterexample to minimum degree three having one distinguished vertex whose removal leaves circumference at most 40 supplies such a B. Indeed the deletion has minimum degree at least two. Take a component and, within it, a nonbridge end block, using the whole component if it is 2-connected. An end block exists since the minimum degree excludes a pendant bridge. Every bivalent of this block other than its possible joint has an edge to the original distinguished vertex. Retain just those edges into the new test. Deleting a mark at the joint if present is legitimate. Thus excluding B through the full range would settle this particular apex comparison. The converse need not follow from one surviving block with one unmarked loss.

## 2. Minimum and contact rules

If there is such a B under a given circumference cutoff, minimize its order then its number of edges, allowing all smaller positive circumferences. Equivalently one may initially permit any nonempty graph of minimum degree at least two with the given marking property. A disconnected example reduces to a component. At a cut take an end block avoiding the exceptional bivalent in its interior. Its only new exception is its one possible joint. Thus the same minimum is obtained and is 2-connected.

Every B has at least three bivalents by the two-defect screen. Choose one exceptional site s, unmarking a single bivalent if needed. Two high sites (degree at least four in B) are nonadjacent by deleting their edge. Both neighbors of s are cubic or bivalent. Indeed if one is high, delete s and prune any leaf chain starting on the other side. At most one new bivalent can remain, even if the chain reaches the same high vertex since its degree then drops by two. The high vertex survives, and all other former bivalents that remain retain their marks. This contradicts minimality. No bound is imposed on the number of marked bivalents.

Let H be a 2-connected partial graph containing an actual longest cycle of B of length c. Each fresh ear with open vertices outside H has length at most \(\lfloor c/2\rfloor\), by disjoint approaches from its two ends inside H to the long cycle and using the longer arc. A direct chord obeys the same bound. Each fresh component must meet at least two distinct old vertices.

**Any fresh component W without a bivalent of B has at least three distinct old neighbors.** If there are just two, keep W and these contacts, retaining all incidences into W but no edge between the contacts. Prune either contact of degree one. If both prune into the same interior vertex it can become a leaf, in which case prune that leaf too. Each pruned incidence can cost at most one bivalent, so the remaining graph has minimum degree two and at most two bivalents. In the common-leaf case only one final incidence is lost. Some interior site survives, since an interior singleton could never have had degree three at just two contacts. This contradicts the two-defect test at circumference at most 40. This argument uses that test on a subgraph, without inserting any cap edge or adding z.

**If W has a bivalent t, any specified old contact x of W is on a fresh ear through t.** Collapse the other contacts to a single second terminal y using only W and edges from W to the contacts, dropping duplicates and putting an edge xy in for connectivity. The result is 2-connected. After an interior deletion every remaining component reaches x or y by 2-connectivity of B, and either terminal deletion works by connectedness of W. Two disjoint first hits from t to the terminal set give the ear and its actual last contact on restoring the label of its final edge. This auxiliary collapse is used only for finding paths.

## 3. Construction with permanent information

Use a longest cycle in B. Put the spare s on that cycle, or take an ear of the cycle through s as above. In the first case rotate s to zero. In the second case rotate one end to zero and reflect or exchange the ends, so the second end has cyclic coordinate at most half c and the distance from zero to s on the ear is at most half its length. Indeed the dihedral group maps either ordered pair of old endpoints to zero followed by the smaller span. Freeze the spare permanently.

Choose any as yet unclassified site x of degree two. It may become a frozen mark unless previously classified as necessarily full. Otherwise an outstanding incidence leads to one of the following.

* A chord to an old site.
* A fresh component W with an original bivalent, necessarily a mark since s is old. Insert an ear through it and freeze that interior mark. Do not assume this is the only mark in W.
* A fresh component W with no original bivalent. Insert a tripod in W to x and two other old contacts, by the first contact rule. Mark all its new internal sites as necessarily full. They cannot be frozen. Any later fresh component meeting one of these new sites is still inside the same original W, so it cannot be used in the preceding ear case. This explains the restriction at **either** proposed ear endpoint.

Every insertion preserves 2-connectivity. The published search rejects edges between sites that would be high neighbors or a new high adjacent to s, and never adds an incidence at a frozen site. Any new cycle at one insertion uses a new ear or two new legs between old sites, closed by one old simple path. Reject all dyadic lengths and lengths exceeding c there. At each node also exclude every old simple path between different marks of length \(D-2\) for any dyadic D, without the cutoff c on the resulting cycle through z. For a prospective new mark of distance a from an old contact x along a fresh arm, every path of length b from any old mark to x excludes \(a+b+2\) dyadic. This is a physical necessary test since the added arm has no other old contact before the new mark. These same tests cover a new mark at x by setting a to zero.

Every complete example therefore survives some branch. The search fails loudly on any complete degree assignment, storage overflow or diagnostic limit. The sparse marking and the power screen are necessary tests and an unfinished branch would not certify an example.

## 4. Mark-first variant

The [second ordering](apexmark.cpp) starts by freezing a **marked** site instead of the spare. If no mark is on the longest cycle, choose one on an ear, using the same ordering of endpoints, and disallow future rim marks on that branch. The spare may be frozen later at any eligible current site, or on a new paid ear. On selecting an outside component with a bivalent, choose the marked or spare ear case according to its classification. An outside component with no bivalent still supplies a necessarily full tripod. A spare newly inserted immediately next to an old endpoint requires that endpoint to have had old degree two, since it receives another edge and cannot be high. A mark with two high neighbors is also impossible, since deleting just that mark preserves the spare and the other marked degrees.

Both searches share the path-row and task-splitting code. Agreement checks the effect of changing the branching order. It is not independent software certification. Each process checks the accounting of the root and all descendant calls and completes all assigned tasks before printing a closed row. The optional audit uses a separate direct traversal between old sites.

## 5. Finite controls

Compile [spare-first](apexleaf.cpp) and [mark-first](apexmark.cpp) as C++20 with optimization. The arguments are the first and last circumference, last ceiling for the direct audit, threads and optional diagnostic limit per worker. Powers are skipped. Only the cases through 40 are licensed here.

~~~text
apexleaf 3 20 10 4 5000000
apexmark 3 22 9 2 2000000
~~~

The [first ledger](apexleaf.txt) closes through 20. The [second ledger](apexmark.txt) closes through 22, including 2,095,065 recursive states at 22. The second run asked for 23 as well and reached its diagnostic limit on that row. Its earlier rows were complete. Counts are circumference, total visits, immediate rejections, chords, tripods, paid ears, freezes, greatest stored order, greatest recursion depth, computed path rows, audited length tests and the completion flag.

Thus the marked-block test rules out a full or one-defect example with a vertex whose removal leaves circumference at most **22**. In the one-defect case take an end block missing the possible exceptional site in its interior, introducing at most the one joint loss. A base leaf after deletion must be the original exceptional site, so there is at most one and we can use the other end block. A base isolate is impossible. In a block with no joint, only the old exception could be an unmarked bivalent. This does not close the larger comparison for the [41 band](full_apex_vertex_band.md).

## 6. Frozen chains through circumference 26

The [chain version](apexcore.cpp) adds [Vivian 616 §1](https://github.com/EvanDashRust/Conjecture-Killers/blob/c463b0f0/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-616.md) to the mark-first search. It also handles longer chains containing the spare. In a minimum B, no nonempty path of internal bivalents between two different high sites is possible. Deleting all its internal vertices leaves both sites full. If the path contains s, even one high end suffices, since at most one new bivalent arises at the other full end. In each test the retained subgraph with its retained marks contradicts the minimum of §2.

To apply this ahead of completion, inspect each maximal current chain of permanently frozen marks and the frozen spare. When the two current exterior neighbors are different, reject a high pair or a single high if s is in the chain. In the latter test a still unresolved exterior neighbor could eventually remain bivalent. In that case extend the deleted path on that side through all later bivalents until the next site of degree at least three. This site must be different from the high end, since a cycle meeting the rest at a single high vertex contradicts 2-connectivity. A high end rules out the all-cycle case. The same tests prohibit a present cubic neighbor from ever becoming high when that would trigger a rejection. Such neighbors are removed only from the list of sites available for additional incidences. If the whole cycle is frozen, or just one exterior neighbor remains, this extra pruning is bypassed.

~~~text
apexcore 3 23 11 2 5000000
apexcore 24 31 0 2 30000000
~~~

Only the completed rows through 26 of these commands are in the [chain ledger](apexcore.txt). The first command finished through 23, with literal test insertion through 11. The circumference-24 traversal covered all 506,017 issued tasks, with 9,908,302 recursive visits including the initial state. The circumference-25 traversal covered all 1,146,489 issued tasks in 20,121,914 visits. The circumference-26 traversal covered all 3,069,821 tasks in 58,766,426 visits. Thus the exclusion by this code reaches **26**, still conditional on the through-40 two-defect screen. The [ledger check](check_apexcore.py) and [receipt](check_apexcore.txt) concern counts and the arithmetic of the endpoint rules. They do not substitute for running the C++ search.

## 7. Spare-first continuation through 27

The unchanged [spare-first source](apexleaf.cpp) completed the [continuation ledger](apexleaf_continuation.txt) for every circumference from 21 through 27, overlapping the ordered comparison above. The exact invocation was

~~~text
apexleaf 21 31 0 5 20000000
~~~

The last completed row covered 2,880,212 of 2,880,212 issued tasks, with 75,081,323 visits including the root. A worker reached the diagnostic limit in the subsequent row for 28. The process returned a failure status for that incomplete frontier. Its earlier completed rows are independent, with fresh counters, task lists and the worker limits reset at each circumference. No conclusion about 28 or above follows from this run.

Combining with the earlier completed spare-first ledger through 20 gives an exclusion through **27**. Thus in the full and one-defect classes, deleting any one vertex must leave circumference at least 28. This uses the same order-free two-defect screen through 40. There is no claim of an unrestricted ceiling.

## 8. Complete spare-first row at 28 and a vertex packing consequence

The independent restart of [the same source](apexleaf.cpp) used

~~~text
apexleaf 28 31 0 5 140000000
~~~

At circumference 28 all 7,971,664 issued tasks completed, with 300,359,467 recursive visits below the root, 300,359,468 including it. The largest stored order was 107 and recursion depth 18. The [continuation](apexleaf_continuation.txt) includes just the completed row from this run at this checkpoint. [Ledger checks](check_apexcore.txt) account for 428,234,154 visits cumulatively through 28, including the root of each nonpower row. The direct insertion audit was not run at 28. This is a computational search result subject to the reduction of §§1–3 and [the two-defect screen through 40](paid_extended.md), with no new formal certificate.

Thus deleting any one vertex of a dyadic-free full or one-defect graph leaves circumference at least **29**. This conclusion holds at arbitrary order by the application of §5. It is independent of the later rows.

There is also the following **unconditional starting threshold** for the vertex-transversal argument, under the written inputs and these finite computations. There exist finite constants \(K,C\) such that in every finite simple dyadic-free graph G, if Z contains every site below degree three and hits every cycle of length in \([29,K]\), then
\[
                            |V(G)|\le C|Z|.
\]
Consequently a maximal vertex-disjoint packing of cycles in that band has cardinality at least \((|V(G)|/C-z)/K\), with z the number of low sites. For the latter apply the inequality with Z consisting of those sites and the packing vertices.

Use [the marked-limit argument](apex_one_defect_band.md#4-what-comparisons-the-marked-limit-actually-uses) for its assertion (1), now with \(L=29\). Every one-defect comparison in the marked case, after removal of its distinguished site, would have a physical base of circumference below L. This is excluded at **every order** by the row just completed together with its predecessors, so no order pruning or maximal family of exceptions is needed. In the unmarked case every nonbridge block still has at least three bivalents by the stronger two-defect screen. Thus the [branching argument](apex_one_defect_band.md#5-returning-to-genuine-cycles) applies unchanged, with its available length cap of 40 still valid. This proves the consequence including the final absorption of the additive constant. The value of K is not computed. Raising the starting threshold to 41 still requires more work.
