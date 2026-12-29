# Linear packing at each fixed physical threshold

29 December 2026 UTC. This uses [Vivian 444](https://github.com/EvanDashRust/Conjecture-Killers/blob/017a8eec/Research/Erdos64/Vivian_Campaign_2026-12-25/Pass-444.md) and the previous physical comparisons. The new step uses the ordered tips of a high-girth incidence graph and eventual periodicity of **path** length sets, with two real payments to a small set. The period of those sets may have arbitrary odd factors.

**Theorem.** Fix an integer \(L\ge4\). In a finite simple 2-connected dyadic-free graph G of order \(n\le N\), the one-defect minimum, let Z be any set of sites including all those of degree below three. Put \(z=|Z|\). Let q count a maximum packing of vertex-disjoint cycles of length at least L in \(G-Z\). Then
\[
                            n\le C_L(q+z+1).
\]
In particular there is a fixed upper threshold \(K_L\) such that if all cycles of lengths in \([L,K_L]\) meet Z, then \(n\le 2C_L(z+1)\). Take \(K_L\ge2C_L\) and use \(q\le n/(K_L+1)\). Thus any maximal disjoint family of such bounded cycles outside \(Z\), enlarged by Z, has union of order at least \(n/(2C_L)-1\).

No bound on the individual degrees, maximal path length, or sizes of the off-rim pieces is assumed. This does not force a dyadic in a single minimum. It leaves a linear packing of bounded-length physical cycles possible. The constant is not evaluated. This is a written argument with upstream written and finite-check dependencies.

## 1. A short actual bank

Suppose \(q+z=o(n)\) on a sequence with \(n\to\infty\). Fix a maximum packing of q rims in \(G-Z\) and call their union A. Use the singleton grouping of Vivian 444, Sections 2 and 3. It supplies \(\Omega(n)\) vertex-disjoint A-paths, tips included, of uniformly bounded lengths, each between different rims. Take the territories and transversals inside \(G-Z\) and include Z in the protected set. The final cut is applied to G itself. This is legitimate because every surviving cycle misses Z. In the case \(q=0\), the [cut order theorem](cut_order_bound.md) with Z and at most one padding site already gives a contradiction. Indeed the union of the one-rim long-cycle transversals costs \(O_L(q)\), and the order and nonzero-path bounds there give linearly many disjoint crossings. Bounded lengths follow even by discarding all paths longer than a sufficiently large fixed constant, since their vertex sets are disjoint. This argument includes arbitrary inter-rim edges. Only maximum cardinality of the packing is needed.

Thin to one length \(d\ge1\) and orient the paths \(P_i\) from \(t_i\) to \(u_i\). All these constants and positive fractions may depend on the sequence and L. We may take subsequences finitely many times. We will use two other consequences of the packing objective.

* In a vertex-disjoint family of A-paths with both ends on the same rim, all paths avoiding Z, only \(O_L(q)\) can have shorter cyclic span at least L, by Section 4 of that pass.
* For each fixed k, any auxiliary graph where disjoint circuits of length at most k lift simultaneously to vertex-disjoint physical cycles of length at least L missing Z can be made free of circuits through length k by deleting \(O(kq)\) vertices. Take a maximal disjoint family and remove its union.

Throughout, H consists of \(o(n)\) actual vertices, initially Z. Whenever H grows, include the whole of each \(P_i\) hit and stop using that path. This costs at most \(d+1\) vertices per new cut site.

## 2. Private prefixes, possibly with a third exit

Here a portal is an internal site of \(P_i\) having a path in \(G-H\) to an A site or a site of another \(P_k\) **outside** \(P_i\), with open interior missing A and all the paths. For \(j=1,\ldots,d-1\) in order we can either obtain a linear family of separate third exits at the j-th sites, or add \(o(n)\) vertices to H so none of the surviving j-th sites is a portal. The test at one depth has no logarithmic factor.

Indeed let X consist of the designated sites, one per path. In \(G-H\) first delete all sites of A or of the surviving paths except X. If there are linearly many disjoint X-paths, keep them, with distinct X ends and interiors off X. Otherwise Gallai's A-path theorem (or the nonzero-path theorem in Vivian 444 with different colors for all of X) gives an \(o(n)\)-site cut leaving at most one X per component. Restore the other targets as independent vertices, joining each such component with one X to only those targets outside the path of its X, using the genuine edges. Use ordinary Menger between X and those targets. Either there are linearly many disjoint paths, trimmed at their first target, or an additional \(o(n)\)-site cut kills all remaining possibilities. Passing through the cut in the original X test is not allowed after its deletion. Adding these cuts to H and completing the hit paths cannot introduce a new portal. This proves the claim.

In the linear outcome orient each found path starting at its X, arbitrarily if both ends are in X. If it first meets another \(P_k\), continue to an A endpoint of \(P_k\). Keep a positive fraction with different recipient paths, since each recipient has at most \(d+1\) sites. Also prevent a recipient from being a selected source path, for instance by a random two-coloring of the path indices. We obtain disjoint tripods, comprising the source paths and the new branches to third tips \(v_i\in A\). Discard very long branches to keep linear count and bounded total order per tripod. This follows from disjointness. We stop at this first successful j. All prior internal positions of the source paths are nonportals. If no j succeeds we have no portals and keep pairs.

For every surviving path form \(W_i\) from \(P_i\), all edges within it and every component off H, A and the whole surviving path family having a nonempty contact set contained in \(P_i\), with all its edges to \(P_i\). The \(W_i\)'s are disjoint. They avoid the open part of the third exits, aside from the possible use of other unselected recipient paths by those exits. Indeed the initial part of each exit has contacts on two different paths or on the source and an outside A site. The only missing incidences in \(W_i\) outside H, other than at its two tips, are at portals. Restrict to a linear family of bounded-order \(W_i\)'s by disjointness.

For triples write x for the first internal site of \(P_i\) and w for its j-th site. In \(W_i-t_i\) let y be the last site of \(P_i[x,u_i]\) lying on every path from x to the target set \(\{w,u_i\}\). This may be x and is no later than w. If \(y\ne x\), take D the component of \(W_i-\{t_i,y\}\) containing x. Then D contains neither target and no later path site, since such a site has its suffix to \(u_i\) avoiding y. Thus D has no portal. Outside D and \(t_i\) there are disjoint paths from y to \(u_i,w\), sharing just y, allowing the second path trivial if \(y=w\). Otherwise a one-vertex separator after y would be a later compulsory site of the x-to-\(u_i\) path. A simple path after y cannot enter D and get out again. Append the private exit from w to \(v_i\) and take these two paths as the remaining arms. Use \(D=\varnothing\) for \(y=x\). This is the [private-side argument](short_crossing_reduction.md#private-sides-of-a-surviving-ear) at a chosen successful portal.

For triples with \(D\ne\varnothing\), use D with its incidences to \(t_i,y\) as the prefix side. When \(y=x\) use the unit \(t_ix\). For pairs take \(y=u_i\) and D the component of \(W_i-\{t_i,u_i\}\) containing the interior of \(P_i\), with its incidences to the two poles, or the single edge if \(d=1\). All nonempty D's have full interior stars counting edges to H. Use H only via these interior sites. There is no obligation to use a direct pole edge in a nontrivial prefix.

## 3. Physical pricing of the prefix

Fold the H ends from D to one new vertex z if present. A duplicate or new dyadic gives a genuine path between distinct H labels of power length at least two. Its interior stays in this private side. An old cycle or a same-label lift is impossible. Since the side has bounded order, all failures cost \(O(|H|)=o(n)\) by [fixed-power projection](two_direction.md#two-local-comparisons). At each price the projection is simple by the two-path test and dyadic-free by multiplication. It is 2-degenerate by strict order. The same budget later applies to any fixed bounded path prices that are powers. The successful folded sides have order strictly below N, since the bounded supports plus one site are much smaller than n.

Delete z for the through test. Let B be the union of all simple paths from \(t_i\) to y in this side. This is the chain of blocks and bridges between the ends, 2-connected on adding their edge unless a unit. Anything off B hangs at just one joint. At each internal bivalent of B at least one direction provides a complete decoration to z. Use a direct edge or a hanging component, with all its incidences to the joint and z. Every hanging component sees z, since otherwise it and its joint, pruning a possible leaf there, contradict the one-defect comparison. Distinct decorations meet only at z. There is no assumption of a broad interval on any of them.

Let U be the actual menu of through lengths in B. Use the following alternatives.

1. A singleton U of power price, including a unit, needs no H arm.
2. A varying U with an adjacent pair of prices also needs no H arm.
3. Otherwise on some through route of length b there is a power arm of length c to z, meeting that route only at its base. For a varying U with difference gcd \(G_0\) one can require
\[
                              2^{\nu_2(G_0)}\mid 2c .
\]
For an exact nonpower \(U=\{b\}\) one can require
\[
                              2^{\nu_2(b)}\mid c .
\]

Here are the justifications for 3. If there is no internal bivalent, a nonunit B must have a nonbridge on its chain. That block has full nonports and its two ports bivalent by strict order, giving an [ordinary unit change](spare_unit.md), already covered. In the varying case with bivalents use [the varying slot theorem](nonbare_path.md#what-a-varying-slot-must-offer). In the exact case use [nested power spokes](nested_power_spokes.md#local-statement) with modulus \(2b\), whose odd part exceeds one. The cited finite comparisons apply even with its enlarged constant order requirement, since the chosen pieces have bounded order on a growing sequence. Unfold the particular last incidence of the arm, retaining the resulting actual label in H.

Use role 0 for \(t_i\), role 1 for \(u_i\), and role 2 for a possible \(v_i\). For the pair take arm length \(b_1=0\); for the triple \(b_1,b_2\) are the fixed lengths from y. Set \(b_0=b\), with its entire menu U available on visits using that arm. Thus the turn between roles \(i,j\) costs \(b_i+b_j\), with the possible variation just described. In case 3 write l for the distance from role 0 to the base on the chosen route in B. For a path *starting or ending* at an unused record, roles 0 and 1 have the following paid prices to the actual H label, available separately:
\[
               a_0=c+l,\qquad a_1=c+b_0-l+b_1,
                    \qquad a_0+a_1=2c+b_0+b_1 .                \tag{1}
\]
No use of that record as a through route is required simultaneously. The base may be a pole. In particular the price from one tip could traverse the other tip of a pair, a point addressed in the lifting below.

## 4. Bins with high incidence girth

Among these linear families take one type, with all recorded prices, menu and arm data fixed. There are only finitely many choices. In a triple the third tip is either on a third rim or, up to \(O_L(q)\) discards, within shorter cyclic distance below L of the other tip on its rim. This follows by applying the one-rim bound to the actual path within the triple. Call those two tips a cluster, retaining its order and distance h. Use roles 0 and 1 as the two primary tips, even for a cluster. Role 2 is then its second tip. By thinning keep all tips of different records on the same rim at cyclic distances at least \(4L\) from one another. This costs just a constant factor by distinctness of all tips. The short cluster arcs are disjoint and contain no intervening tips of other records.

Cut the rims at all H sites and once each. Losing \(o(n)\) records suffices to protect the clusters. Partition into disjoint path bins of at most T sites, with T arbitrarily large but **fixed**. There are at most \(n/T+o(n)\) bins. Lose at most that many further records to avoid splitting a cluster. Color the bins independently by role and retain matching records. There is a choice keeping a positive fraction, independent of T. For a cluster use just the two primary roles, so the bin containing its two tips has one role and the other bin the other. In the three-bin case the three roles occupy different bins. We have \(\Omega(n)\) records in every case, with all constants fixed before T.

Use the bipartite incidence graph of bins and records, one incidence per occupied bin even at a cluster. A simple circuit lifts, using the selected pair through each record, taking primary tips at a cluster, and taking the intervening subpath at each bin. Every bin turn costs at least L. Disjoint circuits lift to disjoint long physical cycles. Thus at each fixed k we may remove \(o(n)\) vertices to eliminate all circuits of length at most k. The degrees are bounded by \(\max(3,T)\), so the incident losses also cost \(o(n)\). Delete any incomplete record. By a diagonal choice take the girth tending to infinity. In particular no pair of bins serves two records. By then repeatedly deleting bins of degree below 100 with all their records we can retain a linear-sized system with minimum bin degree at least 100, taking T sufficiently large.

Case 1 is impossible. For a pair the record price is a power, and for a triple
\[
              (b_0+b_1)+(b_0+b_2)-(b_1+b_2)=2b_0
\]
is a power. Apply [the signed core](SignedTripodCore.md#statement) or [its two-bin version](CloseTripodProjection.md#the-core) to obtain a subsystem on fewer than \(T^{5000}\) bins and minimum bin degree greater than 2000. The starting edge-to-bin ratio exceeds 4000 for sufficiently large fixed T. Such a subsystem has a circuit, impossible by the girth. Case 2 is excluded on the role 0 and 1 pairs by [adjustable projection](adjustable_projection.md), since the two consecutive prices are bounded independently of T, the tips are distinct and the number of occupied pairs is a positive multiple of T times the number of bins.

## 5. The paid case and its directed limit

Suppose case 3. We prove a contradiction using only finite-path tests in a bounded-degree limit tree. Keep all the prices above fixed, and T fixed. Mark each incidence with its coordinate and role in its bin, including both coordinates at a cluster. Take a uniform directed incidence, choosing either direction with equal probability. Along a subsequence the probabilities of all fixed finite marked neighborhoods converge, by bounded degree and the finite data. This gives a law of a tree rooted at a directed edge, using consistent finite balls. It is invariant under reversing the arrow and under stepping to a uniform nonbacktracking successor. Indeed the uniform directed-edge law in each finite graph has both invariances. Every bin has at least 100 incident records, and each record has one bin of each available role.

An entering arrow e has a continuation set \(A_e\) of nonnegative integer prices, counted from its head, excluding the price of e. Take finite nonbacktracking paths in the tree. Always arrive at a bin at the primary tip for the incoming record, and permit the following moves.

* At a record entered from role i, continue to a different role j at cost \(b_j\).
* At a bin with role i choose a different incident record and move along the bin to its primary tip, paying the coordinate distance. Either end there, adding \(a_i\) if \(i=0,1\), or enter that record at price \(b_i\). One may replace \(b_0\) by any value of U when **entering a record** from a bin of role 0.
* At a cluster bin one may instead enter the outgoing record via its other tip, paying the actual coordinate distance and \(b_2\) instead of the corresponding \(b_i\). One may also replace a cluster interval strictly intermediate in an ordinary bin traversal by that intermediate record's local passage between its two tips, of price \(b_i+b_2\). It suffices to allow one such substitution at that bin. A paid endpoint may always use the unaltered rail.

Only prescribed whole paths with two payments will need physical interpretation. A step ending inside a record just uses its formal star prices. All sets are measurable by their finite witnesses. Every \(A_e\) is unbounded since one can walk indefinitely alternating two paid bin roles, after one preliminary passage if necessary, and can stop at an unused record with an available payment.

**Forbidden opening in the limit.** Almost surely no arrow e from a record into a role 0 bin has
\[
                                    a_0+A_e
\]
containing a dyadic. Here the starting record uses its payment, so its other bins are not used. If the assertion fails, there is positive probability of a fixed finite witnessing pattern, since there are countably many. In large finite graphs there are then linearly many copies and, by the bounded incidence degrees, linearly many disjoint copies. Include all adjacent bins of each used record, even at either endpoint and for a local replacement of a cluster interval. The fixed-size neighborhoods are trees by the girth. No unused bin of one of the records is encountered elsewhere on the walk. A cluster replacement uses an extra record off the walk and disjoint from all other used records. Bin turns are simple and visits are distinct. Internal record transits miss all other rim sites. If the payment at role 1 runs through the other primary tip, its bin is unused and distinct from all bins needed elsewhere. The endpoint assignments avoid H up to their actual last labels. Thus we have simple openings private off H, or a genuine simple dyadic cycle if the labels agree. Fixed-power projection bounds the number by \(O(|H|)=o(n)\), impossible. This argument needs no convergence of label names.

**Eventual equalities.** For arrows e and f that are consecutive without reversal, let \(w_{ef}\) be the baseline move cost, including the bin turn where applicable. It is bounded by a fixed C. We have
\[
                                 A_e\supseteq w_{ef}+A_f.
\]
Using a local replacement at an intermediate cluster never obstructs an extension, since the continuation is in the forward part of the tree. For the random arrow e and uniform successor f, stationarity gives at every integer R
\[
 \mathbb E\,\big|\, [0,R]\cap (A_e\setminus(w_{ef}+A_f))\,\big|
 \ \le\ \mathbb E\,\big(|A_e\cap[0,R]|-|A_f\cap[0,R]|\big)+C=C .
\]
Hence by monotone convergence these discrepancies are finite almost surely. Write \(\sim\) for equality modulo a finite symmetric difference in the integers. Almost surely
\[
                              A_e\sim w_{ef}+A_f                 \tag{2}
\]
at **every** turn of the tree. For this last quantifier note that reversal and a uniform step both preserve the law. Every finite exploration to a specified arrow can be realized with positive conditional probability by a finite word of reversals and steps, and the words are countable. Thus a violation somewhere would be seen at the root or its random next turn with positive probability. This same argument applies to the forbidden opening.

At any one bin the sets on all directed incidences are translates of one another modulo finite differences. Indeed any two incoming arrows have a common outgoing choice and likewise in reverse. For two internal tips i and j in their linear order, use a common exit before both and another after both. The two translation differences are opposite and of magnitude \(|x_i-x_j|\). Consequently twice this distance is an eventual period. Here internal means the tip is neither first nor last, using the order of the primary tips. By (2) the whole connected tree has one common least positive eventual period g, at most \(2T\). The periods form a subgroup of the integers, so g divides twice every such difference in every bin. Each set eventually consists of whole residue classes modulo g.

Whenever a baseline move can also have cost \(w'\), we have \(g\mid(w'-w_{ef})\). Indeed the alternative translate is contained in \(A_e\). The eventual residue classes in (2) have the same cardinality as those of this alternative translate. Hence the classes agree. In particular \(g\mid u-b_0\) for every \(u\in U\). If a cluster is at role i, the alternative exit from both directions and the intermediate replacement give
\[
                         g\mid b_2-b_i\pm h,\qquad
                         g\mid b_i+b_2-h .
\]
Thus \(g\mid 2b_i\) and \(g\mid 2b_2\).

## 6. Actual walks with turns of residue zero

We need a component where any prescribed sequence of bin roles with no adjacent repeat can be followed using turns divisible by g. We justify this even though g depends on the random tree.

At each bin discard its first and last incidences and partition the others by their primary coordinates modulo g. There are at most two classes by the internal difference condition. Remove every record touched by a discard. Repeatedly remove all incidence classes with at most one remaining record, removing every record touched. Use simultaneous countably many rounds, retaining what always survives. A bin designates at most four incidences for deletion, including the first and last. Each deleted record has an incidence designated for deletion.

With the root edge undirected but its bin endpoint distinguished, the chance the root incidence is designated is at most \(4/100\). Indeed resampling uniformly among the incident edges at that bin preserves its law, by reversal and the stationary successor property (include the old choice with probability reciprocal degree). Thus the chance equals the expected fraction designated there. The same invariance holds for resampling at the record. Since each deleted record has at least one designated incidence, the probability the root record was deleted is at most \(12/100\). All criteria are measurable and independent of the rooting, including g itself. We may therefore take one realization with surviving records, (2) everywhere and the forbidden-opening conclusion at the starts under consideration.

In the surviving system choose an incoming incidence at a bin of role 0, with incoming record reserved for its initial payment. Given a prescribed finite word of bin roles starting with 0 and ending with 1 with no adjacent repeat, choose a different surviving record of the same class at the bin, then reach the desired next role on that record. Continue and finish by paying at a different surviving record of the arrival class. No reversal or repetition occurs in the tree. All bin turns are zero modulo g. For \(n_i\) occurrences of role i, (1) gives the total including payments modulo g as
\[
                              2c+2\sum_i n_i b_i .                \tag{3}
\]
The omitted endpoint arm at each end is exactly accounted for in (1).

We can make (3) agree with arbitrarily large dyadics, with the same residue on arbitrarily long words starting at that same incidence. Write \(g=2^\nu u\) with u odd. It suffices to attain zero modulo \(2^\nu\) and \(2c\) modulo u, by periodicity of the powers on the odd part.

* For varying U, \(g\mid G_0\), so \(2^\nu\mid2c\). Use \((0,1)^{rg}\) with r arbitrarily large. This works also for an exact prefix with a cluster at role 0, since then \(g\mid2b_0\) and \(\nu_2(c)\ge\nu_2(b_0)\).
* For the remaining exact cases take \(0\le k<g\) with \(u\mid k\) and \(2c+2kb_0\equiv0\pmod{2^\nu}\). This is possible because \(\nu_2(c)\ge\nu_2(b_0)\). In the two-bin case \(g\mid2b_1\), either because \(b_1=0\) or by the cluster test at role 1. Use \((0,1)^{k+rg}\). With three bins use
\[
                    (0,2,0,1)^k\ (0,2,1)^{rg-k},
                         \qquad r\ge2.
\]
Here roles 1 and 2 occur \(rg\) times each and role 0 occurs \(rg+k\) times.

The actual lengths in (3) are unbounded on these words, since every bin turn traverses a positive distance. Therefore the corresponding residue belongs to the **eventual** classes of \(a_0+A_e\). This forces a dyadic in that set, contradicting the forbidden opening. The proof of the theorem is complete.

## Bounds of the conclusion

The terminal comparison is for genuine smaller physical pieces. The limit only supplies a fixed forbidden pattern, all uses of which are brought back to actual disjoint physical resources. The proof has not been checked in a proof assistant. An elementary finite control for the two modular choices and the bin and record identities is supplied in [the checker](check_linear_packing.py) with its [receipt](check_linear_packing.txt). It does not certify any of the graph comparison or limit inputs.

In particular, for fixed L and \(z=o(n)\), at least half the packed cycles have bounded order depending only on L. This controls the sparse packing direction. The argument gives no uniform control as L grows and no absolute bound on n, q or the logical circumference.
